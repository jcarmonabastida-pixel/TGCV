import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from c10s_direct_zt_confirmatory_inventory import world_inventory, validate_inventory, derive_seed
from c10s_direct_zt_confirmatory_aggregation import ObservedRecord
from c10s_direct_zt_confirmatory_phase import _run_candidate_phases
from c10s_direct_zt_confirmatory_persistence import verify_exact_replay
import c10s_direct_zt_confirmatory_world_adapter

class PhaseTests(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(validate_inventory()["assignments"],1800)
        self.assertEqual(len(world_inventory()),180)
        root=b"x"*32
        self.assertEqual(len({derive_seed(root,p,"fixture") for p in ("WORLD","R_ASSIGN","S3")}),3)

    def test_clean_replay(self):
        def rows(w):
            for a,i in enumerate(w.assignment_ids):
                yield ObservedRecord(w.cell_id,w.world,a,0.1,True,True,0.3983233384),{"assignment_id":i}
        provenance={k:"a"*64 for k in ("source_closure_sha256","audit_sha256","root_seed_commitment_sha256")}
        with tempfile.TemporaryDirectory() as d:
            output=Path(d)/"run"
            with patch("builtins.print"):
                result=_run_candidate_phases(output=output,provenance=provenance,
                    maximum_wall_seconds=120,world_rows=rows)
            self.assertEqual(result,verify_exact_replay(output/"primary",output/"replay"))
            with self.assertRaises(FileExistsError):
                _run_candidate_phases(output=output,provenance=provenance,
                    maximum_wall_seconds=120,world_rows=rows)
            record=output/"primary"/"000000.json"
            original=record.read_bytes()
            record.write_text("{}")
            with self.assertRaises(ValueError):
                verify_exact_replay(output/"primary",output/"replay")
            record.write_bytes(original)
            (output/"replay"/"complete.json").write_text("{}")
            with self.assertRaises(ValueError):
                verify_exact_replay(output/"primary",output/"replay")
