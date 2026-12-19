"""Compara dos builds Astro y mide los activos de carga inicial y diferida."""
import argparse
import gzip
import hashlib
import json
import pathlib

def evidence(data):
    return {"bytes": len(data), "gzipBytes": len(gzip.compress(data, mtime=0)),
            "sha256": hashlib.sha256(data).hexdigest()}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=pathlib.Path)
    parser.add_argument("candidate", type=pathlib.Path)
    parser.add_argument("--sha", required=True)
    args = parser.parse_args()
    routes = []
    for name, route in [
        ("home-es", "index.html"), ("home-en", "en/index.html"),
        ("experiment-es", "experimenta/index.html"), ("experiment-en", "en/experiment/index.html"),
    ]:
        baseline = (args.baseline / (name + ".html")).read_bytes()
        candidate = (args.candidate / route).read_bytes()
        routes.append({"route": route, "baseline": evidence(baseline),
                       "candidate": evidence(candidate), "sameBytes": baseline == candidate})
    assets = [{"file": item.name, **evidence(item.read_bytes())}
              for item in sorted((args.candidate / "_astro").glob("*.js"))
              if item.name.startswith(("browser.", "legacy-graph-replay.", "historical-browser-replay.",
                                       "IntegratedDemonstrator."))]
    print(json.dumps({"baseline": "6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee",
                      "candidate": args.sha, "routes": routes, "assets": assets}, indent=2))

if __name__ == "__main__":
    main()
