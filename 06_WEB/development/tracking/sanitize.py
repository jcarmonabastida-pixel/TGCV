"""Exportar desde una copia aislada del maestro inicial. No ejecutar en el original."""
from pathlib import Path
import re,sys
from zipfile import ZipFile
import track as t

act=b'https://github.com/jcarmonabastida-pixel/TGCV/blob/d5a48ab3df9b73e5ded441e186a5c3768aecc320/06_WEB/development/work-packages/TRACK-002/DEC-WEB-TRACK-005.md'
private=rb'https://github\.com/jcarmonabastida-pixel/TGCV-(?:Evidence|Exchange)/[^"\s,<>]+'
def export(src):
    # No copiar los originales al destino. Solo aceptar el corte custodiado.
    import hashlib
    for name,digest in original.items():
        t.require(hashlib.sha256((src/name).read_bytes()).hexdigest()==digest,'Original distinto')
    with ZipFile(src/t.book.name) as z:
        parts={n:re.sub(private,act,z.read(n)) for n in z.namelist()}
    rows=t.read(src/t.history.name)
    for row in rows:
        row[6]=re.sub(private,act,row[6].encode()).decode()
    files=t.products(rows, t.workbook(parts))
    for path,data in files.items():
        with path.open("xb") as out: out.write(data)

original={
    'TGCV-WEB-TRACK-001.xlsx':'ec8f15bcf30a78dc5ac57c6ec766db90bda7210c56bca6aae9a5db873030535e',
    'WP-HISTORY.csv':'3d58822806e0c375c8352e99998f8260baacb23391013cf6e2a6e02581b7ba24',
    'WP-STATUS.csv':'7aadd9024a843ce354c79c23bc8e53590f75f7bc79bc0e84ade56bd6a3f347d3',
    'TRACK-VIEW.json':'4a80e9e53883bc52ba38afe5a398cba23a2d63385384d18984d428d9175dbfcd',
}
if __name__=='__main__':
    source=Path(sys.argv[1]).resolve()
    t.require(source!=t.root.resolve(),'Separar maestro y destino')
    t.require(not any(p.exists() for p in (t.book,t.history,t.status,t.view)),'Usar destino vacío')
    export(source)
