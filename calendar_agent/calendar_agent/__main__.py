"""Command line entry point.

    python -m calendar_agent              chat (reads and changes the calendar)
    python -m calendar_agent --dry-run    read-only check, prints a report, changes nothing
    python -m calendar_agent undo         revert a logged change
    python -m calendar_agent travel ORIGIN DESTINATION "YYYY-MM-DD HH:MM"
                                          ask only the travel-time subagent (live test)
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import readline  # noqa: F401  (gives the chat prompt arrow keys and history)
import sys
from datetime import datetime

from claude_agent_sdk import (AssistantMessage, ClaudeSDKClient, ResultMessage, TextBlock,
                              ToolUseBlock)

from . import changelog, config
from .agent import TRAVEL_AGENT, build_options
from .session import Session

DIM, RESET = "\033[2m", "\033[0m"


def load_config() -> config.Config:
    return config.load() or config.setup_interactively()


def connect_google(cfg: config.Config):
    from .google_client import CalendarClient, GmailClient, get_credentials
    creds = get_credentials()
    return CalendarClient(cfg, creds), GmailClient(creds)


async def print_response(client: ClaudeSDKClient) -> ResultMessage | None:
    """Stream one agent turn to the terminal: main-agent text, plus a dim line per tool call."""
    result = None
    async for msg in client.receive_response():
        if isinstance(msg, AssistantMessage) and msg.parent_tool_use_id is None:
            for block in msg.content:
                if isinstance(block, TextBlock) and block.text.strip():
                    print(f"\nagent> {block.text.strip()}")
                elif isinstance(block, ToolUseBlock):
                    if block.name in ("Agent", "Task"):
                        what = block.input.get("description") or block.input.get("prompt", "")[:80]
                        print(f"{DIM}  · {TRAVEL_AGENT} agent: {what}{RESET}")
                    else:
                        print(f"{DIM}  · {block.name.split('__')[-1]}{RESET}")
        elif isinstance(msg, ResultMessage):
            result = msg
            if msg.total_cost_usd:
                print(f"{DIM}  (cost so far ${msg.total_cost_usd:.3f}){RESET}")
    return result


async def chat(read_only: bool) -> None:
    cfg = load_config()
    calendar, gmail = connect_google(cfg)
    session = Session(cfg, calendar=calendar, gmail=gmail, read_only=read_only)
    async with ClaudeSDKClient(build_options(session)) as client:
        if read_only:
            await client.query(
                "Dry run: check my calendar for the next 7 days, including Gmail invitations and "
                "deadlines from the last 14 days. Don't ask me questions; for Gmail items, list "
                "what you would propose adding. End with a clear report.")
            await print_response(client)
            return
        print("Calendar agent. Type new items, ask for a check, or 'quit'.")
        await client.query("Load my calendar for the next 7 days and tell me if anything conflicts.")
        await print_response(client)
        while True:
            text = (await asyncio.to_thread(input, "\nyou> ")).strip()
            if text.lower() in ("quit", "exit", "q"):
                return
            if text:
                await client.query(text)
                await print_response(client)


def undo() -> None:
    entries = changelog.read()
    if not entries:
        print("No changes logged yet.")
        return
    recent = entries[-15:]
    for n, e in enumerate(recent, 1):
        old = f"{e['old_start'][:16]} -> " if e["old_start"] else ""
        print(f"{n:2}. {e['at'][:16]}  {e['action']:6} '{e['title']}'  {old}{e['new_start'][:16]}")
    pick = input("Number to undo (Enter to cancel): ").strip()
    if not pick.isdigit() or not 1 <= int(pick) <= len(recent):
        return
    e = recent[int(pick) - 1]
    if e["action"] != "move":
        print(f"The agent never deletes events. Delete '{e['title']}' in Google Calendar yourself.")
        return
    cfg = load_config()
    calendar, _ = connect_google(cfg)
    old_start, old_end = datetime.fromisoformat(e["old_start"]), datetime.fromisoformat(e["old_end"])
    calendar.move_event(e["event_id"], old_start, old_end, approved=True)
    changelog.record("move", e["event_id"], e["title"], datetime.fromisoformat(e["new_start"]),
                     datetime.fromisoformat(e["new_end"]), old_start, old_end, "undo")
    print(f"Moved '{e['title']}' back to {old_start:%a %d %b %H:%M}.")


async def travel(origin: str, destination: str, arrive: str) -> dict:
    """Ask the travel-time subagent one question, through the main agent, and return its JSON."""
    cfg = config.load() or config.Config()
    session = Session(cfg)  # no calendar needed
    async with ClaudeSDKClient(build_options(session)) as client:
        await client.query(
            f"Use the {TRAVEL_AGENT} agent and wait for it. origin: {origin} | destination: {destination} | "
            f"arrive by: {arrive} | default minutes: {cfg.default_travel_minutes}. "
            "Reply with only the JSON it returns, unchanged.")
        result = await print_response(client)
    text = (result.result or "") if result else ""
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        raise RuntimeError(f"No JSON in the agent's answer: {text!r}")
    return json.loads(match.group(0))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="calendar_agent", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="read-only check, changes nothing")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("undo", help="revert a logged change")
    sub.add_parser("setup", help="re-run the first-run settings questions")
    t = sub.add_parser("travel", help="ask the travel-time subagent about one journey")
    t.add_argument("origin")
    t.add_argument("destination")
    t.add_argument("arrive", help='"YYYY-MM-DD HH:MM"')
    args = parser.parse_args(argv)

    try:
        if args.command == "undo":
            undo()
        elif args.command == "setup":
            config.setup_interactively()
        elif args.command == "travel":
            print(json.dumps(asyncio.run(travel(args.origin, args.destination, args.arrive)), indent=2))
        else:
            asyncio.run(chat(read_only=args.dry_run))
    except (KeyboardInterrupt, EOFError):
        print()
        sys.exit(130)


if __name__ == "__main__":
    main()
