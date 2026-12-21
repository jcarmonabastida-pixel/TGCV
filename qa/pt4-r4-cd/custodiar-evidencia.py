"""Recupera el conjunto de recepción desde ZIP oficiales guardados localmente."""
import argparse
import base64
import hashlib
import io
import json
import re
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
DEST = HERE / "evidencias" / "E"


def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def json_entry(archive, name):
    return json.loads(archive.read(name))


def playwright_summary(archive, engine):
    html = archive.read("playwright-report/e2e/index.html")
    embedded = re.search(rb"data:application/zip;base64,([A-Za-z0-9+/=]+)", html)
    assert embedded, engine
    checks = []
    incidents = []
    with ZipFile(io.BytesIO(base64.b64decode(embedded[1]))) as report:
        summary = json_entry(report, "report.json")
        for file in summary["files"]:
            for test in json_entry(report, file["fileId"] + ".json")["tests"]:
                if test["title"].startswith("R4-E ·"):
                    incidents.append({
                        "engine": engine,
                        "project": test["projectName"],
                        "title": test["title"],
                        "attempts": [result["status"] for result in test["results"]],
                    })
                for result in test["results"]:
                    for attachment in result.get("attachments", []):
                        if attachment["name"] != "q28-axe":
                            continue
                        body = attachment["body"]
                        data = json.loads(body)
                        checks.append({
                            "engine": engine,
                            "project": test["projectName"],
                            "title": test["title"],
                            "url": data["url"],
                            "version": data["testEngine"]["version"],
                            "sha256": hashlib.sha256(body.encode()).hexdigest(),
                            "violations": [rule["id"] for rule in data["violations"]],
                            "incomplete": [
                                {"rule": rule["id"], "targets": [node["target"] for node in rule["nodes"]]}
                                for rule in data["incomplete"]
                            ],
                        })
    return summary["stats"], checks, incidents


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--actions", type=Path, default=HERE / "evidencias/actions-E.json")
    parser.add_argument("--archives", type=Path, required=True, help="Índice JSON con rutas locales de los ZIP y sus IDs.")
    parser.add_argument("--firefox-log", type=Path, help="Evidencia textual si el informe ZIP no es recuperable.")
    options = parser.parse_args()
    action = json.loads(options.actions.read_text(encoding="utf-8"))
    sha = action["headSha"]
    assert action["status"] == "completed" and action["conclusion"] in {"success", "failure"}
    engines = {job["name"]: job["conclusion"] for job in action["jobs"] if job["name"].startswith("browser (")}
    assert engines == {"browser (chromium)": "success", "browser (webkit)": "success", "browser (firefox)": action["conclusion"]}
    items = json.loads(options.archives.read_text(encoding="utf-8"))
    required = {"comparison", *(f"{group}-{engine}" for group in ("report", "book") for engine in ("chromium", "firefox", "webkit"))}
    if options.firefox_log:
        assert action["conclusion"] == "failure"
        required.remove("report-firefox")
    assert set(items) == required
    for section in ("comparativas", "viewport", "recorridos", "sesion-recuperacion"):
        (DEST / section).mkdir(parents=True, exist_ok=True)
    metadata = {}
    book = {}
    axe = []
    stats = {}
    incidents = []
    for key, item in sorted(items.items()):
        path = Path(item["path"])
        payload = path.read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        assert digest == item.get("sha256", digest)
        metadata[key] = {"id": item["id"], "name": item["name"], "sha256": digest, "size": len(payload)}
        with ZipFile(path) as archive:
            members = archive.namelist()
            if key == "comparison":
                for name in ("reservas-R.json", "comparison.json", "legal-isolation.json", "q20-carrera.json"):
                    (DEST / name).write_bytes(archive.read(name))
                for name in members:
                    if name.endswith(".png") and PurePosixPath(name).name == name:
                        content = archive.read(name)
                        assert content.startswith(b"\x89PNG\r\n\x1a\n")
                        (DEST / "comparativas" / name).write_bytes(content)
            elif key.startswith("book-"):
                preview = json_entry(archive, "preview.json")
                manifest = json_entry(archive, "manifest.json")
                sync = json_entry(archive, "sync.json")
                assert preview["status"] == "PREVIEW_ONLY" and preview["head"] == sha == preview["source"]
                assert manifest["technical_commit"] == sha and sync["determinism"] == sync["validation"]["status"] == "PASS"
                book[key] = {
                    "preview": {name: preview[name] for name in ("status", "head", "source", "outputs")},
                    "sync": {"status": sync["status"], "determinism": sync["determinism"], "validation": sync["validation"]["status"]},
                    "manifestSha256": hashlib.sha256(archive.read("manifest.json")).hexdigest(),
                    "editorialCommit": manifest["editorial_commit"],
                    "entries": len(manifest["entries"]),
                }
                if key == "book-chromium":
                    (DEST / "libro-manifest.json").write_bytes(archive.read("manifest.json"))
            else:
                engine = key.removeprefix("report-")
                for name in members:
                    basename = PurePosixPath(name).name
                    if name.startswith("test-results/") and basename.startswith(("pt4-", "D-", "E-sesion-")) and basename.endswith(".png"):
                        section = (
                            "viewport" if basename.startswith("pt4-")
                            else "recorridos" if basename.startswith("D-")
                            else "sesion-recuperacion"
                        )
                        content = archive.read(name)
                        assert content.startswith(b"\x89PNG\r\n\x1a\n")
                        (DEST / section / basename).write_bytes(content)
                stats[engine], checks, focal = playwright_summary(archive, engine)
                axe.extend(checks)
                incidents.extend(focal)
    assert len(list((DEST / "viewport").glob("*.png"))) == 24
    assert len(list((DEST / "comparativas").glob("*.png"))) == 48
    if options.firefox_log:
        log = json.loads(options.firefox_log.read_text(encoding="utf-8"))
        assert log["sha"] == sha and action["url"].endswith(f"/{log['run']}")
        for line in log["summary"]:
            match = re.search(r"✓\s+\d+ \[(firefox-[a-z]+)\].*?› (R4-E · .*?) \([^)]+\)$", line)
            if match:
                project, title = match.groups()
                incidents.append({"engine": "firefox", "project": project, "title": title, "attempts": ["passed"], "jobLog": log["job"]})
        stats["firefox"] = {"jobLog": log["job"], "summary": log["summary"], "artifact": log["artifact"]}
    expected_engines = {"chromium", "webkit"} if options.firefox_log else {"chromium", "firefox", "webkit"}
    assert len(list((DEST / "sesion-recuperacion").glob("*.png"))) == len(expected_engines) * 3
    assert len({item["sha256"] for item in axe}) == len(axe)
    if options.firefox_log or action["conclusion"] == "success":
        assert len(axe) == len(expected_engines) * 6
    assert {item["engine"] for item in axe} == expected_engines
    assert all(not item["violations"] for item in axe)
    assert len({(item["project"], item["title"]) for item in incidents}) == 27
    assert all(item["attempts"][-1] == "passed" for item in incidents)
    assert len({item["manifestSha256"] for item in book.values()}) == 1
    save_json(DEST / "artefactos.json", {"sha": sha, "run": action["url"], "archives": metadata})
    save_json(DEST / "libro.json", book)
    save_json(DEST / "axe.json", axe)
    save_json(DEST / "navegadores.json", stats)
    save_json(DEST / "incidencias-por-perfil.json", incidents)


if __name__ == "__main__":
    main()
