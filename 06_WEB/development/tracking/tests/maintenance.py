import os, shutil, tempfile, subprocess, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import track as t

files=[t.history,t.status,t.book,t.view]
rows=t.read(t.history)
last=next(r for r in reversed(rows) if r[1]=='PT1.1')
with t.status.open(encoding='utf-8-sig') as source:
    status=list(t.csv.DictReader(source))
states=t.json.loads(t.view.read_bytes())['estados']
counts=[sum(w['estado']==state for w in status) for state in states]
groups=[[w for w in status if w['fase']=='F'+str(i)] for i in range(6)]
accepted=[sum(w['estado']==states[5] for w in group) for group in groups]
event=last.copy()
event[2]=event[3]
event[4]='TEST'
event[5]='Nota de prueba omitida'
event[9]='Integrada' if last[9]!='Integrada' else 'Documental integrada'

def run(*args,ok=True):
    p=subprocess.run([sys.executable,'-B','track.py',*args],capture_output=True)
    assert (p.returncode==0)==ok,p.stderr

def batch(r):
    Path('batch').write_bytes(t.encode([t.fields]+r))
    return ['apply','batch',t.sha(Path(t.history.name).read_bytes())]

with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    for p in files+[Path(t.__file__)]:
        shutil.copy(p,'.')
    run('check')
    run('build')
    assert all(Path(p.name).read_bytes()==p.read_bytes() for p in files)
    for n in range(1,6):
        args=batch([event])
        code=f"""
import track,os
orig=track.write
count=0
def stop(*args):
    global count
    orig(*args)
    count+=1
    if count=={n}:os._exit(77)
track.write=stop
track.main()
"""
        assert subprocess.call([sys.executable,'-B','-c',code,*args])==77
        run('check')
        assert all(Path(p.name).read_bytes()==p.read_bytes() for p in files)
    print('Recuperación 5/5')
    for col,val in [(5,'https://private.invalid/secret'),(6,'https://github.com/jcarmonabastida-pixel/TGCV-Exchange/commit/'+'a'*40),(9,last[9]),(2,'Pendiente'),(4,rows[5][4]),(0,'2026-02-31')]:
        bad=event.copy()
        bad[col]=val
        run(*batch([bad]),ok=False)
    args=batch([event])
    procs=[subprocess.Popen([sys.executable,'-B','track.py',*args]) for _ in range(2)]
    assert sorted(p.wait() for p in procs)==[0,1]
    run(*args,ok=False)
    run('check')
    initial=Path(t.history.name).read_bytes()
    assert initial.startswith(t.history.read_bytes())
    assert 'Nota de prueba omitida' not in Path(t.view.name).read_text()
    extra=[]
    for i in range(200-len(rows)):
        r=event.copy()
        r[4]+=str(i)
        r[10]='Cambio '+str(i)
        extra.append(r)
    run(*batch(extra),ok=False)
    run(*batch(extra[:-1]))
    run('check')
    assert Path(t.history.name).read_bytes().startswith(initial)
    assert len(t.read(Path(t.history.name)))==200
    run(*batch(extra[-1:]),ok=False)
    run('check')
    for p in files:
        f=Path(p.name)
        b=f.read_bytes()
        f.write_bytes(b+b' ')
        run('check',ok=False)
        f.write_bytes(b)
    print('PASS concurrencia, prefijo, continuidad, metadatos, duplicados, capacidad y divergencias')

with t.ZipFile(t.book) as z:
    sheets=[t.ET.fromstring(z.read(k)) for k in t.names]
    assert len([n for n in z.namelist() if n.startswith('xl/worksheets/sheet')])==3
    assert sum(len(list(s.iter(t.ns+'f'))) for s in sheets)==408
    assert sum('outlineLevel' in r.attrib for r in sheets[1].iter(t.ns+'row'))==5
    assert sum(s.find(t.ns+'autoFilter') is not None for s in sheets)==2
    assert len([n for n in z.namelist() if n.startswith('xl/charts/chart')])==2
    d={c.get('r'):c.findtext(t.ns+'v') for c in sheets[0].iter(t.ns+'c')}
    assert [float(d[c+'4']) for c in 'ABCDEFGHI']==[46,counts[5],counts[5]/46,*counts[2:5],*counts[:2],counts[6]]
    assert [float(d['D'+str(i)]) for i in range(6,12)]==[n/len(g) for n,g in zip(accepted,groups)]
    assert [int(d['I'+str(i)]) for i in range(6,13)]==counts
    print('PASS estructura, indicadores y series del corte actual')
