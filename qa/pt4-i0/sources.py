import argparse
import csv
import hashlib
import io
import json
import pathlib
import re
import subprocess

root = "06_WEB/development/work-packages/EXEC-003"
path = root + "/PT4.8"
strategy = "b8aef4232a40bc27c0d13649aa9d4350ec44d74b"
design = "d837910d8ca9595d716f7463a21eade5b775f054"
base = "6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee"
sources = {
    "MANDATO-IMPLEMENTACION.md": design,
    "PREP-001-PLAN-QA.md": "03db38f9c6dcbb8fb2c2c3ff15d168427ca50686",
    "PREP-001-DELTA-SEMANTICO.csv": "e5de5f2d31bbab658ac513e1832c2f641b2d7aee",
    "DEC-WEB-EXEC-PT4-001.md": "49ab41d7fb99d647d12b6734a19704937fb8b10b",
    "PREP-001-MATRIZ-HEREDADA.csv": "33d87ede6a100b060b2ba64db359ff049e6abe70",
    "PREP-001-MATRIZ-FULL-CHAIN.csv": "e2eb9df0f3816d13830b7e924f4ef86931d833c5",
    "PREP-001-FIXTURE-TEMPORAL.json": "53e8e6adc6172dc70573c81d82649d169f310f37",
    "PREP-001-ORACULOS.md": "1138774a8fa354195fc660d096d45b910e506e5b",
    "PREP-001-TEST-TEMPORAL-v02.py": "ec3feba9f07bea19a1fa02dc34b1ef9d204f927d",
    "PREP-001-QA-HISTORICA-001.md": "c29b43706f2b90a42b657f618d95ec2b66061783",
    "PREP-001-SEMANTICA-CONSOLIDADA-v01.csv": "5ac2e184511167e7cd1ced16814bc278ab852da3",
    "PREP-001-QA-CASOS-v01.md": "ac814c39bf82cd2e9b8c7d867c58fc79e05c1c29",
    "PREP-001-HEREDADA-RECONCILIADA-v01.csv": "ed3c4c097eb6b52c7000eff3fbdf225e55c8e51c",
    "PREP-001-QA-TRANSVERSAL-v01.md": "a97a664c369fd44af45b9d1ef92c4c26272d2d0f",
    "PREP-001-HEREDADA-EVIDENCIA-v01.csv": "02a9633e0949824033984b2ba301d44072fdd368",
    "PREP-001-DICTAMEN-v01.md": "3da1c5da7e560cb95ef8aa6236d59d3ed786173e",
}
trees = {
    "PT4.4": ("b98f606ab6163ea50f9b472ea5d5aebfb9ca3d72", root + "/PT4.4"),
    "PT4.5": ("91c09bf76f4bb3e22c5a9f7eab196dfce84d2f22", root + "/PT4.5"),
    "PT4.6": ("ad159d6110f53ced23496ea4b6d2da856d065b21", root + "/PT4.6"),
    "Full Chain": ("d717c36831c7a203ec7cdc15c79bc23351f36e63", "prototypes/collective_toy"),
    "TRACK": ("503861313ee064457bd2abeecfb05ea19641d50d", "06_WEB/development/tracking"),
}
required = ["PREP-001-ENCARGO-CODEX-v06.md", "DEC-WEB-PT4-BUDGET-001.md",
            "DEC-WEB-PREP-001.md", "DEC-WEB-EXEC-PT4-001.md"]

def git(*args):
    return subprocess.check_output(["git", *args])

def read(ref, file):
    return git("show", f"{ref}:{file}")

def table(data):
    rows = list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
    by_id = {row["id"]: row for row in rows}
    assert len(rows) == len(by_id)
    return by_id

def tokens(value):
    return set(re.findall(r"(?:ACC-D|[A-Z]+)[0-9]+", value))

def info(name, data):
    print(name, len(data), hashlib.sha256(data).hexdigest())

