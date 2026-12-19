"""Extractos verificables del ZIP Chromium, sin modificar capturas ni resultados."""
import argparse
import base64
import hashlib
import io
import json
import pathlib
import re
import zipfile


def attachments(node, collected, project=None):
    if isinstance(node, dict):
        project = node.get("projectName", project)
        if node.get("name") in {"q31-candidate-load", "q28-axe"} and node.get("body"):
            collected.setdefault(node["name"], []).append((project, json.loads(node["body"])))
        for value in node.values():
            attachments(value, collected, project)
    elif isinstance(node, list):
        for value in node:
            attachments(value, collected, project)


def emit(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=pathlib.Path)
    parser.add_argument("destination", type=pathlib.Path)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    digest = hashlib.sha256(args.archive.read_bytes()).hexdigest()
    assert digest == args.sha256
    args.destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.archive) as artifact:
        captures = sorted(name for name in artifact.namelist()
                          if re.search(r"/pt4-(es|en)-(dark|light)-\d+\.png$", name))
        expected = [f"pt4-{locale}-{theme}-{width}.png"
                    for locale in ("es", "en") for theme in ("dark", "light")
                    for width in (320, 390, 768, 1024, 1440, 1920)]
        assert sorted(pathlib.Path(item).name for item in captures) == sorted(expected)
        (args.destination / "q27-capturas.sha256").write_text("".join(
            f"{hashlib.sha256(artifact.read(name)).hexdigest()}  {name}\n" for name in captures
        ), encoding="utf-8")
        html = artifact.read("playwright-report/e2e/index.html").decode()
        data = re.search(r"data:application/zip;base64,([A-Za-z0-9+/=]+)", html).group(1)
        collected = {}
        with zipfile.ZipFile(io.BytesIO(base64.b64decode(data))) as report:
            for name in report.namelist():
                if name.endswith(".json"):
                    attachments(json.loads(report.read(name)), collected)
    timing = [dict(project=project, routes=body) for project, body in collected["q31-candidate-load"]]
    axe = [
        dict(project=project, violations=[item["id"] for item in body["violations"]],
             incomplete=[{"id": item["id"], "nodes": [node["target"] for node in item["nodes"]]}
                         for item in body["incomplete"]])
        for project, body in collected["q28-axe"]
    ]
    assert len(timing) == 3 and len(axe) == 6
    emit(args.destination / "q31-navegador.json", timing)
    emit(args.destination / "q28-axe-resumen.json", axe)
    print(f"ZIP {digest}. Capturas {len(captures)}. Informes axe {len(axe)}. Proyectos de carga {len(timing)}.")


if __name__ == "__main__":
    main()
