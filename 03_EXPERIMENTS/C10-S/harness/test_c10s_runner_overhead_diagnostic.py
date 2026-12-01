from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from c10s_runner_overhead_diagnostic import profile_storage


class RunnerOverheadDiagnosticTests(unittest.TestCase):
    def test_checkpoint_cadence_sync_preserves_exact_record_and_checkpoint_hashes(self):
        record = {
            "scenario_id": "NONCONFIRMATORY_FIXTURE",
            "scenario_version": "1",
            "n_units": 738,
            "outer_world_id": "outer-diagnostic",
            "assignment_replicate": 0,
            "world_id": "synthetic-world",
            "run_id": "synthetic-run",
            "evidence_sha256": "a" * 64,
        }
        current = profile_storage(record, 51, sync_every_record=True)
        batched = profile_storage(record, 51, sync_every_record=False)
        self.assertEqual(current["record_file_sha256"], batched["record_file_sha256"])
        self.assertEqual(current["final_checkpoint_sha256"], batched["final_checkpoint_sha256"])
        self.assertEqual(current["record_file_bytes"], batched["record_file_bytes"])
        self.assertEqual(current["checkpoint_calls"], 3)
        self.assertEqual(batched["checkpoint_calls"], 3)
        self.assertEqual(current["flush_fsync_calls"], 51)
        self.assertEqual(batched["flush_fsync_calls"], 4)
        self.assertEqual(batched["final_checkpoint_count"], 50)

    def test_checkpoint_hash_is_sha256_of_exact_committed_prefix(self):
        record = {"value": "synthetic-only"}
        result = profile_storage(record, 25, sync_every_record=False)
        self.assertEqual(result["final_checkpoint_count"], 25)
        self.assertEqual(result["record_file_sha256"], result["final_checkpoint_sha256"])
        self.assertEqual(len(result["record_file_sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
