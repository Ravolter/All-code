"""Append-only log of every change the agent makes, so each one can be undone.

One JSON object per line in data/changes.jsonl (git-ignored: it holds
calendar content). `python -m calendar_agent undo` reads it back.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from .config import PROJECT_DIR

LOG_PATH = PROJECT_DIR / "data" / "changes.jsonl"


def record(action: str, event_id: str, title: str, old_start: datetime | None, old_end: datetime | None,
           new_start: datetime, new_end: datetime, reason: str, path: Path | None = None) -> dict:
    entry = {
        "at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "action": action, "event_id": event_id, "title": title,
        "old_start": old_start.isoformat() if old_start else None,
        "old_end": old_end.isoformat() if old_end else None,
        "new_start": new_start.isoformat(), "new_end": new_end.isoformat(),
        "reason": reason,
    }
    path = path or LOG_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def read(path: Path | None = None) -> list[dict]:
    path = path or LOG_PATH
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
