import unittest
from c10s_direct_zt_confirmatory_design import CELLS
from c10s_direct_zt_confirmatory_inventory import WorldIdentity
from c10s_direct_zt_confirmatory_world_adapter import _world_rows

class AdapterTests(unittest.TestCase):
    def test_all_profiles(self):
        for cell in CELLS:
            with self.subTest(cell=cell.cell_id):
                ident="TECHNICAL-FIXTURE-"+cell.cell_id
                world=WorldIdentity(cell.cell_id,0,ident,(ident+"-A0",))
                truth=[]
                rows=list(_world_rows(world,b"t"*32,b"i"*32,16,truth.append))
                self.assertEqual(len(rows),1)
                self.assertEqual(len(truth),1)
                row,evidence=rows[0]
                self.assertTrue(row.identified)
                self.assertTrue(row.measurement_complete)
                self.assertIsNotNone(row.estimate)
                self.assertEqual(evidence["assignment_id"],ident+"-A0")
                self.assertNotIn("theta_truth",evidence)
                self.assertEqual(truth[0]["dgp_id"],ident)
                self.assertEqual(truth[0]["parameterization_sha256"],evidence["parameterization_sha256"])
