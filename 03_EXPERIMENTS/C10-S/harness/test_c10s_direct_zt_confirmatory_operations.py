import unittest
import sys
import os
from time import monotonic
from pathlib import Path
from tempfile import TemporaryDirectory
from c10s_direct_zt_confirmatory_provenance import seed_inventory
from c10s_direct_zt_confirmatory_resources import run_isolated_phase

class OperationsTests(unittest.TestCase):
    def test_seed_inventory(self):
        a=seed_inventory(b"t"*32)
        self.assertEqual(a["seed_count"],3780)
        self.assertEqual(a,seed_inventory(b"t"*32))
        self.assertNotEqual(a,seed_inventory(b"u"*32))
        with self.assertRaises(ValueError):
            seed_inventory(b"short")

    def test_isolated_resource_guard(self):
        with TemporaryDirectory() as d:
            p=Path(d)/"pid"
            run_isolated_phase([sys.executable,"-c",
                "import os,resource,pathlib; assert resource.getrlimit(resource.RLIMIT_AS)[0]<=7*1024**3; pathlib.Path('pid').write_text(str(os.getpid()))"],
                started=monotonic(),maximum_wall_seconds=10,cwd=d,env=os.environ.copy())
            self.assertNotEqual(int(p.read_text()),os.getpid())
            with self.assertRaises(TimeoutError):
                run_isolated_phase([sys.executable,"-c","raise AssertionError"],
                    started=monotonic()-20,maximum_wall_seconds=10,cwd=d,env=os.environ.copy())
            with self.assertRaises(ValueError):
                run_isolated_phase([sys.executable,"-c","raise AssertionError"],
                    started=monotonic(),maximum_wall_seconds=21601,cwd=d,env=os.environ.copy())
