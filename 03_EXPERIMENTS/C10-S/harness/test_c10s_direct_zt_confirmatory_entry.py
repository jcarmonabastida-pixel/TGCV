import unittest
from unittest.mock import patch
from c10s_direct_zt_confirmatory_entry import main,run_confirmatory,verify_candidate_pins
from c10s_direct_zt_confirmatory_provenance import source_closure,seed_inventory
from pathlib import Path

class EntryTests(unittest.TestCase):
    def test_worker_and_parent_blocked(self):
        with patch("c10s_direct_zt_confirmatory_entry._candidate_worker") as worker:
            with self.assertRaises(PermissionError):
                main(["--worker","primary","unused","ab"*32,"cd"*32,"{}"])
            worker.assert_not_called()
        with patch("c10s_direct_zt_confirmatory_entry._supervise_candidate") as supervisor:
            with self.assertRaises(PermissionError):
                run_confirmatory("unused",b"a"*32,b"b"*32,{},21600)
            supervisor.assert_not_called()

    def test_source_and_seed_pins(self):
        repo=Path(__file__).parent
        root=b"t"*32
        pins={**source_closure(repo),**seed_inventory(root)}
        self.assertEqual(verify_candidate_pins(repo,root,pins),pins)
        with self.assertRaises(PermissionError):
            verify_candidate_pins(repo,b"u"*32,pins)
