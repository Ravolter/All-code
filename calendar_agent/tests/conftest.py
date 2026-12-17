"""Fake calendar data for the unit tests.

All tests use Monday 4 January 2027 in Amsterdam, with "now" the evening
before, so nothing is in the past.
"""

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pytest

from calendar_agent.config import Config
from calendar_agent.models import Category, Item, parse_tags

TZ = ZoneInfo("Europe/Amsterdam")
NOW = datetime(2027, 1, 3, 20, 0, tzinfo=TZ)


def at(hhmm: str, day: int = 4) -> datetime:
    h, m = map(int, hhmm.split(":"))
    return datetime(2027, 1, day, h, m, tzinfo=TZ)


def make(id, start, end, title=None, day=4, category="personal", **kw) -> Item:
    """Build an Item; tags are read from the title like the real agent does."""
    title = title or id
    return Item(
        id=id, title=title, start=at(start, day), end=at(end, day),
        category=Category.parse(category), tags=parse_tags(title, kw.pop("description", "")), **kw,
    )


@pytest.fixture
def cfg() -> Config:
    return Config(day_start="08:00", day_end="21:00", daily_cap_hours=9, min_break_minutes=10,
                  default_travel_minutes=30, travel_margin_minutes=10, prep_minutes=60,
                  prep_window_days=3, search_days=7, timezone="Europe/Amsterdam")


class StubTravel:
    """Stands in for the travel-time subagent: fixed journey times, records each lookup."""

    def __init__(self, table=None):
        self.table = {(o.lower(), d.lower()): m for (o, d), m in (table or {}).items()}
        self.calls = []

    def __call__(self, origin, destination):
        self.calls.append((origin, destination))
        return self.table.get((origin.lower(), destination.lower()))


@pytest.fixture
def now():
    return NOW


__all__ = ["at", "make", "StubTravel", "NOW", "timedelta"]
