import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reconcile_scans import reconcile


def scans(*items):
    return {"scans": [{"id": i, "domain": d} for i, d in items]}


class ReconcileTests(unittest.TestCase):
    def run_case(self, files, listed, exact=frozenset(), patterns=frozenset(), state=(10, "2026-12-06")):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for day, payload in files.items():
                path = root / "rootlist" / day[:4] / day[5:7] / f"{day}.json"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps(payload))
            (root / "rootlist" / "2026" / "12" / "2026-12-threats.json").write_text(json.dumps(scans((99, "x.com"))))
            list_file = root / "list.json"
            list_file.write_text(json.dumps(listed))
            state_file = root / "rootlist" / "reconcile_state.json"
            state_file.write_text(json.dumps({"last_scan_id": state[0], "last_day": state[1]}))
            added = reconcile(list_file, root / "rootlist", state_file, set(exact), set(patterns))
            return added, json.loads(list_file.read_text()), json.loads(state_file.read_text())

    def test_adds_only_new_scans_and_advances_state(self):
        added, listed, state = self.run_case({
            "2026-12-05": scans((5, "old-purged.com")),
            "2026-12-06": scans((9, "seen.com"), (11, "New.Example.org")),
            "2026-12-07": scans((12, "listed.net"), (13, "fresh.top")),
        }, ["listed.net"])
        self.assertEqual(added, ["fresh.top", "new.example.org"])
        self.assertEqual(listed, ["fresh.top", "listed.net", "new.example.org"])
        self.assertEqual(state, {"last_scan_id": 13, "last_day": "2026-12-07"})

    def test_respects_exclusions_and_invalid_entries(self):
        added, _, state = self.run_case({
            "2026-12-07": scans((11, "allowed.com"), (12, "x.trusted.org"), (13, "1.2.3.4"), (14, "nodot"),
                                (15, "pages.dev"), (16, "bad.pages.dev")),
        }, [], exact={"allowed.com"}, patterns={".trusted.org"})
        self.assertEqual(added, ["bad.pages.dev"])
        self.assertEqual(state["last_scan_id"], 16)

    def test_no_changes_leaves_files(self):
        added, listed, state = self.run_case({"2026-12-06": scans((3, "a.com"))}, ["b.com"])
        self.assertEqual((added, listed, state), ([], ["b.com"], {"last_scan_id": 10, "last_day": "2026-12-06"}))


if __name__ == "__main__":
    unittest.main()
