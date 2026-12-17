"""Session actions with a fake calendar: missing details, safety rules, logging, dry run."""

import asyncio

import pytest

from calendar_agent import changelog
from calendar_agent.conflicts import find_conflicts
from calendar_agent.session import Session, ToolError

from .conftest import NOW, make


class FakeCalendar:
    def __init__(self, items):
        self.items = items
        self.moves, self.created = [], []

    def list_items(self, days, now=None):
        return list(self.items)

    def move_event(self, event_id, new_start, new_end, approved=False):
        self.moves.append((event_id, new_start, approved))

    def create_event(self, item):
        self.created.append(item)
        return f"evt-{len(self.created)}"


def answers(*replies):
    """A stand-in for the terminal y/N prompt that records every question."""
    asked = []
    it = iter(replies)

    async def confirm(question):
        asked.append(question)
        return next(it)
    confirm.asked = asked
    return confirm


@pytest.fixture(autouse=True)
def tmp_log(tmp_path, monkeypatch):
    monkeypatch.setattr(changelog, "LOG_PATH", tmp_path / "changes.jsonl")
    return tmp_path / "changes.jsonl"


def session(cfg, items, tmp_path, **kw):
    s = Session(cfg, calendar=FakeCalendar(items), now=NOW, travel_cache_path=tmp_path / "travel.json", **kw)
    s.load_calendar()
    return s


# ----- asking instead of guessing ------------------------------------------------------

@pytest.mark.parametrize("kwargs, missing", [
    (dict(start="10:00", duration_minutes=60), "location"),
    (dict(start="10:00", location="online"), "duration"),
    (dict(duration_minutes=60, location="online"), "start time"),
])
def test_missing_details_are_asked_not_guessed(cfg, tmp_path, kwargs, missing):
    s = session(cfg, [], tmp_path)
    with pytest.raises(ToolError, match=missing):
        s.add_item("Yoga", "2027-01-04", **kwargs)
    assert s.new_items == {}


def test_deadline_needs_only_date_and_time(cfg, tmp_path):
    s = session(cfg, [], tmp_path)
    s.add_item("Essay", "2027-01-04", start="17:00", kind="deadline", category="course")
    [item] = s.new_items.values()
    assert item.is_deadline and item.start == item.end


# ----- travel times from the subagent -----------------------------------------------------

def test_travel_answer_is_validated(cfg, tmp_path):
    s = session(cfg, [], tmp_path)
    with pytest.raises(ToolError):
        s.record_travel("A", "B", 9999, "https://9292.nl", "found")
    with pytest.raises(ToolError):
        s.record_travel("A", "B", 30, "javascript:alert(1)", "found")
    s.record_travel("A", "B", 30, "https://9292.nl/x", "found")
    assert s.travel_lookup("a", "b") == 30


def test_only_found_times_are_cached_between_sessions(cfg, tmp_path):
    s = session(cfg, [], tmp_path)
    s.record_travel("A", "B", 25, "https://9292.nl/x", "found")
    s.record_travel("C", "D", 30, "", "estimated")
    again = Session(cfg, travel_cache_path=tmp_path / "travel.json")
    assert again.travel_lookup("A", "B") == 25 and again.travel_lookup("C", "D") is None


def test_travel_needed_lists_unknown_journeys(cfg, tmp_path):
    items = [make("a", "09:00", "10:00", location="Leiden"), make("b", "11:00", "12:00", location="Delft")]
    s = session(cfg, items, tmp_path)
    assert "origin: Leiden | destination: Delft" in s.travel_needed()
    s.record_travel("Leiden", "Delft", 30, "https://9292.nl/x", "found")
    assert s.travel_needed() == "All journey times are known."


# ----- applying changes: safety rules ---------------------------------------------------

def test_dry_run_never_writes(cfg, tmp_path):
    s = session(cfg, [make("w", "10:00", "11:00", category="work"), make("g", "10:00", "11:00")],
                tmp_path, read_only=True)
    s.check()
    with pytest.raises(ToolError, match="Dry run"):
        asyncio.run(s.apply(["c1"]))
    assert s.calendar.moves == []


