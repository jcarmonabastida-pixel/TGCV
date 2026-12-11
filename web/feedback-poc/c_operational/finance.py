"""Direction's offline Ed25519 key, economic receipt and independent fingerprint tools."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
from tempfile import TemporaryDirectory
import time

from economic_receipt import verify

OPENSSL = "/usr/bin/openssl"
ED25519_SPKI = bytes.fromhex("302a300506032b6570032100")


def openssl(*args, capture=True):
    return subprocess.run([OPENSSL, *map(str, args)], check=True,
                          stdout=subprocess.PIPE if capture else None,
                          env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"}).stdout


def fingerprint(public):
    der = openssl("pkey", "-pubin", "-in", public, "-outform", "DER")
    if len(der) != len(ED25519_SPKI) + 32 or not der.startswith(ED25519_SPKI):
        raise ValueError("Se requiere una clave pública Ed25519.")
    return hashlib.sha256(der).hexdigest()


def amount(value):
    if not re.fullmatch(r"[0-9]{1,8}(?:[.,][0-9]{1,6})?", value):
        raise argparse.ArgumentTypeError("Use USD decimales con hasta seis decimales.")
    whole, _, fraction = value.replace(",", ".").partition(".")
    return int(whole) * 1_000_000 + int(fraction.ljust(6, "0"))


def write_new(path, data, mode=0o600):
    with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, mode), "wb") as stream:
        stream.write(data)


def generate(directory):
    directory.mkdir(mode=0o700)
    private = directory / "authority.pem"
    public = directory / "authority.pub"
    # OpenSSL prompts on the terminal. The passphrase never enters argv or the environment.
    write_new(private, openssl("genpkey", "-algorithm", "ED25519", "-aes-256-cbc"))
    write_new(public, openssl("pkey", "-in", private, "-pubout"), 0o644)
    return fingerprint(public)


def sha256_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def issue(args):
    if not re.fullmatch(r"[a-f0-9]{40}", args.head) or not re.fullmatch(r"[a-f0-9]{32}", args.nonce):
        raise ValueError("SHA o nonce inválido.")
    if not (0 < args.cap <= 10_000_000 - args.spent and min(args.input_rate, args.output_rate) > 0):
        raise ValueError("Tarifa o margen incompatible con USD 10.")
    if fingerprint(args.public) != args.fingerprint:
        raise ValueError("Huella distinta de la cotejada.")
    source = sha256_file(args.evidence)
    now = int(time.time())
    record = dict(issuer="TGCV-Direction", project="TGCV-Web", model="gpt-5.5", workflow=446927310,
                  case=args.case, head_sha=args.head, dispatch_nonce=args.nonce, source_sha256=source,
                  issued_at=now, expires_at=now + 1800, input_rate=args.input_rate,
                  output_rate=args.output_rate, spent=args.spent, cap=args.cap)
    payload = json.dumps(record, sort_keys=True, separators=(",", ":")).encode()
    with TemporaryDirectory(prefix="tgcv-receipt-") as directory:
        data = Path(directory) / "payload"
        data.write_bytes(payload)
        signature = openssl("pkeyutl", "-sign", "-rawin", "-inkey", args.private, "-in", data)
    envelope = json.dumps(dict(payload=base64.b64encode(payload).decode(),
                               signature=base64.b64encode(signature).decode()), separators=(",", ":"))
    verify(envelope, args.case, args.head, args.nonce, key=args.public, min_remaining=600)
    write_new(args.output, (envelope + "\n").encode())
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("nonce")
    commands.add_parser("generate").add_argument("directory", type=Path)
    commands.add_parser("fingerprint").add_argument("public", type=Path)
    for name in ("issue", "verify"):
        command = commands.add_parser(name)
        command.add_argument("case", choices=("C01", "C02", "C03"))
        command.add_argument("head")
        command.add_argument("nonce")
        command.add_argument("--public", type=Path, required=True)
        command.add_argument("--fingerprint", required=True)
        command.add_argument("--evidence", type=Path, required=True)
    signing = commands.choices["issue"]
    signing.add_argument("--private", type=Path, required=True)
    signing.add_argument("--output", type=Path, required=True)
    for field in ("input-rate", "output-rate", "spent", "cap"):
        signing.add_argument("--" + field, type=amount, required=True)
    checking = commands.choices["verify"]
    checking.add_argument("receipt", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "nonce":
            print(secrets.token_hex(16))
        elif args.command == "generate":
            print(generate(args.directory))
        elif args.command == "fingerprint":
            print(fingerprint(args.public))
        elif args.command == "issue":
            print(issue(args))
        else:
            if fingerprint(args.public) != args.fingerprint:
                raise ValueError("Huella distinta de la cotejada.")
            from economic_receipt import parse
            envelope = args.receipt.read_text()
            _, digest = verify(envelope, args.case, args.head, args.nonce, key=args.public)
            payload = parse(base64.b64decode(parse(envelope)["payload"], validate=True))
            if payload["source_sha256"] != sha256_file(args.evidence):
                raise ValueError("Evidencia distinta de la firmada.")
            print(digest)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Operación rechazada ({error.__class__.__name__}).\n")


if __name__ == "__main__":
    main()
