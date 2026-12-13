from collections import Counter
import csv,re,hashlib,itertools
from pathlib import Path
def check(ok,label):
 if not ok: raise SystemExit('STOP '+label)
def read(n):return Path(n).read_text().splitlines()
rows=list(csv.DictReader(open('matrix.csv')))
expected={(e,s,t,k,d) for e,s,t in itertools.product(['chromium','firefox','webkit'],['ES','EN','SL'],['light','dark']) for k,ds in [('core',['desktop','tablet','mobile']),('edge','320 384 385 480 481 1024 1025'.split()),('reflow',['desktop','tablet','mobile'])] for d in ds}
check(len(rows)==234 and {tuple(r['id'].split('-')) for r in rows}==expected,'matriz')
tests=[re.search(r'\[(\w+)\].* › (\S+) › L1$',x).groups() for x in read('../log/list') if ' › ' in x]
check(Counter(tests)==Counter((r['engine'],r['id']) for r in rows),'ejecutores')
check(hashlib.sha256(Path('../log/history').read_bytes()).hexdigest()=='3aa869b4453d53ee638b3127f38d1f20b5b73b645aa4aaf404ccab1a9a6f915f','inventario histórico')
print('Descubrimiento sin ejecución',Counter(r['kind'] for r in rows),Counter(e for e,i in tests),'histórico 531')
