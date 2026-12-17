"""Live test of the travel-time subagent on a real route.

Skipped by default because it calls Claude and the web (about $0.06).
Run it with:  RUN_LIVE=1 .venv/bin/python -m pytest tests/test_travel_live.py -s
"""

import asyncio
import os

import pytest

from calendar_agent.__main__ import travel

pytestmark = pytest.mark.skipif(not os.getenv("RUN_LIVE"), reason="set RUN_LIVE=1 to call the real agent")


def test_real_route_returns_minutes_and_a_source_link():
    answer = asyncio.run(travel("Amsterdam Centraal", "Utrecht Science Park", "2027-01-11 09:30"))
    assert answer["status"] == "found"
    assert 30 <= answer["minutes"] <= 90           # train + tram is roughly 45-55 min
    assert answer["source"].startswith("https://")
