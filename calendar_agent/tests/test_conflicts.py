"""One test group per conflict type."""

from calendar_agent.conflicts import find_conflicts, required_gap, travel_pairs

from .conftest import StubTravel, make


def kinds(conflicts):
    return sorted(c.kind for c in conflicts)


# ----- overlap -----------------------------------------------------------------

def test_overlap_detected(cfg):
    items = [make("a", "10:00", "11:00"), make("b", "10:30", "11:30")]
    assert kinds(find_conflicts(items, cfg)) == ["overlap"]


def test_back_to_back_online_items_need_min_break_not_overlap(cfg):
    items = [make("a", "10:00", "11:00", location="Zoom"), make("b", "11:00", "12:00", location="Zoom")]
    assert kinds(find_conflicts(items, cfg)) == ["buffer"]


def test_no_conflict_with_enough_break(cfg):
    items = [make("a", "10:00", "11:00"), make("b", "11:10", "12:00")]
    assert find_conflicts(items, cfg) == []


# ----- buffer (location based) -------------------------------------------------

def test_different_places_need_journey_plus_margin(cfg):
    travel = StubTravel({("Utrecht CS", "Amsterdam Zuid"): 35})
    a = make("a", "09:00", "10:00", location="Utrecht CS")
    b = make("b", "10:30", "11:30", location="Amsterdam Zuid")
    [c] = find_conflicts([a, b], cfg, travel)
    assert c.kind == "buffer" and "need 45" in c.detail  # 35 journey + 10 margin
    assert travel.calls == [("Utrecht CS", "Amsterdam Zuid")]


def test_journey_that_fits_is_fine(cfg):
    travel = StubTravel({("Utrecht CS", "Amsterdam Zuid"): 35})
    a = make("a", "09:00", "10:00", location="Utrecht CS")
    b = make("b", "10:45", "11:30", location="Amsterdam Zuid")
    assert find_conflicts([a, b], cfg, travel) == []


def test_unknown_journey_uses_default_travel_estimate(cfg):
    a = make("a", "09:00", "10:00", location="Leiden")
    b = make("b", "10:30", "11:00", location="Delft")
    gap, why = required_gap(a, b, cfg, StubTravel())
    assert gap == 40 and "estimated" in why


def test_online_or_no_location_needs_only_min_break(cfg):
    a = make("a", "09:00", "10:00", location="Leiden")
    online = make("b", "10:15", "11:00", location="https://meet.google.com/xyz")
    nowhere = make("c", "11:15", "12:00")
    travel = StubTravel()
    assert find_conflicts([a, online, nowhere], cfg, travel) == []
    assert travel.calls == []  # no journey looked up


def test_same_place_needs_only_min_break(cfg):
    a = make("a", "09:00", "10:00", location="Office")
    b = make("b", "10:10", "11:00", location="office")
    assert find_conflicts([a, b], cfg) == []


def test_travel_pairs_lists_only_consecutive_physical_moves(cfg):
    items = [make("a", "09:00", "10:00", location="Leiden"), make("b", "11:00", "12:00", location="Zoom"),
             make("c", "13:00", "14:00", location="Delft"), make("d", "15:00", "16:00", location="Leiden")]
    assert travel_pairs(items) == {("Delft", "Leiden")}


# ----- outside set hours -------------------------------------------------------

def test_starting_before_set_hours(cfg):
    assert kinds(find_conflicts([make("a", "07:30", "08:30")], cfg)) == ["outside_hours"]


def test_ending_after_set_hours(cfg):
    assert kinds(find_conflicts([make("a", "20:30", "21:30")], cfg)) == ["outside_hours"]


# ----- daily cap ---------------------------------------------------------------

def test_more_hours_than_cap(cfg):
    items = [make("a", "08:00", "12:00"), make("b", "12:10", "16:00"), make("c", "16:10", "18:00")]
    assert kinds(find_conflicts(items, cfg)) == ["daily_cap"]  # 9.67 h > 9 h


def test_exactly_at_cap_is_fine(cfg):
    items = [make("a", "08:00", "12:00"), make("b", "12:10", "17:10")]
    assert find_conflicts(items, cfg) == []


# ----- deadline without prep -----------------------------------------------------

def test_deadline_without_prep(cfg):
    d = make("d", "17:00", "17:00", title="Essay due", is_deadline=True)
    assert kinds(find_conflicts([d], cfg)) == ["no_prep"]


def test_deadline_with_prep_block(cfg):
    d = make("d", "17:00", "17:00", title="Essay due", is_deadline=True)
    p = make("p", "10:00", "12:00", title="Prep: Essay due")
    assert find_conflicts([d, p], cfg) == []


def test_prep_after_deadline_does_not_count(cfg):
    d = make("d", "09:00", "09:00", title="Essay due", is_deadline=True)
    p = make("p", "10:00", "12:00", title="Prep: Essay due")
    assert kinds(find_conflicts([d, p], cfg)) == ["no_prep"]


def test_prep_tag_counts(cfg):
    d = make("d", "17:00", "17:00", title="Essay due", is_deadline=True)
    p = make("p", "10:00", "12:00", title="Work on essay due #prep")
    assert find_conflicts([d, p], cfg) == []
