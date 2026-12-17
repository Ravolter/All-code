"""Who wins a conflict, and what the agent is allowed to move.

Priority, highest first:
    #keep  never moves (tag in title/description, or "keep" said in chat)
    #p1    top priority, above Work
    Work > Course > Personal

Chat overrides are a dict {item_id: "keep" | "p1" | "work" | "course" | "personal"}
that the agent fills when I say something like "don't move the dentist today".
They apply to this session only.
"""

from __future__ import annotations

from .models import Category, Item

KEEP_RANK = 100
P1_RANK = 10

Overrides = dict[str, str]


def rank(item: Item, overrides: Overrides | None = None) -> int:
    said = (overrides or {}).get(item.id, "").lower()
    if said == "keep" or "keep" in item.tags:
        return KEEP_RANK
    if said == "p1" or "p1" in item.tags:
        return P1_RANK
    if said in ("work", "course", "personal"):
        return int(Category.parse(said))
    return int(item.category)


def label(item: Item, overrides: Overrides | None = None) -> str:
    r = rank(item, overrides)
    if r == KEEP_RANK:
        return "#keep"
    if r == P1_RANK:
        return "#p1"
    return Category(r).name.title()


def is_pinned(item: Item, overrides: Overrides | None = None) -> bool:
    return rank(item, overrides) == KEEP_RANK


def can_auto_move(item: Item) -> bool:
    """Safety rule: only items I created that have no other attendees move without asking."""
    return item.created_by_me and item.other_attendees == 0


def choose_mover(a: Item, b: Item, overrides: Overrides | None = None) -> Item | None:
    """Pick which of two clashing items should move, or None if both are pinned.

    Lower priority moves. On a tie the new item moves (the calendar was there
    first); if both are existing, the later one moves.
    """
    ra, rb = rank(a, overrides), rank(b, overrides)
    if ra == rb == KEEP_RANK:
        return None
    if ra != rb:
        return a if ra < rb else b
    if a.is_new != b.is_new:
        return a if a.is_new else b
    return b if (b.start, b.id) >= (a.start, a.id) else a
