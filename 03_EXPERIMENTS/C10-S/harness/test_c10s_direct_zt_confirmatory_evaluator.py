import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from c10s_direct_zt_confirmatory_inventory import WorldIdentity
from c10s_direct_zt_confirmatory_evaluator import seal_evaluator, verify_evaluator_replay

class EvaluatorTests(unittest.TestCase):
    def test_seal_and_replay(self):
        w=WorldIdentity("P1-F",0,"TECH-W",("TECH-A",))
        truth=[{"dgp_id":"TECH-W","cell_id":"P1-F","theta_truth":0.125,
            "attribution":"IDENTIFIED","parameterization_sha256":"a"*64}]
        package={"rows":[{"evidence":{"assignment_id":"TECH-A",
            "parameterization_sha256":"a"*64},"observed":{"estimate":0.25}}]}
        with TemporaryDirectory() as d:
            p,r=Path(d)/"primary.json",Path(d)/"replay.json"
            seal_evaluator(p,[w],truth,package)
            seal_evaluator(r,[w],truth,package)
            verify_evaluator_replay(p,r)
            r.write_bytes(b"{}")
            with self.assertRaises(ValueError):
                verify_evaluator_replay(p,r)
            with self.assertRaises(ValueError):
                seal_evaluator(r,[w],[],package)
            package["rows"][0]["evidence"]["parameterization_sha256"]="b"*64
            with self.assertRaises(ValueError):
                seal_evaluator(r,[w],truth,package)
