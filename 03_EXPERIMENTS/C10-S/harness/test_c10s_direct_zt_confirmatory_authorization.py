import json
import tempfile
import unittest
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
from c10s_direct_zt_confirmatory_authorization import verify_authorization, BRANCH

class AuthorizationTests(unittest.TestCase):
    def test_exact_decision_and_rejections(self):
        with tempfile.TemporaryDirectory() as tmp:
            event=Path(tmp)/"event.json"
            actual={"commit":"a"*40,"tree":"b"*40,"seed_count":3780}
            provenance={"audit_sha256":"c"*64}
            decision={"status":"ACCEPTED","scope":"C10-S-DIRECT-ZT-CONFIRMATORY",
                "authorized_run_id":"12345","pins":actual,"audit_sha256":provenance["audit_sha256"],"maximum_wall_seconds":21600}
            raw=json.dumps(decision).encode()
            inputs={"confirm_confirmatory":"true","expected_source_commit":actual["commit"],
                "decision_sha256":sha256(raw).hexdigest()}
            event.write_text(json.dumps({"inputs":inputs}))
            env={"GITHUB_ACTIONS":"true","GITHUB_EVENT_NAME":"workflow_dispatch",
                "GITHUB_REF":BRANCH,"GITHUB_RUN_ATTEMPT":"1",
                "GITHUB_REPOSITORY":"jcarmonabastida-pixel/TGCV",
                "GITHUB_RUN_ID":"12345","GITHUB_SHA":actual["commit"],"GITHUB_EVENT_PATH":str(event)}
            with patch("c10s_direct_zt_confirmatory_authorization.subprocess.run"), patch(
                "c10s_direct_zt_confirmatory_authorization.subprocess.check_output",return_value=raw):
                self.assertEqual(verify_authorization(env,actual,provenance,21600),decision)
                for key,value in (("GITHUB_REF","refs/heads/main"),("GITHUB_RUN_ATTEMPT","2"),
                                  ("GITHUB_RUN_ID","12346"),("GITHUB_EVENT_NAME","push"),("GITHUB_SHA","wrong")):
                    with self.subTest(key=key),self.assertRaises(PermissionError):
                        verify_authorization({**env,key:value},actual,provenance,21600)
                for key,value in (("confirm_confirmatory","false"),("expected_source_commit","wrong"),
                                  ("decision_sha256","wrong")):
                    event.write_text(json.dumps({"inputs":{**inputs,key:value}}))
                    with self.subTest(key=key),self.assertRaises(PermissionError):
                        verify_authorization(env,actual,provenance,21600)
                event.write_text(json.dumps({"inputs":inputs}))
                with self.assertRaises(PermissionError):
                    verify_authorization(env,actual,provenance,21599)
                with self.assertRaises(PermissionError):
                    verify_authorization(env,{**actual,"seed_count":1},provenance,21600)
                with self.assertRaises(PermissionError):
                    verify_authorization(env,actual,{"audit_sha256":"wrong"},21600)
