"""Priority order, both override methods, safety rules and slot search."""

from calendar_agent.conflicts import find_conflicts
from calendar_agent.resolver import resolve

from .conftest import StubTravel, at, make


def apply(items, plan):
    """The calendar after every planned move is applied."""
    by_id = {i.id: i for i in items}
    for ch in plan.changes:
        if ch.action == "move":
            by_id[ch.item_id] = by_id[ch.item_id].moved(ch.new_start)
    return list(by_id.values())


def moved_ids(plan):
    return [c.item_id for c in plan.changes if c.action == "move"]


# ----- priority order: Work > Course > Personal --------------------------------------

def test_personal_gives_way_to_course(cfg, now):
    items = [make("gym", "10:00", "11:00", category="personal"),
             make("lecture", "10:00", "11:00", category="course")]
    plan = resolve(items, cfg, now=now)
    assert moved_ids(plan) == ["gym"]
    assert find_conflicts(apply(items, plan), cfg) == []


def test_course_gives_way_to_work(cfg, now):
    items = [make("lecture", "14:00", "15:00", category="course"),
             make("report", "14:30", "15:30", category="work")]
    plan = resolve(items, cfg, now=now)
    assert moved_ids(plan) == ["lecture"]


def test_tie_moves_the_new_item(cfg, now):
    items = [make("old", "10:00", "11:00", category="work"),
             make("new", "10:00", "11:00", category="work", is_new=True)]
    assert moved_ids(resolve(items, cfg, now=now)) == ["new"]


def test_nearest_slot_is_chosen(cfg, now):
    items = [make("work", "10:00", "11:00", category="work"),
             make("gym", "10:30", "11:30", category="personal")]
    [change] = resolve(items, cfg, now=now).changes
    assert change.new_start == at("11:15")  # right after work + 10 min break
    assert "gives way" in change.reason and change.auto


# ----- override 1: tag in the title or description ----------------------------------

def test_keep_tag_never_moves_even_if_lower_priority(cfg, now):
    items = [make("dentist", "10:00", "11:00", title="Dentist #keep", category="personal"),
             make("report", "10:00", "11:00", category="work")]
    assert moved_ids(resolve(items, cfg, now=now)) == ["report"]


def test_p1_tag_beats_work(cfg, now):
    items = [make("exam", "10:00", "11:00", title="Exam", description="#p1", category="course"),
             make("report", "10:00", "11:00", category="work")]
    assert moved_ids(resolve(items, cfg, now=now)) == ["report"]


def test_two_keeps_cannot_be_resolved(cfg, now):
    items = [make("a", "10:00", "11:00", title="A #keep"), make("b", "10:00", "11:00", title="B #keep")]
    plan = resolve(items, cfg, now=now)
    assert plan.changes == [] and [c.kind for c in plan.unresolved] == ["overlap"]


# ----- override 2: told in chat (one-off) --------------------------------------------

def test_chat_keep_override(cfg, now):
    items = [make("gym", "10:00", "11:00", category="personal"),
             make("report", "10:00", "11:00", category="work")]
    assert moved_ids(resolve(items, cfg, overrides={"gym": "keep"}, now=now)) == ["report"]


def test_chat_p1_override(cfg, now):
    items = [make("call", "10:00", "11:00", category="personal"),
             make("report", "10:00", "11:00", category="work")]
    assert moved_ids(resolve(items, cfg, overrides={"call": "p1"}, now=now)) == ["report"]


# ----- safety: only my own events with no other attendees move on their own ---------

def test_event_with_attendees_is_only_proposed(cfg, now):
    items = [make("sync", "10:00", "11:00", category="personal", other_attendees=2),
             make("report", "10:00", "11:00", category="work")]
    [change] = resolve(items, cfg, now=now).changes
    assert change.item_id == "sync" and change.auto is False


def test_event_created_by_someone_else_is_only_proposed(cfg, now):
    items = [make("invite", "10:00", "11:00", category="course", created_by_me=False),
             make("report", "10:00", "11:00", category="work")]
    [change] = resolve(items, cfg, now=now).changes
    assert change.auto is False


# ----- a fix that would have created a new conflict ---------------------------------

