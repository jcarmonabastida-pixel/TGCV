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

    def test_authorized_fixture_primary_replay(self):
        import tempfile
        from hashlib import sha256
        from c10s_direct_zt_confirmatory_entry import _candidate_worker
        from c10s_direct_zt_confirmatory_inventory import derive_seed
        from c10s_direct_zt_confirmatory_aggregation import ObservedRecord
        from c10s_direct_zt_confirmatory_persistence import verify_exact_replay
        from c10s_direct_zt_confirmatory_evaluator import verify_evaluator_replay
        root=b"t"*32
        issuer=b"i"*32
        provenance={"scope":"TECHNICAL_FIXTURE_ONLY"}
        def rows(w,r,k,n,sink):
            sink({"dgp_id":w.dgp_id,"cell_id":w.cell_id,"theta_truth":0.1,
                  "attribution":"FIXTURE","parameterization_sha256":"a"*64})
            for i,a in enumerate(w.assignment_ids):
                yield ObservedRecord(w.cell_id,w.world,i,0.1,True,True,0.3983233384), {
                    "assignment_id":a,"seed_commitment":sha256(bytes.fromhex(
                        derive_seed(r,"R_ASSIGN",a))).hexdigest(),
                    "parameterization_sha256":"a"*64,"roster_sha256":"b"*64}
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/"fixture"
            def supervisor(out,r,k,p,budget):
                out.mkdir()
                _candidate_worker(out,"primary",p,r,k)
                _candidate_worker(out,"replay",p,r,k)
                verify_evaluator_replay(out/"primary-evaluator.json",out/"replay-evaluator.json")
                return verify_exact_replay(out/"primary",out/"replay")
            with patch("c10s_direct_zt_confirmatory_entry.require_authorization"), patch(
                "c10s_direct_zt_confirmatory_authorization.consume_authorization") as consume, patch(
                "c10s_direct_zt_confirmatory_entry._world_rows",side_effect=rows), patch(
                "c10s_direct_zt_confirmatory_entry._supervise_candidate",side_effect=supervisor):
                pins={**provenance,"commit":"a"*40}
                digest=run_confirmatory(output,root,issuer,pins,21600)
                self.assertEqual(len(digest),64)
                consume.assert_called_once()
                consume.side_effect=PermissionError("consumed")
                with self.assertRaises(PermissionError):
                    run_confirmatory(Path(tmp)/"duplicate",root,issuer,pins,21600)
                self.assertFalse((Path(tmp)/"duplicate").exists())

    def test_full_inventory_isolated_supervisor(self):
        import os, sys, tempfile, json
        from c10s_direct_zt_confirmatory_supervisor import _supervise
        from c10s_direct_zt_confirmatory_entry import audit_candidate_phase
        root=b"t"*32
        provenance={"scope":"TECHNICAL_FIXTURE_ONLY"}
        worker = r"""
import os,sys,resource,json
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
from c10s_direct_zt_confirmatory_entry import _candidate_worker
from c10s_direct_zt_confirmatory_inventory import derive_seed
from c10s_direct_zt_confirmatory_aggregation import ObservedRecord
out,name,mode=sys.argv[1:]
assert resource.getrlimit(resource.RLIMIT_AS)[0] <= 7*1024**3
def rows(w,r,k,n,sink):
    sink({"dgp_id":w.dgp_id,"cell_id":w.cell_id,"theta_truth":0.1,
          "attribution":"FIXTURE","parameterization_sha256":"a"*64})
    for i,a in enumerate(w.assignment_ids):
        yield ObservedRecord(w.cell_id,w.world,i,0.1,True,True,0.3983233384), {
            "assignment_id":a,"seed_commitment":sha256(bytes.fromhex(
                derive_seed(r,"R_ASSIGN",a))).hexdigest(),
            "parameterization_sha256":"a"*64,"roster_sha256":"b"*64}
with patch("c10s_direct_zt_confirmatory_entry._world_rows",side_effect=rows):
    _candidate_worker(Path(out),name,{"scope":"TECHNICAL_FIXTURE_ONLY"},b"t"*32,b"i"*32)
Path(out,name+"-pid").write_text(str(os.getpid()))
if mode=="corrupt" and name=="primary":
    Path(out,"primary-evaluator.json").unlink()
"""
        with tempfile.TemporaryDirectory() as tmp:
            for mode in ("valid","corrupt"):
                out=Path(tmp)/mode
                def command(name,output):
                    return [sys.executable,"-B","-c",worker,str(output),name,mode]
                kwargs=dict(output=out,phase_command=command,cwd=Path(__file__).parent,
                    env={k:v for k,v in os.environ.items() if k not in ("GITHUB_TOKEN","GH_TOKEN")},
                    maximum_wall_seconds=60,
                    phase_audit=lambda path,name:audit_candidate_phase(path,name,provenance,root))
                if mode=="valid":
                    digest=_supervise(**kwargs)
                    self.assertEqual(len(digest),64)
                    pids=[int((out/(name+"-pid")).read_text()) for name in ("primary","replay")]
                    self.assertEqual(len(set(pids+[os.getpid()])),3)
                    for name in ("primary","replay"):
                        self.assertEqual(len(json.loads((out/name/"complete.json").read_text())["rows"]),1800)
                    print("ISOLATED FULL INVENTORY PASS",digest,flush=True)
                else:
                    with self.assertRaises(ValueError):
                        _supervise(**kwargs)
                    self.assertFalse((out/"replay").exists())
                    print("CORRUPTED PRIMARY STOPS REPLAY PASS",flush=True)
