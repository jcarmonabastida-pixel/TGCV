import json
import tempfile
import unittest
from pathlib import Path
from c10s_direct_zt_calibration_checkpoint import ScenarioCheckpoint, RunBudgetLedger
from run_c10s_direct_zt_calibration import project_runtime_budget

class CheckpointTests(unittest.TestCase):
    def make(self, root, scenario='S1', scenario_sha='a'*64):
        return ScenarioCheckpoint(Path(root), n=16, scenario_id=scenario, scenario_sha256=scenario_sha, plan_sha256='b'*64, seed_commitment='c'*64, source_closure_sha256='d'*64, audit_sha256='e'*64, replicates=3)
    def row(self, i):
        return {'assignment_replicate_id':f'CAL-000016-S1-{i:05d}', 'estimate_theta_t_qx':0.0, 'covered':True, 'ci_lower':-1.0, 'ci_upper':1.0, 'disposition':'INCONCLUSIVE'}
    def test_round_trip_resume_prefix(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d).save([self.row(0),self.row(1)], completed=False, last_block=2, elapsed_seconds=4.5)
            resumed=self.make(d); self.assertEqual(resumed.next_replicate,2); self.assertEqual(resumed.elapsed_seconds,4.5)
    def test_rejects_identity_change(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d).save([self.row(0)], completed=False, last_block=1, elapsed_seconds=1)
            with self.assertRaises(ValueError): self.make(d, 'S1', 'f'*64)
    def test_rejects_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            c=self.make(d); c.save([self.row(0)], completed=False, last_block=1, elapsed_seconds=1)
            p=json.loads(c.path.read_text()); p['rows'][0]['covered']=False; c.path.write_text(json.dumps(p))
            with self.assertRaises(ValueError): self.make(d)
    def test_rejects_noncontiguous_ids(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d).save([self.row(0),self.row(2)], completed=False, last_block=1, elapsed_seconds=1)
            with self.assertRaises(ValueError): self.make(d)

    def test_budget_ledger_round_trip_and_identity(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'budget.json'
            ledger=RunBudgetLedger(path, source_closure_sha256='a'*64,
                audit_sha256='b'*64, seed_commitment='c'*64, maximum_wall_seconds=21600)
            ledger.save(125.5)
            resumed=RunBudgetLedger(path, source_closure_sha256='a'*64,
                audit_sha256='b'*64, seed_commitment='c'*64, maximum_wall_seconds=21600)
            self.assertEqual(resumed.elapsed_seconds,125.5)
            with self.assertRaises(ValueError):
                RunBudgetLedger(path, source_closure_sha256='f'*64,
                    audit_sha256='b'*64, seed_commitment='c'*64, maximum_wall_seconds=21600)

    def test_budget_ledger_rejects_tampering_and_overrun(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'budget.json'
            ledger=RunBudgetLedger(path, source_closure_sha256='a'*64,
                audit_sha256='b'*64, seed_commitment='c'*64, maximum_wall_seconds=100)
            with self.assertRaises(ValueError): ledger.save(101)
            ledger.save(50)
            payload=json.loads(path.read_text()); payload['elapsed_seconds']=60
            path.write_text(json.dumps(payload))
            with self.assertRaises(ValueError):
                RunBudgetLedger(path, source_closure_sha256='a'*64,
                    audit_sha256='b'*64, seed_commitment='c'*64, maximum_wall_seconds=100)

    def test_runtime_projection_includes_primary_replay_and_budget_margin(self):
        rows=[]
        for n in (16,64,256,744,11808):
            for scenario in ("DIRECT-ZT-CENTRAL-REFERENCE","DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER"):
                rows.append({"n_units":n,"scenario_id":scenario,"replicate_count":1,
                    "builder_seconds":2.0,"scenario_catalog_seconds":3.0,
                    "scenario_setup_seconds":4.0,"replicate_seconds":0.01})
        report=project_runtime_budget(rows,{16:34,64:10,256:10,744:10,11808:10},
            assignment_replicates=100,safety_factor=1.5,overhead_seconds=600,
            execution_budget_seconds=9900)
        self.assertEqual(report["disposition"],"PASS")
        self.assertTrue(report["primary_and_clean_replay_included"])
        self.assertEqual(report["pilot_records_included_in_authorized_total"],True)
        self.assertEqual(report["remaining_after_pilot"],7381)
        blocked=project_runtime_budget(rows,{16:34,64:10,256:10,744:10,11808:10},
            assignment_replicates=100,safety_factor=1.5,overhead_seconds=600,
            execution_budget_seconds=1)
        self.assertEqual(blocked["disposition"],"BLOCKED_OVER_BUDGET")

if __name__ == '__main__': unittest.main()