def test_slot_that_breaks_travel_buffer_is_skipped(cfg, now):
    """Moving 'gym' to 11:15 would leave too little time to reach the office by 12:00,
    so the resolver must skip that slot and pick one that creates no new conflict."""
    travel = StubTravel({("Gym Leiden", "Office Amsterdam"): 50, ("Office Amsterdam", "Gym Leiden"): 50})
    items = [
        make("meeting", "10:00", "11:00", category="work", location="Zoom"),
        make("gym", "10:30", "11:30", category="personal", location="Gym Leiden"),
        make("office", "12:30", "16:00", category="work", location="Office Amsterdam"),
    ]
    plan = resolve(items, cfg, travel=travel, now=now)
    [change] = plan.changes
    naive = at("11:15")  # first slot free of overlaps; would end 12:15, needs 60 min to the office
    assert change.new_start != naive
    after = apply(items, plan)
    assert find_conflicts(after, cfg, travel) == []


def test_slot_in_the_past_is_never_used(cfg):
    items = [make("work", "10:00", "11:00", category="work"), make("gym", "10:00", "11:00")]
    plan = resolve(items, cfg, now=at("10:30"))
    assert plan.changes[0].new_start >= at("10:30")


def test_outside_hours_item_moves_into_hours(cfg, now):
    items = [make("study", "06:30", "07:30", category="course")]
    [change] = resolve(items, cfg, now=now).changes
    assert change.new_start == at("08:00")


def test_daily_cap_moves_lowest_priority_to_another_day(cfg, now):
    items = [make("w1", "08:00", "12:00", category="work"), make("w2", "12:10", "16:00", category="work"),
             make("hobby", "16:10", "18:00", category="personal")]
    plan = resolve(items, cfg, now=now)
    [change] = plan.changes
    assert change.item_id == "hobby" and change.new_start.date() != at("16:10").date()
    assert find_conflicts(apply(items, plan), cfg) == []


def test_missing_prep_proposes_a_prep_block(cfg, now):
    items = [make("d", "17:00", "17:00", title="Essay due", is_deadline=True),
             make("work", "15:00", "16:55", category="work")]
    [change] = resolve(items, cfg, now=now).changes
    assert change.action == "create_prep" and change.auto is False
    # 16:00-17:00 would overlap 'work', so the block goes earlier, with a 10 min break
    assert change.new_end <= at("14:50")
    prep = make("prep", change.new_start.strftime("%H:%M"), change.new_end.strftime("%H:%M"),
                title="Prep: Essay due", day=change.new_start.day)
    assert find_conflicts(items + [prep], cfg) == []


def test_report_lists_changes(cfg, now):
    items = [make("work", "10:00", "11:00", category="work"), make("gym", "10:00", "11:00")]
    text = resolve(items, cfg, now=now).report()
    assert "overlap" in text and "AUTO" in text and "'gym'" in text


# ----- bookings (flights from Gmail, out of office) --------------------------------

def test_gym_overlapping_a_flight_moves_not_the_flight(cfg, now):
    items = [make("flight", "17:00", "19:00", title="Flight to Lisbon", is_booking=True, location="Amsterdam AMS"),
             make("gym", "18:00", "19:00", location="online")]
    plan = resolve(items, cfg, now=now)
    assert moved_ids(plan) == ["gym"]


def test_early_long_flights_are_not_set_hours_or_cap_conflicts(cfg, now):
    items = [make("f1", "05:30", "09:30", title="Flight 1", is_booking=True, location="Rome FCO"),
             make("f2", "13:30", "20:30", title="Flight 2", is_booking=True, location="Madrid MAD")]
    assert find_conflicts(items, cfg) == []


def test_connecting_flights_need_no_journey_lookup(cfg, now):
    """A flight's location is its departure airport, so it can't drive a travel buffer."""
    travel = StubTravel()
    items = [make("f1", "05:30", "09:30", title="Flight to Madrid", is_booking=True, location="Rome FCO"),
             make("f2", "13:30", "20:30", title="Flight to Amsterdam", is_booking=True, location="Madrid MAD")]
    assert find_conflicts(items, cfg, travel) == [] and travel.calls == []
