"""Conflict detection: pure functions over a list of Items.

Five rules are checked:

* overlap        two items share time
* buffer         the gap between consecutive items is too short. Different
                 physical places need journey time + a margin; online or
                 no-location items need only the minimum break
* outside_hours  an item starts before or ends after my set hours
* daily_cap      a day holds more scheduled hours than my cap
* no_prep        a deadline has no prep block before it

Journey times come from a `TravelLookup` function. In the running agent it
reads times the travel-time subagent has found; in tests it is a stub.
"""

from __future__ import annotations

from collections import defaultdict
from datetime import timedelta
from typing import Callable, Iterable

from .config import Config
from .models import Conflict, Item

# (origin, destination) -> journey minutes, or None if unknown.
TravelLookup = Callable[[str, str], int | None]


def no_travel_data(origin: str, destination: str) -> None:
    """A TravelLookup that knows nothing, so every journey uses the config default."""
    return None


def required_gap(a: Item, b: Item, cfg: Config, travel: TravelLookup) -> tuple[int, str]:
    """Minutes needed between `a` ending and `b` starting, plus a short explanation."""
    origin, dest = a.physical_location, b.physical_location
    if origin and dest and origin.lower() != dest.lower():
        minutes = travel(origin, dest)
        note = "journey"
        if minutes is None:
            minutes, note = cfg.default_travel_minutes, "estimated journey"
        total = max(cfg.min_break_minutes, minutes + cfg.travel_margin_minutes)
        return total, f"{note} {minutes} min + {cfg.travel_margin_minutes} min margin"
    return cfg.min_break_minutes, "minimum break"


def _timed(items: Iterable[Item]) -> list[Item]:
    """Items that occupy time (deadlines are points, not blocks), sorted by start."""
    return sorted((i for i in items if not i.is_deadline), key=lambda i: (i.start, i.end))


def _hm(item: Item, cfg: Config) -> str:
    s, e = item.start.astimezone(cfg.tz), item.end.astimezone(cfg.tz)
    return f"{s:%a %d %b %H:%M}-{e:%H:%M}"


def find_overlaps(items: list[Item], cfg: Config) -> list[Conflict]:
    found = []
    timed = _timed(items)
    for i, a in enumerate(timed):
        for b in timed[i + 1:]:
            if b.start >= a.end:
                break  # sorted by start: nothing later can overlap `a`
            found.append(Conflict(
                "overlap", (a.id, b.id),
                f"'{a.title}' ({_hm(a, cfg)}) overlaps '{b.title}' ({_hm(b, cfg)})",
            ))
    return found


def find_buffer_problems(items: list[Item], cfg: Config, travel: TravelLookup) -> list[Conflict]:
    """Check each item against the next item that starts after it ends."""
    found = []
    timed = _timed(items)
    for a in timed:
        following = [b for b in timed if b.id != a.id and b.start >= a.end]
        if not following:
            continue
        b = min(following, key=lambda x: x.start)
        if b.start.astimezone(cfg.tz).date() != a.end.astimezone(cfg.tz).date():
            continue  # overnight gap: not a buffer problem
        gap = int((b.start - a.end).total_seconds() // 60)
        needed, why = required_gap(a, b, cfg, travel)
        if gap < needed:
            found.append(Conflict(
                "buffer", (a.id, b.id),
                f"only {gap} min between '{a.title}' and '{b.title}', need {needed} ({why})",
            ))
    return found


def find_outside_hours(items: list[Item], cfg: Config) -> list[Conflict]:
    found = []
    for item in _timed(items):
        if item.is_booking:
            continue  # a 05:25 flight is not a scheduling mistake
        s, e = item.start.astimezone(cfg.tz), item.end.astimezone(cfg.tz)
        if s.time() < cfg.start_time or e.time() > cfg.end_time or e.date() != s.date():
            found.append(Conflict(
                "outside_hours", (item.id,),
                f"'{item.title}' ({_hm(item, cfg)}) is outside your hours {cfg.day_start}-{cfg.day_end}",
            ))
    return found


def find_daily_cap(items: list[Item], cfg: Config) -> list[Conflict]:
    by_day: dict = defaultdict(list)
    for item in _timed(items):
        if not item.is_booking:  # bookings block time but aren't workload
            by_day[item.start.astimezone(cfg.tz).date()].append(item)
    found = []
    for day, day_items in sorted(by_day.items()):
        hours = sum((i.duration for i in day_items), timedelta()).total_seconds() / 3600
        if hours > cfg.daily_cap_hours:
            found.append(Conflict(
                "daily_cap", tuple(i.id for i in day_items),
                f"{day:%a %d %b} has {hours:.1f} h scheduled, cap is {cfg.daily_cap_hours:g} h",
            ))
    return found


def deadline_key(title: str) -> str:
    """The part of a deadline title a prep block must mention: no tags, lower-case."""
    text = " ".join(w for w in title.lower().split() if not w.startswith("#")).strip()
    for prefix in ("deadline:", "due:"):
        text = text.removeprefix(prefix).strip()
    return text


def has_prep(deadline: Item, items: list[Item], cfg: Config) -> bool:
    window_start = deadline.start - timedelta(days=cfg.prep_window_days)
    key = deadline_key(deadline.title)
    return any(
        p.is_prep_block and key in p.title.lower()
        and window_start <= p.start and p.end <= deadline.start
        for p in items if not p.is_deadline
    )


def find_missing_prep(items: list[Item], cfg: Config) -> list[Conflict]:
    return [
        Conflict("no_prep", (d.id,),
                 f"deadline '{d.title}' ({d.start.astimezone(cfg.tz):%a %d %b %H:%M}) "
                 f"has no prep block in the {cfg.prep_window_days} days before it")
        for d in items if d.is_deadline and not has_prep(d, items, cfg)
    ]


def find_conflicts(items: Iterable[Item], cfg: Config, travel: TravelLookup = no_travel_data) -> list[Conflict]:
    """All conflicts in `items`, in a stable order (most serious first)."""
    items = list(items)
    return (
        find_overlaps(items, cfg)
        + find_buffer_problems(items, cfg, travel)
        + find_outside_hours(items, cfg)
        + find_daily_cap(items, cfg)
        + find_missing_prep(items, cfg)
    )


def travel_pairs(items: Iterable[Item]) -> set[tuple[str, str]]:
    """Every (origin, destination) pair of consecutive items in different places.

    The agent asks the travel-time subagent about these before resolving.
    """
    timed = _timed(items)
    pairs = set()
    for a in timed:
        following = [b for b in timed if b.id != a.id and b.start >= a.end]
        if following:
            b = min(following, key=lambda x: x.start)
            o, d = a.physical_location, b.physical_location
            if o and d and o.lower() != d.lower():
                pairs.add((o, d))
    return pairs
