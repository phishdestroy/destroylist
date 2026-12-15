#!/usr/bin/env python3
"""Throttle scheduled and activity-triggered community refreshes to two hours."""
import json
from datetime import datetime, timezone
from pathlib import Path


def refresh_due(state: dict, now: datetime | None = None) -> bool:
    now = now or datetime.now(timezone.utc)
    try:
        last = datetime.fromisoformat(state["_meta"]["last_aggregation_at"].replace("Z", "+00:00"))
        age = (now - last).total_seconds()
    except (KeyError, TypeError, ValueError, AttributeError):
        return True
    return age < 0 or age >= 7200


if __name__ == "__main__":
    try:
        state = json.loads((Path(__file__).resolve().parents[1] / "community/state.json").read_text())
    except (OSError, ValueError):
        state = {}
    print("true" if refresh_due(state) else "false")