def test_auto_move_is_applied_and_logged(cfg, tmp_path, tmp_log):
    s = session(cfg, [make("w", "10:00", "11:00", category="work"), make("g", "10:00", "11:00")], tmp_path,
                confirm=answers())
    s.check()
    out = asyncio.run(s.apply(["c1"]))
    assert s.calendar.moves[0][0] == "g" and s.calendar.moves[0][2] is False  # not "approved": it's allowed
    [entry] = changelog.read(tmp_log)
    assert entry["old_start"].startswith("2027-01-04T10:00") and entry["new_start"] and "moved 'g'" in out


def test_proposal_needs_a_yes_in_the_terminal(cfg, tmp_path):
    items = [make("w", "10:00", "11:00", category="work"), make("g", "10:00", "11:00", other_attendees=1)]
    s = session(cfg, items, tmp_path, confirm=answers(False))
    s.check()
    out = asyncio.run(s.apply(["c1"]))
    assert s.calendar.moves == [] and "you said no" in out


def test_proposal_applied_after_yes(cfg, tmp_path):
    items = [make("w", "10:00", "11:00", category="work"), make("g", "10:00", "11:00", other_attendees=1)]
    confirm = answers(True)
    s = session(cfg, items, tmp_path, confirm=confirm)
    s.check()
    asyncio.run(s.apply(["c1"]))
    assert s.calendar.moves[0][2] is True and len(confirm.asked) == 1


def test_new_chat_item_is_placed_in_free_slot_and_created(cfg, tmp_path):
    s = session(cfg, [make("w", "10:00", "11:00", category="work")], tmp_path, confirm=answers())
    s.add_item("Gym", "2027-01-04", start="10:00", duration_minutes=60, location="online", category="personal")
    s.check()
    asyncio.run(s.apply([c.id for c in s.plan.changes]))
    [created] = s.calendar.created
    assert created.title == "Gym" and created.start.hour == 11 and s.calendar.moves == []


def test_gmail_items_need_a_yes_before_they_are_added(cfg, tmp_path):
    s = session(cfg, [], tmp_path, confirm=answers(False))
    s.add_item("Webinar", "2027-01-05", start="15:00", duration_minutes=60, location="online",
               category="course", source="gmail")
    s.check()
    asyncio.run(s.apply([]))
    assert s.calendar.created == []


def test_chat_override_changes_who_moves(cfg, tmp_path):
    s = session(cfg, [make("w", "10:00", "11:00", category="work"), make("g", "10:00", "11:00")], tmp_path)
    s.set_override("g", "keep")
    s.check()
    assert s.plan.changes[0].item_id == "w"


def test_journeys_created_by_a_move_are_looked_up_then_rechecked(cfg, tmp_path):
    """Moving the gym after the dentist creates a journey nobody looked up yet.
    The check must say so; after the lookup the new plan has no conflict."""
    items = [make("w", "09:00", "10:00", category="work", location="Office Amsterdam"),
             make("g", "09:30", "10:30", location="Gym Utrecht"),
             make("d", "11:00", "11:30", title="Dentist #keep", location="Amsterdam Zuid")]
    s = session(cfg, items, tmp_path)
    s.record_travel("Office Amsterdam", "Gym Utrecht", 40, "https://9292.nl/x", "found")
    s.record_travel("Gym Utrecht", "Amsterdam Zuid", 40, "https://9292.nl/x", "found")
    s.record_travel("Office Amsterdam", "Amsterdam Zuid", 20, "https://9292.nl/x", "found")

    assert "default travel time" in s.check()
    assert "origin: Amsterdam Zuid | destination: Gym Utrecht" in s.travel_needed()

    s.record_travel("Amsterdam Zuid", "Gym Utrecht", 45, "https://9292.nl/x", "found")
    report = s.check()
    assert "default travel time" not in report
    assert find_conflicts(s.planned_layout, cfg, s.travel_lookup) == []
