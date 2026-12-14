#!/usr/bin/env python3
"""Add newly scanned domains from rootlist/YYYY/MM/YYYY-MM-DD.json to list.json.

Only scans with an id above rootlist/reconcile_state.json are considered, so
older decisions (purges, appeals, cleaned campaigns) are never re-added.
Entries pass the same validity, allowlist and removal checks as the feeds.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

from utils import (
    PROJECT_ROOT, extract_domain, is_allowed, is_ip, is_valid_entry,
    load_json_list, load_publication_exclusions, log, normalize_entry,
)

LIST_FILE = PROJECT_ROOT / "list.json"
SCANS_DIR = PROJECT_ROOT / "rootlist"
STATE_FILE = PROJECT_ROOT / "rootlist" / "reconcile_state.json"
DAY_FILE = re.compile(r"^\d{4}-\d{2}-\d{2}\.json$")
MAX_ADD = 5000


def scan_files(root: Path, since_day: str):
    for path in sorted(root.glob("[0-9][0-9][0-9][0-9]/[0-9][0-9]/*.json")):
        if DAY_FILE.match(path.name) and path.stem >= since_day:
            yield path


def publishable(entry: str, exact, patterns) -> bool:
    if not entry or is_ip(entry) or not is_valid_entry(entry):
        return False
    if is_allowed(entry, exact, patterns):
        return False
    host = extract_domain(entry)
    return not (host != entry and is_allowed(host, set(), patterns))


def reconcile(list_file: Path, scans_dir: Path, state_file: Path, exact, patterns, max_add: int = MAX_ADD):
    state = json.loads(state_file.read_text(encoding="utf-8"))
    last_id, last_day = int(state["last_scan_id"]), state["last_day"]
    current = load_json_list(list_file)
    present = set(current)
    added, seen_id, seen_day = set(), last_id, last_day
    for path in scan_files(scans_dir, last_day):
        data = json.loads(path.read_text(encoding="utf-8"))
        for scan in data.get("scans", []):
            scan_id = int(scan.get("id") or 0)
            if scan_id <= last_id:
                continue
            seen_id, seen_day = max(seen_id, scan_id), max(seen_day, path.stem)
            entry = normalize_entry(scan.get("domain") or "")
            if entry not in present and publishable(entry, exact, patterns):
                added.add(entry)
    if len(added) > max_add:
        raise RuntimeError(f"refusing to add {len(added):,} entries in one run (limit {max_add:,})")
    if added:
        merged = sorted(present | added)
        list_file.write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")
    if (seen_id, seen_day) != (last_id, last_day):
        state_file.write_text(json.dumps({"last_scan_id": seen_id, "last_day": seen_day}, indent=2) + "\n",
                              encoding="utf-8")
    return sorted(added)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--max-add", type=int, default=MAX_ADD)
    args = parser.parse_args()
    exact, patterns = load_publication_exclusions()
    added = reconcile(LIST_FILE, SCANS_DIR, STATE_FILE, exact, patterns, args.max_add)
    log(f"Reconcile primary: +{len(added)}", "ok")
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as f:
            f.write(f"added={len(added)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
