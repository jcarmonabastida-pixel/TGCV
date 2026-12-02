import json
import tempfile
import unittest
from pathlib import Path
from c10s_direct_zt_calibration_checkpoint import ScenarioCheckpoint

class CheckpointTests(unittest.TestCase):
    def make(self, root, scenario='S1'):
        return ScenarioCheckpoint(Path(root), n=16, scenario_id=scenario, scenario_sha256='a'*64, plan_sha256='b'*64, seed_commitment='c'*64, source_closure_sha256='d'*64, audit_sha256='e'*64, replicates=3)
    def row(self, i):
        return {'assignment_replicate_id':f'CAL-000016-S1-{i:05d}', 'estimate_theta_t_qx':0.0, 'covered':True, 'ci_lower':-1.0, 'ci_upper':1.0, 'disposition':'INCONCLUSIVE'}
    def test_round_trip_resume_prefix(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d).save([self.row(0),self.row(1)], completed=False, last_block=2, elapsed_seconds=4.5)
            resumed=self.make(d); self.assertEqual(resumed.next_replicate,2); self.assertEqual(resumed.elapsed_seconds,4.5)
    def test_rejects_identity_change(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d).save([self.row(0)], completed=False, last_block=1, elapsed_seconds=1)
            with self.assertRaises(ValueError): self.make(d, 'S2')
    def test_rejects_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            c=self.make(d); c.save([self.row(0)], completed=False, last_block=1, elapsed_seconds=1)
            p=json.loads(c.path.read_text()); p['rows'][0]['covered']=False; c.path.write_text(json.dumps(p))
            with self.assertRaises(ValueError): self.make(d)
    def test_rejects_noncontiguous_ids(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d).save([self.row(0),self.row(2)], completed=False, last_block=1, elapsed_seconds=1)
            with self.assertRaises(ValueError): self.make(d)

if __name__ == '__main__': unittest.main()
