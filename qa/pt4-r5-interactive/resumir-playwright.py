"""Record each assertion and its last executed result from Playwright JSON."""

import argparse
import csv
import json
from pathlib import Path


STATUS = {
    "passed": "PASS",
    "failed": "FAIL",
    "timedOut": "FAIL",
    "interrupted": "NOT RUN",
    "skipped": "NOT RUN",
}


def cases(suite, prefix=()):
    title = suite.get("title")
    names = (*prefix, title) if title and title != suite.get("file") else prefix
    for spec in suite.get("specs", []):
        for test in spec["tests"]:
            yield spec, test, " › ".join((*names, spec["title"]))
    for child in suite.get("suites", []):
        yield from cases(child, names)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--ejecucion", required=True)
    parser.add_argument("--salida", required=True, type=Path)
    parser.add_argument("informes", nargs="+", type=Path)
    args = parser.parse_args()
    columns = (
        "sha", "ejecucion", "perfil", "archivo", "linea", "prueba", "resultado",
        "intentos", "duracion_ms", "error",
    )
    with args.salida.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for file in args.informes:
            report = json.loads(file.read_text(encoding="utf-8"))
            for suite in report["suites"]:
                for spec, test, title in cases(suite):
                    final = test["results"][-1] if test["results"] else {"status": "skipped"}
                    status = STATUS[final["status"]]
                    if test.get("status") == "unexpected":
                        status = "FAIL"
                    error = final.get("error", {}).get("message", "")
                    writer.writerow(dict(
                        sha=args.sha, ejecucion=args.ejecucion, perfil=test["projectName"],
                        archivo=spec["file"], linea=spec["line"], prueba=title, resultado=status,
                        intentos=len(test["results"]), duracion_ms=final.get("duration", ""),
                        error=error.splitlines()[0] if error else "",
                    ))


if __name__ == "__main__":
    main()