def write_csv(destination, filename, rows):
    with (destination / filename).open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run(destination):
    assert git("rev-parse","origin/web/integration-current-001").decode().strip() == base
    assert git("rev-parse","origin/strategy/tgcv-web-master").decode().strip() == strategy
    for name in required:
        info(f"{strategy}:{path}/{name}", read(strategy, f"{path}/{name}"))
    fixed = {}
    for name, ref in sources.items():
        fixed[name] = read(ref, f"{path}/{name}")
        info(f"{ref}:{path}/{name}", fixed[name])
    for name, (ref, folder) in trees.items():
        obj = git("rev-parse", f"{ref}:{folder}").decode().strip()
        paths = git("ls-tree", "-r", "--name-only", ref, "--", folder).decode().splitlines()
        print("TREE", name, ref, obj, len(paths))
    manifest = json.loads(read(design, f"{path}/manifest.json"))
    differences = []
    for name, expected in manifest.items():
        data = read(design, f"{path}/{name}")
        actual = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
        if actual != expected:
            differences.append((name, expected, actual))
    print("MANIFEST", len(manifest), "differences:", differences)
    assert len(manifest) == 71 and not differences
    original = table(read(design, f"{path}/trazabilidad-individual-canonica.csv"))
    delta = table(fixed["PREP-001-DELTA-SEMANTICO.csv"])
    sem = table(fixed["PREP-001-SEMANTICA-CONSOLIDADA-v01.csv"])
    legacy = table(fixed["PREP-001-MATRIZ-HEREDADA.csv"])
    reconciled = table(fixed["PREP-001-HEREDADA-RECONCILIADA-v01.csv"])
    associated = table(fixed["PREP-001-HEREDADA-EVIDENCIA-v01.csv"])
    transversal = fixed["PREP-001-QA-TRANSVERSAL-v01.md"].decode()
    cross = set(re.findall(r"^\| ([A-Z]+[0-9]+) \|", transversal, re.M))
    print("COUNTS", *map(len, (original, delta, sem, legacy, reconciled, associated, cross)))
    assert original.keys() == delta.keys() == sem.keys()
    assert legacy.keys() == reconciled.keys() == (associated.keys() | cross)
    assert not associated.keys() & cross
    inverse = {key: set() for key in legacy}
    for key, row in original.items():
        for link in tokens(row["pt45"]) | tokens(row["pt46"]):
            if link in inverse:
                inverse[link].add(key)
    for key in legacy:
        original_links = tokens(legacy[key]["pt48_original"])
        assoc_links = tokens(associated.get(key, {}).get("pt48", ""))
        if original_links != inverse[key] or original_links - assoc_links:
            print("LEGACY_ORIGINAL", key, sorted(original_links), sorted(inverse[key]), sorted(assoc_links))
    for key in original:
        for old, addition, complement in (("pt45","pt45_adicional","pt45_complementario"),
                                          ("pt46","pt46_adicional","pt46_complementario"),
                                          ("qa","qa_adicional","qa_complementario")):
            links = tokens(delta[key][addition])
            if missing := links - tokens(original[key][old]) - tokens(sem[key][complement]):
                print("DELTA_NOT_CONSOLIDATED", key, old, sorted(missing))
    fcreadme = read(trees["PT4.4"][0], f"{root}/PT4.4/README.md").decode()
    fc_expected = dict((item[0],item[1:]) for item in re.findall(
        r"^\| (FC\d{2}) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|$", fcreadme, re.M))
    fc_actual = {key: tuple(row[col] for col in ("grupo","capacidad","actuacion_original"))
                 for key,row in table(fixed["PREP-001-MATRIZ-FULL-CHAIN.csv"]).items()}
    assert fc_expected == fc_actual and len(fc_actual) == 40
    print("FC", len(fc_actual), "coincidencias literales")
    contracts = table(read(trees["PT4.6"][0], f"{root}/PT4.6/contratos.csv"))
    assert len(contracts) == 35
    for level in ("PT4.5", "PT4.6"):
        catalog = table(read(trees[level][0], f"{root}/{level}/requisitos.csv"))
        assert catalog.keys() == {key for key, row in legacy.items() if row["fuente"] == level}

    if destination:
        destination.mkdir(parents=True, exist_ok=True)
        create_matrices(destination, original, sem, delta, legacy, reconciled, associated,
                        transversal, fc_actual, fixed)


