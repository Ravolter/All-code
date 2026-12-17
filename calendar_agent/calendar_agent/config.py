"""Personal settings, stored in config.json (git-ignored).

On the first run `setup_interactively()` asks for each value in the terminal
and writes the file. After that the agent just loads it.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import time
from pathlib import Path
from zoneinfo import ZoneInfo

PROJECT_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_DIR / "config.json"


@dataclass
class Config:
    day_start: str = "08:00"          # earliest time an item may start ("set hours")
    day_end: str = "21:00"            # latest time an item may end
    daily_cap_hours: float = 9.0      # max scheduled hours per day
    min_break_minutes: int = 10       # gap between any two items
    default_travel_minutes: int = 30  # used when no journey time can be found
    travel_margin_minutes: int = 10   # added on top of every looked-up journey
    prep_minutes: int = 60            # prep block to add before a deadline
    prep_window_days: int = 3         # prep must happen within this many days before it
    search_days: int = 7              # how far ahead the resolver looks for a free slot
    timezone: str = "Europe/Amsterdam"
    calendar_id: str = "primary"

    # ----- typed accessors ----------------------------------------------------

    @property
    def tz(self) -> ZoneInfo:
        return ZoneInfo(self.timezone)

    @property
    def start_time(self) -> time:
        return time.fromisoformat(self.day_start)

    @property
    def end_time(self) -> time:
        return time.fromisoformat(self.day_end)

    def validate(self) -> None:
        """Raise ValueError if the settings can't work together."""
        if self.start_time >= self.end_time:
            raise ValueError("day_start must be before day_end")
        if not 0 < self.daily_cap_hours <= 24:
            raise ValueError("daily_cap_hours must be between 0 and 24")
        for name in ("min_break_minutes", "default_travel_minutes", "travel_margin_minutes"):
            if getattr(self, name) < 0:
                raise ValueError(f"{name} can't be negative")
        ZoneInfo(self.timezone)  # raises if the zone name is unknown


def load(path: Path = CONFIG_PATH) -> Config | None:
    """Return the saved Config, or None if there is no config file yet."""
    if not path.exists():
        return None
    cfg = Config(**json.loads(path.read_text()))
    cfg.validate()
    return cfg


def save(cfg: Config, path: Path = CONFIG_PATH) -> None:
    cfg.validate()
    path.write_text(json.dumps(asdict(cfg), indent=2) + "\n")


QUESTIONS = [
    ("day_start", "Earliest time anything may start (HH:MM)"),
    ("day_end", "Latest time anything may end (HH:MM)"),
    ("daily_cap_hours", "Maximum scheduled hours per day"),
    ("min_break_minutes", "Minimum break between items, in minutes"),
    ("default_travel_minutes", "Default public-transport travel time when none can be found, in minutes"),
    ("timezone", "Your time zone (IANA name)"),
]


def setup_interactively(path: Path = CONFIG_PATH, ask=input) -> Config:
    """Ask for each setting (Enter keeps the default) and save config.json."""
    print("First run: let's set up your calendar rules. Press Enter to keep the default.\n")
    cfg = Config()
    for key, question in QUESTIONS:
        default = getattr(cfg, key)
        while True:
            answer = ask(f"{question} [{default}]: ").strip()
            if not answer:
                break
            try:
                setattr(cfg, key, type(default)(answer))
                cfg.validate()
                break
            except ValueError as err:
                setattr(cfg, key, default)
                print(f"  That doesn't work ({err}). Try again.")
    save(cfg, path)
    print(f"\nSaved to {path.name}. Edit it any time.\n")
    return cfg
