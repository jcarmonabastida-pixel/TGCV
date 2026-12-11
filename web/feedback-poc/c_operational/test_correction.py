"""Focused R01/R02/R03 regressions. Temporary signing keys are test-only."""
import base64
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from j04_diagnostics import Failure
from unittest.mock import patch

import economic_receipt
import j04_entry
import launch_j04
from test_operational import FakeGitHub, gate, NONCE, WORKFLOW

HEAD = "1" * 40


class CorrectionTests(unittest.TestCase):
    def sign(self, path, key, payload):
        data = path/"payload"
        signature = path/"signature"
        data.write_bytes(payload)
        subprocess.run(["openssl", "pkeyutl", "-sign", "-rawin", "-inkey", str(key),
                        "-in", str(data), "-out", str(signature)], check=True, capture_output=True)
        return json.dumps({"payload": base64.b64encode(payload).decode(),
                           "signature": base64.b64encode(signature.read_bytes()).decode()})

    def test_signed_receipt_and_tampered_financial_fields(self):
        record = {"issuer":"TGCV-Direction","project":"TGCV-Web","model":"gpt-5.5","workflow":446927310,
                  "case":"C01","head_sha":HEAD,"dispatch_nonce":NONCE,"issued_at":100,"expires_at":300,
                  "source_sha256":"a"*64,"input_rate":3_000_000,"output_rate":12_000_000,
                  "spent":500_000,"cap":1_000_000}
        canonical = lambda obj: json.dumps(obj,sort_keys=True,separators=(",",":")).encode()
        with TemporaryDirectory() as directory:
            folder = Path(directory)
            private, public = folder/"private", folder/"public"
            subprocess.run(["openssl","genpkey","-algorithm","ED25519","-out",str(private)],capture_output=True,check=True)
            subprocess.run(["openssl","pkey","-in",str(private),"-pubout","-out",str(public)],capture_output=True,check=True)
            payload = canonical(record)
            signed = self.sign(folder,private,payload)
            amounts, digest = economic_receipt.verify(signed,"C01",HEAD,NONCE,key=public,now=150)
            self.assertEqual(digest,sha256(payload).hexdigest())
            self.assertEqual(amounts["spent"],500_000)
            for field in ("input_rate","output_rate","spent","cap"):
                forged = json.loads(signed)
                forged["payload"] = base64.b64encode(canonical(record | {field: 1})).decode()
                with self.subTest(field=field), self.assertRaisesRegex(ValueError,"economic-signature"):
                    economic_receipt.verify(json.dumps(forged),"C01",HEAD,NONCE,key=public,now=150)
            for case, head, nonce in (("C02",HEAD,NONCE),("C01","2"*40,NONCE),("C01",HEAD,"3"*32)):
                with self.assertRaisesRegex(ValueError,"economic-identity"):
                    economic_receipt.verify(signed,case,head,nonce,key=public,now=150)
            with self.assertRaisesRegex(ValueError,"economic-expiry"):
                economic_receipt.verify(signed,"C01",HEAD,NONCE,key=public,now=300)
            with self.assertRaisesRegex(ValueError,"economic-expiry"):
                economic_receipt.verify(signed,"C01",HEAD,NONCE,key=public,now=250,min_remaining=90)
            excessive=self.sign(folder,private,canonical(record | {"spent":9_000_001}))
            with self.assertRaisesRegex(ValueError,"economic-margin"):
                economic_receipt.verify(excessive,"C01",HEAD,NONCE,key=public,now=150)
            with self.assertRaisesRegex(ValueError,"economic-trust-anchor-unavailable"):
                economic_receipt.verify(signed,"C01",HEAD,NONCE,now=150)

    def test_terminal_identity_and_stale_artifact(self):
        github = FakeGitHub(HEAD, b"zip", "a" * 40)
        repo = "jcarmonabastida-pixel/TGCV"
        review = gate.Review(repo,446927310,42,"web/pt0-codex-real",HEAD,9,
                             "sha256:"+sha256(b"zip").hexdigest(),"b"*40,frozenset(),"C02",NONCE)
        run = github.get_run(repo,42)
        gate.verify_run(review,run)
        for claim in ({"run_attempt":2},{"workflow_id":999},{"head_sha":"c"*40},
                      {"conclusion":"cancelled"},{"display_title":"TGCV PT0 C C01 "+NONCE},
                      {"display_title":"TGCV PT0 C C02 "+"c"*32}):
            with self.subTest(claim=claim), self.assertRaisesRegex(gate.Rejected,"run-identity"):
                gate.verify_run(review,run | claim)
        artifact, = github.list_artifacts(repo,42)
        gate.verify_artifact(review,[artifact],run)
        for listing, result in (([], "artifact-count"), ([artifact,artifact],"artifact-count"),
             ([artifact | {"expires_at":github.completed}],"artifact-window"),
             ([artifact | {"created_at":(datetime.now(timezone.utc)-timedelta(days=1)).isoformat()}],"artifact-window"),
             ([artifact | {"workflow_run":artifact["workflow_run"] | {"head_sha":"c"*40}}],"artifact-origin"),
             ([artifact | {"digest":"sha256:"+"c"*64}],"artifact-descriptor-digest")):
            with self.subTest(result=result), self.assertRaisesRegex(gate.Rejected,result):
                gate.verify_artifact(review,listing,run)
        with patch.object(github,"list_artifacts",side_effect=[[artifact],[]]):
            with self.assertRaisesRegex(gate.Rejected,"artifact-count"):
                gate.deliver(review,Path("."),github.get_run,github.list_artifacts,github.download_artifact)

    def test_j04_launcher_requires_namespaces_and_read_only_inputs(self):
        argv = launch_j04.command(Path("/bundle"),Path("/receipt"),HEAD,Path("/cache"),"c"*64,
                                   Path("/node"),None,12345)
        for flag in ("--unshare-all","--clearenv","--cap-drop","--die-with-parent","--new-session"):
            self.assertIn(flag,argv)
        for denied in ("--share-net","--bind","--no-sandbox"):
            self.assertNotIn(denied,argv)
        self.assertIn("/reviewed-receipt.json",argv)
        self.assertIn("/npm-cache.tar",argv)
        with patch.dict("os.environ",{"PT0_HOST_NET":"same"}), patch.object(j04_entry,"ns_identity",return_value="same"):
            with self.assertRaisesRegex(Failure, "phase=WORKER_NAMESPACES error=REJECTED"):
                j04_entry.witness()


if __name__ == "__main__":
    unittest.main()