def cases(*values):
    return " ".join(sorted(set().union(*(tokens(value) for value in values))))


def create_matrices(destination, original, sem, delta, legacy, reconciled, associated,
                    transversal, fc_actual, fixed):
    rows = []
    for key, row in original.items():
        proposal = delta[key]
        reviewed = sem[key]
        rows.append({
            "id": key, "fuente": "PT4.8", "requisito": row["redaccion_original"],
            "criterio_original": row["criterio"], "asercion_revisada": reviewed["asercion"],
            "pt45_original": row["pt45"], "pt45_delta": proposal["pt45_adicional"],
            "pt45_revision": reviewed["pt45_complementario"], "pt46_original": row["pt46"],
            "pt46_delta": proposal["pt46_adicional"], "pt46_revision": reviewed["pt46_complementario"],
            "pt48_original": "", "pt48_delta": "", "pt48_revision": "",
            "operaciones_originales": row["operaciones"],
            "operaciones_delta": proposal["operaciones_adicionales"],
            "qa_original": row["qa"], "qa_revision": reviewed["qa_complementario"],
            "qa_delta": proposal["qa_adicional"],
            "qa_acumulado": cases(row["qa"], reviewed["qa_complementario"], proposal["qa_adicional"]),
            "precision_propuesta": proposal["precision"], "resultado_candidato": "NOT RUN",
        })
    specific = dict(re.findall(r"^\| ([A-Z]+[0-9]+) \| [^|]+ \| (.*?) \|$", transversal, re.M))
    for key, row in legacy.items():
        revision = reconciled[key]
        association = associated.get(key, {})
        asercion = specific.get(key) or association["aserciones_vinculadas"]
        rows.append({
            "id": key, "fuente": row["fuente"], "requisito": row["requisito_original"],
            "criterio_original": "", "asercion_revisada": asercion,
            "pt45_original": "", "pt45_delta": "", "pt45_revision": "",
            "pt46_original": "", "pt46_delta": "", "pt46_revision": "",
            "pt48_original": row["pt48_original"], "pt48_delta": row["pt48_delta_propuesto"],
            "pt48_revision": association.get("pt48", revision["pt48_revision_complementaria"]),
            "operaciones_originales": "", "operaciones_delta": "",
            "qa_original": row["qa_propuesto"], "qa_revision": association.get("qa", ""),
            "qa_delta": "",
            "qa_acumulado": cases(row["qa_propuesto"], revision["qa_acumulado"],
                                  association.get("qa", ""), specific.get(key, "").split(":")[0]),
            "precision_propuesta": "", "resultado_candidato": "NOT RUN",
        })
    assert len(rows) == 254
    write_csv(destination, "requisitos.csv", rows)

    fc_matrix = table(fixed["PREP-001-MATRIZ-FULL-CHAIN.csv"])
    write_csv(destination, "capacidades.csv", [
        {"id": key, "grupo": fields[0], "capacidad": fields[1], "actuacion": fields[2],
         "qa_propuesto": fc_matrix[key]["qa_propuesto"],
         "resultado_candidato": "DIFERIDO" if key == "FC10" else "NOT RUN"}
        for key, fields in fc_actual.items()
    ])

    specifications = fixed["PREP-001-QA-CASOS-v01.md"].decode()
    checks = re.findall(r"^\| (Q[0-9]{2}) \| (.*?) \| (.*?) \| (.*?) \|$", specifications, re.M)
    assert len(checks) == 32
    write_csv(destination, "grupos-qa.csv", [
        {"id": key, "estimulo": stimulus, "oraculo": oracle, "contrato": contract,
         "requisitos": " ".join(row["id"] for row in rows if key in row["qa_acumulado"].split()),
         "capacidades": " ".join(item for item in fc_matrix if key in fc_matrix[item]["qa_propuesto"].split()),
         "resultado_candidato": "NOT RUN"}
        for key, stimulus, oracle, contract in checks
    ])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verifica las fuentes canónicas de admisión PT4.")
    parser.add_argument("--matrices", type=pathlib.Path)
    run(parser.parse_args().matrices)
