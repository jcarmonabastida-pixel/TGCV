"""Verify a detached economic authorization from the reviewed finance signer."""
import base64
import hashlib
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import time

POLICY_KEY = Path(__file__).with_name("economy-authority.pub")
AMOUNTS = {"input_rate", "output_rate", "spent", "cap"}
FIELDS = AMOUNTS | {"issuer", "project", "model", "workflow", "case", "head_sha",
                    "dispatch_nonce", "issued_at", "expires_at", "source_sha256"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def parse(raw):
    def pairs(items):
        mapping = dict(items)
        require(len(mapping) == len(items), "economic-duplicate-key")
        return mapping
    return json.loads(raw, object_pairs_hook=pairs)


def verify(envelope, case, head, nonce, *, key=POLICY_KEY, now=None, min_remaining=0):
    """The signer key comes exclusively from the reviewed commit, never dispatch inputs."""
    require(key.is_file() and key.read_bytes().startswith(b"-----BEGIN PUBLIC KEY-----\n"),
            "economic-trust-anchor-unavailable")
    require(len(envelope) <= 8192, "economic-envelope-limit")
    signed = parse(envelope)
    require(type(signed) is dict and signed.keys() == {"payload", "signature"}, "economic-envelope")
    payload = base64.b64decode(signed["payload"], validate=True)
    signature = base64.b64decode(signed["signature"], validate=True)
    require(0 < len(payload) <= 2048 and len(signature) == 64, "economic-signature-envelope")
    with TemporaryDirectory(prefix="c-economic-") as directory:
        folder = Path(directory)
        data, sig = folder / "payload", folder / "signature"
        data.write_bytes(payload)
        sig.write_bytes(signature)
        result = subprocess.run(["/usr/bin/openssl", "pkeyutl", "-verify", "-pubin", "-rawin",
                                 "-inkey", str(key), "-in", str(data), "-sigfile", str(sig)],
                                env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"},
                                capture_output=True, timeout=5)
        require(result.returncode == 0, "economic-signature")
    record = parse(payload)
    require(type(record) is dict and record.keys() == FIELDS and
            payload == json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False).encode(),
            "economic-payload")
    require(record["issuer"] == "TGCV-Direction" and record["project"] == "TGCV-Web"
            and record["model"] == "gpt-5.5" and record["workflow"] == 446927310
            and record["case"] == case and case in ("C01", "C02", "C03")
            and record["head_sha"] == head and re.fullmatch(r"[a-f0-9]{40}", head)
            and record["dispatch_nonce"] == nonce and re.fullmatch(r"[a-f0-9]{32}", nonce)
            and re.fullmatch(r"[a-f0-9]{64}", record["source_sha256"]), "economic-identity")
    require(all(type(record[name]) is int and record[name] >= 0
                for name in AMOUNTS | {"issued_at", "expires_at"}), "economic-value")
    now = int(time.time()) if now is None else now
    require(record["issued_at"] <= now and now + min_remaining < record["expires_at"]
            <= record["issued_at"] + 1800, "economic-expiry")
    require(0 < record["cap"] <= 10_000_000 - record["spent"]
            and min(record["input_rate"], record["output_rate"]) > 0, "economic-margin")
    return {name: record[name] for name in AMOUNTS}, hashlib.sha256(payload).hexdigest()


if __name__ == "__main__":
    import os
    fields = ("REVIEWED_CASE", "GITHUB_SHA", "REVIEWED_NONCE")
    try:
        _, digest = verify(os.environ["SIGNED_BUDGET"], *(os.environ[key] for key in fields))
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as error:
        raise SystemExit("Economic admission refused (" + type(error).__name__ + ")") from None
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as out:
        print(f"economic_digest={digest}", file=out)
