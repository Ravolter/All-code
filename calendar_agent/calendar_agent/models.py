"""Plain data types shared by the whole agent.

Everything the conflict checker and resolver work on is an `Item`: an existing
calendar event, a new item typed in chat, or a deadline found in Gmail. Keeping
this one shape means the pure logic in `conflicts.py` and `resolver.py` never
touches Google APIs and is easy to test with fake data.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timedelta
from enum import IntEnum

# Words in a location that mean "no travel needed".
ONLINE_MARKERS = ("online", "zoom", "teams", "meet.google", "google meet", "webex", "http")


class Category(IntEnum):
    """Default priority order: Work > Course > Personal (higher value wins)."""

    PERSONAL = 1
    COURSE = 2
    WORK = 3

    @classmethod
    def parse(cls, value: str | None) -> "Category":
        """Map 'work' / 'course' / 'personal' (any case) to a Category; unknown -> PERSONAL."""
        if not value:
            return cls.PERSONAL
        return {"work": cls.WORK, "course": cls.COURSE}.get(value.strip().lower(), cls.PERSONAL)


@dataclass(frozen=True)
class Item:
    """One thing that takes time in the calendar.

    `start`/`end` are timezone-aware datetimes. A deadline is a point in time
    (start == end) that needs prep time blocked out before it.
    """

    id: str
    title: str
    start: datetime
    end: datetime
    location: str = ""
    category: Category = Category.PERSONAL
    category_known: bool = True  # False = guessed; the agent should classify it
    description: str = ""
    # Safety facts: the agent may only move items I created with no other attendees.
    created_by_me: bool = True
    other_attendees: int = 0
    is_new: bool = False  # typed in chat / found in Gmail, not yet in the calendar
    is_deadline: bool = False
    # A fixed booking Google added from Gmail (flight, hotel) or an out-of-office
    # block: it occupies time and never moves, but it isn't "scheduled work", so
    # it doesn't count toward set hours or the daily cap.
    is_booking: bool = False
    tags: frozenset[str] = field(default_factory=frozenset)

    # ----- derived properties -------------------------------------------------

    @property
    def duration(self) -> timedelta:
        return self.end - self.start

    @property
    def is_online(self) -> bool:
        loc = self.location.lower()
        return any(marker in loc for marker in ONLINE_MARKERS)

    @property
    def physical_location(self) -> str | None:
        """The place I must physically be, or None for online / no-location items.

        Bookings return None too: a flight's location is where it *departs*, not
        where I am when it ends, so it can't be used to work out travel time.
        """
        if not self.location.strip() or self.is_online or self.is_booking:
            return None
        return self.location.strip()

    @property
    def is_prep_block(self) -> bool:
        """A block reserved to prepare for a deadline: title starts with 'Prep' or has #prep."""
        return self.title.lower().startswith("prep") or "prep" in self.tags

    def moved(self, new_start: datetime) -> "Item":
        """Return a copy of this item shifted to `new_start`, same duration."""
        return replace(self, start=new_start, end=new_start + self.duration)


def parse_tags(*texts: str) -> frozenset[str]:
    """Collect '#tag' words from title/description, lower-cased, without the '#'."""
    tags = set()
    for text in texts:
        for word in (text or "").split():
            if word.startswith("#") and len(word) > 1:
                tags.add(word[1:].strip(".,;:!?)").lower())
    return frozenset(tags)


@dataclass(frozen=True)
class Conflict:
    """A rule broken in the calendar. `items` are the ids involved (first = the 'cause')."""

    kind: str  # overlap | buffer | outside_hours | daily_cap | no_prep
    items: tuple[str, ...]
    detail: str


@dataclass(frozen=True)
class Change:
    """A fix the resolver suggests.

    `auto` is True when the safety rules allow the agent to apply it on its
    own; otherwise it is a proposal that waits for my explicit 'yes'.
    """

    id: str
    action: str  # move | create_prep
    item_id: str
    title: str
    old_start: datetime | None
    old_end: datetime | None
    new_start: datetime
    new_end: datetime
    reason: str
    auto: bool

    def describe(self) -> str:
        fmt = "%a %d %b %H:%M"
        if self.action == "create_prep":
            where = f"add prep block {self.new_start:{fmt}}-{self.new_end:%H:%M}"
        else:
            where = (
                f"{self.old_start:{fmt}}-{self.old_end:%H:%M} -> "
                f"{self.new_start:{fmt}}-{self.new_end:%H:%M}"
            )
        kind = "AUTO" if self.auto else "NEEDS YOUR YES"
        return f"[{self.id}] {kind}: '{self.title}' {where}. Why: {self.reason}"
