# Calendar conflict agent

A terminal chat agent that keeps my Google Calendar free of conflicts. It reads my
calendar and Gmail, takes new items I type, finds clashes, and fixes them by
moving the lower-priority item to the nearest free slot. Before it moves an
event, it looks up the real public-transport journey time.

Built with the [Claude Agent SDK for Python](https://code.claude.com/docs/en/agent-sdk/overview)
and the official Google Calendar and Gmail APIs.

```text
you> Add a 1-hour gym session tomorrow at 9:30 at Basic-Fit Utrecht Centrum
  · add_item
  · travel_needed
  · travel-time agent: Travel time Amsterdam Zuid to Utrecht
  · record_travel_time
  · check_conflicts
agent> Gym overlaps Team planning (09:00-10:00, work, has attendees). Work wins over
       personal, so I put Gym at 14:15-15:15. The train from the dentist in
       Amsterdam Zuid takes 23 min (Trainline), so that leaves enough time.
```

## What it checks

| Conflict | Rule |
|---|---|
| Overlap | Two items share time. |
| Buffer | Every gap between items is at least the minimum break. Consecutive items in **different places** need the journey time plus a 10-minute margin. Online items and items with no location need only the minimum break. |
| Set hours | No item starts before `day_start` or ends after `day_end`. |
| Daily cap | No day holds more than `daily_cap_hours` of scheduled items. |
| Deadline prep | Every deadline has a prep block ("Prep: …" or `#prep`) in the days before it. |

## Reading Gmail

The agent has three read-only Gmail tools:

- **`scan_gmail`** lists recent emails whose subject contains an invitation,
  appointment or deadline word, in **English or Dutch** ("uitnodiging",
  "afspraak", "uiterlijk" …), or that have a calendar attachment. It's a quick
  sweep, not a full search.
- **`search_gmail`** runs any Gmail search, such as "find my home battery
  installation". Many confirmation emails have subjects like "It's happening in
  a week!" that no keyword list catches.
- **`read_email`** opens one email to find the date, time and address, which a
  preview snippet rarely shows.

## How it fixes conflicts

Priority, highest first:

1. `#keep` never moves.
2. `#p1` is top priority.
3. **Work**, then **Course**, then **Personal**.

There are two ways to override the order for a single event:

- **A tag** in the event's title or description: `#keep` or `#p1`.
- **Telling the agent in chat**: for example, "don't move the dentist today". This lasts for the session only.

**Bookings** are fixed. Google adds flights and reservations from Gmail and
marks them "free", and out-of-office blocks work the same way. The agent counts
these as busy and never moves them. They don't count toward set hours or the
daily cap: an early flight isn't a scheduling mistake. Working-location and
birthday entries are ignored.

The lower-priority item moves to the **nearest** start time, searched in
15-minute steps later and earlier, that creates **no new conflict**. That
includes travel time to and from the new slot. A move can create a journey
nobody has looked up yet. In that case the agent looks it up and checks the
plan again. Every change is reported with where it moved from, where to, and
why.

## Design: main agent + travel-time subagent

```mermaid
flowchart LR
    me([me in the terminal]) <--> main
    subgraph main["Main agent - Claude Opus 5.5"]
      direction TB
      tools["calendar tools<br/>(in-process MCP server)"]
    end
    main -- "Agent tool: origin, destination,<br/>arrival time, default" --> sub
    sub["travel-time subagent<br/>Claude Haiku 5.5<br/>WebSearch + WebFetch only"] -- '{"minutes", "source", "status"}' --> main
    tools --> logic["conflicts.py · priority.py · resolver.py<br/>(pure Python, unit-tested)"]
    tools --> google["google_client.py<br/>Calendar (events) · Gmail (read-only)"]
    tools --> log[("data/changes.jsonl<br/>undo log")]
```

**The rules live in Python, not in the prompt.** Conflict detection, priority,
slot search and the safety checks are plain, deterministic functions
([`conflicts.py`](calendar_agent/conflicts.py), [`priority.py`](calendar_agent/priority.py),
[`resolver.py`](calendar_agent/resolver.py)). The model decides what to do next.
It reads the calendar, asks me for missing details, classifies events, and
delegates journey lookups. It then explains the plan the code produced. This
makes the behaviour testable and the explanations trustworthy.

**The travel-time subagent keeps web pages out of the main context.** It is
defined with the SDK's `agents` option ([`agent.py`](calendar_agent/agent.py)). It runs
in its own context window, and its search results and fetched pages stay
there. Only a three-field JSON answer comes back. The main agent cannot use
the web itself: a `PreToolUse` hook denies `WebSearch` and `WebFetch` unless
the call carries a subagent `agent_id`.

**Model choice for the subagent: Claude Haiku 5.5.** The job is narrow: search,
open a page or two, read a number, add up legs. That needs reliability more
than deep reasoning. In testing, Haiku 5.5 returned a sourced time on every run
of the live route test (46–52 min for Amsterdam Centraal → Utrecht Science
Park, which is train plus tram). It costs about $0.02–0.04 per lookup, against
roughly 10× that on Opus. The main agent stays on Claude Opus 5.5 because it
handles the open-ended part: talking to me, judging categories, and
explaining trade-offs. Found journey times are cached in
`data/travel_cache.json`, so the same journey is looked up once.

## Safety rules

Each rule is enforced in code, not left to the prompt.

| Rule | Where |
|---|---|
| Moves on its own only events **I created** with **no other attendees**. | `priority.can_auto_move`; checked again in `CalendarClient.move_event` |
| Anything else is a proposal. It is applied only after I type `y` at a terminal prompt that the model can't answer. | `Session.apply` → `ask_in_terminal` |
| Gmail items are added only after a `y` in the terminal, because email can contain prompt injection. | `Session.apply` |
| Never deletes, never replies to or declines invitations: those API calls don't exist in the code. | `google_client.py` |
| Gmail uses the `gmail.readonly` scope. Calendar uses `calendar.events` (no calendar-level admin). | `google_client.SCOPES` |
| Every change is logged with old and new times. `undo` moves an event back. | `changelog.py`, `python -m calendar_agent undo` |
| The agent sees only its own tools. Claude Code settings, CLAUDE.md, auto-memory and claude.ai connectors are switched off, and any tool not pre-approved is denied (`permission_mode="dontAsk"`). | `agent.build_options` |
| Spend cap of $2 per run. | `max_budget_usd` |

## Setup

Requires Python 3.10+.

```bash
cd calendar_agent
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Claude access: either set an API key from
[console.anthropic.com](https://console.anthropic.com) with
`export ANTHROPIC_API_KEY=<your key>`, or leave it unset to use your Claude Code
login.

### Google OAuth setup (one time)

1. In the [Google Cloud console](https://console.cloud.google.com/), create a
   project. Enable the **Google Calendar API** and the **Gmail API**.
2. Open **Google Auth platform → Branding** and fill in an app name and your
   email address.
3. Open **Audience**. For a personal Gmail account choose **External**, and add
   your own address under **Test users**.
4. Open **Data access → Add or remove scopes**. Add
   `.../auth/calendar.events` and `.../auth/gmail.readonly`.
5. Open **Clients → Create client → Desktop app**. Download the JSON and save it
   as `calendar_agent/credentials.json`.
6. The first run opens a browser to sign in. Google warns that the app isn't
   verified: click **Advanced → Go to (app name)**. The token is saved to
   `token.json`. Leave the app in **Testing**. Google then asks you to sign in
   again every 7 days, and the agent reopens the browser when that happens.

`credentials.json`, `token.json`, `config.json` and `data/` are git-ignored.
They hold secrets, or my calendar and email content.

### Config

On the first run the agent asks for your set hours, daily cap, minimum break
and default travel time. It saves them to `config.json`. See
[`config.example.json`](config.example.json) for all the fields. Re-run the
questions with `python -m calendar_agent setup`.

## Run

```bash
python -m calendar_agent --dry-run   # read-only: report conflicts and planned fixes, change nothing
python -m calendar_agent             # chat: add items, check, apply fixes
python -m calendar_agent undo        # move a logged change back
python -m calendar_agent travel "Amsterdam Centraal" "Utrecht Science Park" "2027-01-11 09:30"
```

In chat, items with a missing time, duration or location get a question, not a
guess. A typical dry run costs about $0.20; a travel lookup about $0.06.

## Tests

```bash
python -m pytest                                    # 72 unit tests, no network
RUN_LIVE=1 python -m pytest tests/test_travel_live.py -s   # real travel-time lookup
```

The unit tests use a fake calendar and a stubbed travel lookup. They cover:

- each conflict type
- the priority order and both override methods
- the safety rules
- missing-detail questions
- the dry-run guard
- a fix whose nearest slot would break a travel buffer

## Project layout

```text
calendar_agent/
├── __main__.py       CLI: chat, --dry-run, undo, travel
├── agent.py          Agent SDK options, system prompt, travel-time subagent, web hook
├── tools.py          the main agent's tools (in-process MCP server)
├── session.py        session state + tool actions (testable without the SDK)
├── conflicts.py      the five conflict rules
├── priority.py       priority order, overrides, who may move
├── resolver.py       nearest-free-slot planning
├── google_client.py  Calendar + Gmail API wrappers, with the safety checks
├── changelog.py      undo log
├── config.py         settings + first-run questions
└── models.py         Item, Conflict, Change
```

## Known limits

- **Journey times rarely come from 9292 or Google Maps.** Both are rendered with
  JavaScript, so WebFetch usually can't read their times. The subagent falls
  back to sources that state durations in the page text (Trainline, Rome2rio,
  NS). Times are station-to-station or typical durations, not timetables for
  the exact departure.
- **Travel to and from bookings** isn't modelled. A flight's location is its
  departure airport, so only the minimum break applies around it.
- **Recurring events** move one occurrence at a time.
- **Set hours** are one daily window, not per weekday.
- **Deadlines** are matched to prep blocks by title.
