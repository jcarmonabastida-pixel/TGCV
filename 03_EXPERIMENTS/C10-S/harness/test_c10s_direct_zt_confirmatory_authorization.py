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
                "pins":actual,"audit_sha256":provenance["audit_sha256"],"maximum_wall_seconds":21600}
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
                                  ("GITHUB_EVENT_NAME","push"),("GITHUB_SHA","wrong")):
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

    def test_consumption_is_single_use(self):
        from c10s_direct_zt_confirmatory_authorization import consume_authorization, verify_consumption_owner, _marker
        from urllib.error import HTTPError
        with tempfile.TemporaryDirectory() as tmp:
            event=Path(tmp)/"event.json"
            event.write_text(json.dumps({"inputs":{"decision_sha256":"a"*64}}))
            env={"GITHUB_EVENT_PATH":str(event),"GITHUB_TOKEN":"fixture",
                 "GITHUB_RUN_ID":"123","GITHUB_RUN_ATTEMPT":"1"}
            commit="b"*40
            name,message=_marker(env,commit)
            tag={"sha":"c"*40,"tag":name,"message":message,"object":{"type":"commit","sha":commit}}
            ref={"ref":"refs/tags/"+name,"object":{"type":"tag","sha":tag["sha"]}}
            duplicate=HTTPError("https://api.github.com/",422,"already exists",{},None)
            with patch("c10s_direct_zt_confirmatory_authorization._api",
                       side_effect=[tag,ref,ref,tag,tag,duplicate]) as api:
                consume_authorization(env,commit)
                with self.assertRaises(HTTPError):
                    consume_authorization(env,commit)
                self.assertEqual(api.call_args_list[1].args[2],{"ref":ref["ref"],"sha":tag["sha"]})
            for changed in ({**env,"GITHUB_RUN_ID":"456"}, {**env,"GITHUB_RUN_ATTEMPT":"2"}):
                with patch("c10s_direct_zt_confirmatory_authorization._api",side_effect=[ref,tag]):
                    with self.assertRaises(PermissionError):
                        verify_consumption_owner(changed,commit)
            with patch("c10s_direct_zt_confirmatory_authorization._api",side_effect=[ref,tag]):
                verify_consumption_owner(env,commit)
