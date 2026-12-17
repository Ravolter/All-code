"""Google event conversion and the agent wiring (no network, no model calls)."""

import asyncio

from calendar_agent import agent
from calendar_agent.config import Config
from calendar_agent.google_client import event_to_item
from calendar_agent.models import Category
from calendar_agent.session import Session


def event(**kw):
    base = {"id": "e1", "summary": "Standup", "start": {"dateTime": "2027-01-04T10:00:00+01:00"},
            "end": {"dateTime": "2027-01-04T10:30:00+01:00"}, "creator": {"self": True},
            "organizer": {"self": True}}
    base.update(kw)
    return base


def test_my_solo_event_is_movable():
    item = event_to_item(event())
    assert item.created_by_me and item.other_attendees == 0 and not item.category_known


def test_attendees_are_counted_but_rooms_and_me_are_not():
    item = event_to_item(event(attendees=[{"email": "me", "self": True}, {"email": "a"},
                                          {"email": "room", "resource": True}]))
    assert item.other_attendees == 1


def test_invite_from_someone_else_is_not_mine():
    item = event_to_item(event(creator={"email": "boss"}, organizer={"email": "boss"}))
    assert not item.created_by_me


def test_all_day_free_and_declined_events_are_ignored():
    assert event_to_item(event(start={"date": "2027-01-04"}, end={"date": "2027-01-05"})) is None
    assert event_to_item(event(transparency="transparent")) is None
    assert event_to_item(event(attendees=[{"self": True, "responseStatus": "declined"}])) is None


def test_category_and_tags_from_title():
    item = event_to_item(event(summary="Thesis call #course #keep"))
    assert item.category == Category.COURSE and item.category_known and "keep" in item.tags


def test_stored_deadline_is_recognised():
    item = event_to_item(event(summary="Deadline: Essay", end={"dateTime": "2027-01-04T10:00:00+01:00"}))
    assert item.is_deadline


def flight(**kw):
    return event(summary="Flight to Madrid (XX 123)", eventType="fromGmail", transparency="transparent",
                 location="Rome FCO", **kw)


def test_flight_from_gmail_blocks_time_and_never_moves():
    item = event_to_item(flight())
    assert item is not None and item.is_booking and "keep" in item.tags


def test_working_location_is_ignored():
    assert event_to_item(event(eventType="workingLocation")) is None


# ----- agent wiring -------------------------------------------------------------------

def test_travel_subagent_has_only_web_tools_and_a_small_model():
    sub = agent.travel_agent()
    assert sub.tools == ["WebSearch", "WebFetch"] and sub.model == "claude-haiku-5-5"


def test_main_agent_is_opus_and_isolated():
    opts = agent.build_options(Session(Config()))
    assert opts.model == "claude-opus-5-5"
    assert opts.permission_mode == "dontAsk" and opts.setting_sources == [] and opts.strict_mcp_config
    assert opts.env["ENABLE_CLAUDEAI_MCP_SERVERS"] == "false"
    assert set(opts.agents) == {"travel-time"}
    assert not any("delete" in t for t in opts.allowed_tools)


def test_web_tools_blocked_for_main_agent_allowed_for_subagent():
    main = asyncio.run(agent.block_web_for_main_agent({"tool_name": "WebSearch"}, "t1", None))
    sub = asyncio.run(agent.block_web_for_main_agent({"tool_name": "WebSearch", "agent_id": "a1"}, "t2", None))
    assert main["hookSpecificOutput"]["permissionDecision"] == "deny" and sub == {}
