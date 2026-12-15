import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import smart_aggregator as aggregator
from community_refresh_due import refresh_due


class RefreshTests(unittest.TestCase):
    def test_activity_trigger_only_refreshes_after_two_hours(self):
        now = datetime(2026, 12, 15, 12, tzinfo=timezone.utc)
        for seconds, expected in ((0, False), (7199, False), (7200, True), (7201, True), (-1, True)):
            state = {"_meta": {"last_aggregation_at": (now - timedelta(seconds=seconds)).isoformat()}}
            self.assertEqual(refresh_due(state, now), expected)

    def test_missing_or_corrupt_marker_cannot_freeze_refresh(self):
        for state in ({}, None, [], {"_meta": {}}, {"_meta": {"last_aggregation_at": "bad"}},
                      {"_meta": {"last_aggregation_at": "2026-12-15T00:00:00"}}):
            self.assertTrue(refresh_due(state))

    def aggregate(self, results):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        output = root / "blocklist.json"
        output.write_text(json.dumps(["old.example", "removed.example"]))
        state = root / "state.json"
        state.write_text(json.dumps({"down": {"hash": "old", "count": 5, "consecutive_failures": 1}}))
        patches = patch.multiple(aggregator, COMMUNITY_DIR=root, OUTPUT_FILE=output,
                                 STATE_FILE=state, BADGE_FILE=root / "count.json",
                                 COMMIT_MSG_FILE=root / "message.txt", LOCAL_FILES=[],
                                 SOURCES_CONFIG={name: {} for name in results})
        patches.start()
        self.addCleanup(patches.stop)
        fetch = patch.object(aggregator, "fetch_source", side_effect=lambda name, cfg: results[name])
        fetch.start()
        self.addCleanup(fetch.stop)
        exclusions = patch.object(aggregator, "load_publication_exclusions", return_value=({"removed.example"}, set()))
        exclusions.start()
        self.addCleanup(exclusions.stop)
        return root, output, state

    def test_partial_outage_keeps_history_and_applies_reviewed_removals(self):
        root, output, state = self.aggregate({
            "up": ("up", {"new.example", "removed.example"}, "new", True),
            "down": ("down", set(), None, False),
        })
        aggregator.main()
        self.assertEqual(json.loads(output.read_text()), ["new.example", "old.example"])
        result = json.loads(state.read_text())
        self.assertEqual(result["total_count"], 2)
        self.assertEqual(result["down"], {"hash": "old", "count": 5, "consecutive_failures": 2})
        self.assertEqual(result["_meta"]["failed_sources"], ["down"])
        self.assertEqual(result["_meta"]["successful_sources"], ["up"])
        self.assertFalse(refresh_due(result))
        self.assertEqual(json.loads((root / "count.json").read_text())["message"], "2")

    def test_total_outage_does_not_claim_fresh_data_or_replace_outputs(self):
        root, output, state = self.aggregate({"down": ("down", set(), None, False)})
        before = output.read_bytes(), state.read_bytes()
        with self.assertRaisesRegex(RuntimeError, "All community sources failed"):
            aggregator.main()
        self.assertEqual((output.read_bytes(), state.read_bytes()), before)
        self.assertFalse((root / "count.json").exists())


if __name__ == "__main__":
    unittest.main()
