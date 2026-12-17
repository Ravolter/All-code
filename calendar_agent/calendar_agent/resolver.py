"""Turn conflicts into a plan of changes.

The loop: find conflicts -> take the first one -> decide what moves (priority
rules) -> search outward from its current time for the nearest slot that
creates no new conflict -> apply it to a working copy -> repeat.

Nothing here touches Google Calendar. The result is a `Plan`; the agent
applies its auto changes, and asks me about the rest.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta

from .config import Config
from .conflicts import TravelLookup, find_conflicts, no_travel_data
from .models import Change, Conflict, Item
from .priority import Overrides, can_auto_move, choose_mover, is_pinned, label, rank

STEP = timedelta(minutes=15)
MAX_ROUNDS = 50


@dataclass
class Plan:
    conflicts: list[Conflict]                                   # what was wrong at the start
    changes: list[Change] = field(default_factory=list)         # fixes, auto or proposed
    unresolved: list[Conflict] = field(default_factory=list)    # no safe fix found
    final: dict[str, Item] = field(default_factory=dict)        # every item where the plan puts it

    def report(self) -> str:
        lines = [f"Conflicts found: {len(self.conflicts)}"]
        lines += [f"  - {c.kind}: {c.detail}" for c in self.conflicts]
        if self.changes:
            lines.append("Planned changes:")
            lines += [f"  {ch.describe()}" for ch in self.changes]
        if self.unresolved:
            lines.append("Could not resolve:")
            lines += [f"  - {c.kind}: {c.detail}" for c in self.unresolved]
        return "\n".join(lines)


def _involving(item_id: str, items: list[Item], cfg: Config, travel: TravelLookup) -> list[Conflict]:
    return [c for c in find_conflicts(items, cfg, travel) if item_id in c.items]


def find_free_slot(
    item: Item, others: list[Item], cfg: Config, travel: TravelLookup,
    not_before: datetime, latest_end: datetime | None = None, backward_only: bool = False,
) -> datetime | None:
    """Nearest start time (searching later and earlier in 15-min steps) where
    `item` creates no conflict with `others`. None if nothing fits within
    `cfg.search_days`."""
    max_steps = int(timedelta(days=cfg.search_days) / STEP)
    for k in range(1, max_steps + 1):
        offsets = [-k] if backward_only else [k, -k]
        for sign in offsets:
            start = item.start + sign * STEP
            if start < not_before:
                continue
            candidate = item.moved(start)
            if latest_end and candidate.end > latest_end:
                continue
            if not _involving(item.id, others + [candidate], cfg, travel):
                return start
    return None


def _mover_for(conflict: Conflict, work: dict[str, Item], overrides: Overrides) -> Item | None:
    """Which item should move to fix `conflict` (None = nothing may move)."""
    involved = [work[i] for i in conflict.items]
    if conflict.kind in ("overlap", "buffer"):
        return choose_mover(involved[0], involved[1], overrides)
    if conflict.kind == "outside_hours":
        return None if is_pinned(involved[0], overrides) else involved[0]
    if conflict.kind == "daily_cap":
        candidates = [i for i in involved if not is_pinned(i, overrides)]
        if not candidates:
            return None
        # lowest priority first; prefer items I may move myself, then new items, then later ones
        return min(candidates, key=lambda i: (rank(i, overrides), not can_auto_move(i), not i.is_new, -i.start.timestamp()))
    return None


def _reason(conflict: Conflict, mover: Item, work: dict[str, Item], overrides: Overrides) -> str:
    others = [work[i] for i in conflict.items if i != mover.id]
    if conflict.kind in ("overlap", "buffer") and others:
        o = others[0]
        return (f"{conflict.detail}; '{mover.title}' ({label(mover, overrides)}) gives way to "
                f"'{o.title}' ({label(o, overrides)})")
    return conflict.detail


def resolve(
    items: list[Item], cfg: Config, travel: TravelLookup = no_travel_data,
    overrides: Overrides | None = None, now: datetime | None = None,
) -> Plan:
    overrides = overrides or {}
    now = now or datetime.now(cfg.tz)
    work = {i.id: i for i in items}
    plan = Plan(conflicts=find_conflicts(items, cfg, travel))
    skipped: set[tuple[str, tuple[str, ...]]] = set()
    by_item: dict[str, Change] = {}

    for _ in range(MAX_ROUNDS):
        open_conflicts = [c for c in find_conflicts(work.values(), cfg, travel)
                          if (c.kind, c.items) not in skipped]
        if not open_conflicts:
            break
        conflict = open_conflicts[0]

        if conflict.kind == "no_prep":
            change = _plan_prep(work[conflict.items[0]], work, cfg, travel, now)
            if change is None:
                skipped.add((conflict.kind, conflict.items))
                plan.unresolved.append(conflict)
            else:
                plan.changes.append(change)
            continue

        mover = _mover_for(conflict, work, overrides)
        slot = None
        if mover is not None:
            others = [i for i in work.values() if i.id != mover.id]
            slot = find_free_slot(mover, others, cfg, travel, not_before=now)
        if slot is None:
            skipped.add((conflict.kind, conflict.items))
            plan.unresolved.append(conflict)
            continue

        moved = mover.moved(slot)
        first = by_item.get(mover.id)  # moved before? keep the original "from" time
        change = Change(
            id=f"c{len(plan.changes) + 1}" if first is None else first.id,
            action="move", item_id=mover.id, title=mover.title,
            old_start=first.old_start if first else mover.start,
            old_end=first.old_end if first else mover.end,
            new_start=moved.start, new_end=moved.end,
            reason=_reason(conflict, mover, work, overrides),
            auto=can_auto_move(mover),
        )
        if first is None:
            plan.changes.append(change)
        else:
            plan.changes[plan.changes.index(first)] = change
        by_item[mover.id] = change
        work[mover.id] = moved
    plan.final = work
    return plan


def _strip_deadline_prefix(title: str) -> str:
    for prefix in ("deadline:", "due:"):
        if title.lower().startswith(prefix):
            return title[len(prefix):].strip()
    return title


def _plan_prep(deadline: Item, work: dict[str, Item], cfg: Config,
               travel: TravelLookup, now: datetime) -> Change | None:
    """Find a slot for a prep block before `deadline`, inside the prep window.

    Creating an event is not a move, so this is always a proposal (auto=False).
    """
    length = timedelta(minutes=cfg.prep_minutes)
    prep = Item(
        id=f"prep-{deadline.id}", title=f"Prep: {_strip_deadline_prefix(deadline.title)}",
        start=deadline.start - length, end=deadline.start, category=deadline.category,
        is_new=True, tags=frozenset({"prep"}),
    )
    window_start = max(now, deadline.start - timedelta(days=cfg.prep_window_days))
    others = list(work.values())
    # the slot right before the deadline may already be fine
    if prep.start >= window_start and not _involving(prep.id, others + [prep], cfg, travel):
        slot = prep.start
    else:
        slot = find_free_slot(prep, others, cfg, travel, not_before=window_start,
                              latest_end=deadline.start, backward_only=True)
    if slot is None:
        return None
    placed = prep.moved(slot)
    work[placed.id] = placed
    return Change(
        id=f"p-{deadline.id}"[:40], action="create_prep", item_id=placed.id, title=placed.title,
        old_start=None, old_end=None, new_start=placed.start, new_end=placed.end,
        reason=f"deadline '{deadline.title}' has no prep time", auto=False,
    )

