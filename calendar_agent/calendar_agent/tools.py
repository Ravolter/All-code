"""The main agent's tools, exposed through an in-process MCP server.

Each tool is a thin wrapper around a `Session` method. The model sees these
names as mcp__calendar__<name>.
"""

from __future__ import annotations

from typing import Any

from claude_agent_sdk import create_sdk_mcp_server, tool

from .session import Session, ToolError

SERVER_NAME = "calendar"


def _text(text: str, error: bool = False) -> dict[str, Any]:
    result: dict[str, Any] = {"content": [{"type": "text", "text": text}]}
    if error:
        result["is_error"] = True
    return result


async def _run(fn, *args, **kwargs) -> dict[str, Any]:
    """Call a Session method; turn ToolError into a tool error the model can read."""
    try:
        out = fn(*args, **kwargs)
        if hasattr(out, "__await__"):
            out = await out
        return _text(out)
    except ToolError as err:
        return _text(str(err), error=True)
    except Exception as err:  # Google API errors etc.: report, don't crash the chat
        return _text(f"{type(err).__name__}: {err}", error=True)


def _obj(properties: dict, required: list[str]) -> dict:
    return {"type": "object", "properties": properties, "required": required}


STR_MAP = {"type": "object", "additionalProperties": {"type": "string"}}


def build_tools(session: Session) -> list:
    @tool("get_calendar", "Load my timed calendar events from now until `days` ahead.",
          _obj({"days": {"type": "integer", "minimum": 1, "maximum": 31}}, []))
    async def get_calendar(args):
        return await _run(session.load_calendar, int(args.get("days", 7)))

    @tool("scan_gmail",
          "Read-only. Lists recent emails whose SUBJECT contains an invitation/appointment/deadline word "
          "(English or Dutch), or that have a calendar attachment. It does not see every email: use "
          "search_gmail to find something specific.",
          _obj({"days": {"type": "integer", "minimum": 1, "maximum": 60}}, []))
    async def scan_gmail(args):
        return await _run(session.scan_gmail, int(args.get("days", 14)))

    @tool("search_gmail",
          "Read-only Gmail search with Gmail's own search syntax, over all mail (any age, any language). "
          "Examples: a company name, 'thuisbatterij OR installatie', 'from:example.nl newer_than:6m'. "
          "Returns up to 10 emails with id, sender, date, subject and a short snippet.",
          _obj({"query": {"type": "string"}}, ["query"]))
    async def search_gmail(args):
        return await _run(session.search_gmail, args["query"])

    @tool("read_email", "Read-only. The text of one email (by id from scan_gmail or search_gmail), "
          "to find details such as a date, time or address that the snippet doesn't show.",
          _obj({"message_id": {"type": "string"}}, ["message_id"]))
    async def read_email(args):
        return await _run(session.read_email, args["message_id"])

    @tool("add_item",
          "Add a new item (event or deadline) from chat or Gmail. Returns an error listing missing "
          "details, which you must ask the user for.",
          _obj({
              "title": {"type": "string"},
              "date": {"type": "string", "description": "YYYY-MM-DD"},
              "start": {"type": "string", "description": "HH:MM, 24h. For a deadline: the due time."},
              "duration_minutes": {"type": "integer", "description": "Events only."},
              "location": {"type": "string", "description": "Address/place, or 'online'. Events only."},
              "category": {"type": "string", "enum": ["work", "course", "personal"]},
              "kind": {"type": "string", "enum": ["event", "deadline"]},
              "source": {"type": "string", "enum": ["chat", "gmail"]},
              "description": {"type": "string"},
          }, ["title", "date", "kind", "source"]))
    async def add_item(args):
        return await _run(
            session.add_item, args["title"], args.get("date", ""), args.get("start", ""),
            int(args.get("duration_minutes") or 0), args.get("location", ""), args.get("category", ""),
            args.get("kind", "event"), args.get("source", "chat"), args.get("description", ""))

    @tool("set_categories", "Set work/course/personal for items whose category shows '?'.",
          _obj({"categories": {**STR_MAP, "description": "{item_id: 'work'|'course'|'personal'}"}}, ["categories"]))
    async def set_categories(args):
        return await _run(session.set_categories, args["categories"])

    @tool("set_override", "One-off priority the user asked for in chat (this session only).",
          _obj({"item_id": {"type": "string"},
                "priority": {"type": "string", "enum": ["keep", "p1", "work", "course", "personal"]}},
               ["item_id", "priority"]))
    async def set_override(args):
        return await _run(session.set_override, args["item_id"], args["priority"])

    @tool("travel_needed", "List journeys between consecutive in-person items whose time is not known yet.",
          _obj({}, []))
    async def travel_needed(args):
        return await _run(session.travel_needed)

    @tool("record_travel_time", "Save a journey time returned by the travel-time agent.",
          _obj({"origin": {"type": "string"}, "destination": {"type": "string"},
                "minutes": {"type": "integer"}, "source": {"type": "string"},
                "status": {"type": "string", "enum": ["found", "estimated"]}},
               ["origin", "destination", "minutes", "status"]))
    async def record_travel_time(args):
        return await _run(session.record_travel, args["origin"], args["destination"],
                          int(args["minutes"]), args.get("source", ""), args["status"])

    @tool("check_conflicts", "Check all items for conflicts and plan fixes. Returns the report with change ids.",
          _obj({}, []))
    async def check_conflicts(args):
        return await _run(session.check)

    @tool("apply_changes",
          "Apply planned changes by id, then add the new items to the calendar. Changes marked "
          "NEEDS YOUR YES are confirmed by the user in the terminal by this tool itself.",
          _obj({"change_ids": {"type": "array", "items": {"type": "string"}}}, ["change_ids"]))
    async def apply_changes(args):
        return await _run(session.apply, list(args["change_ids"]))

    return [get_calendar, scan_gmail, search_gmail, read_email, add_item, set_categories, set_override,
            travel_needed, record_travel_time, check_conflicts, apply_changes]


def build_server(session: Session):
    tools = build_tools(session)
    server = create_sdk_mcp_server(name=SERVER_NAME, version="1.0.0", tools=tools)
    names = [f"mcp__{SERVER_NAME}__{t.name}" for t in tools]
    return server, names
