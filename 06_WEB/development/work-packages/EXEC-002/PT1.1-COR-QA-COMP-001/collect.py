"""Tras validar el ZIP hospedado. Ejecutar contra la carpeta result íntegra en un área privada."""
from pathlib import Path
import json,csv,sys,hashlib,shutil
root=Path(sys.argv[1]).resolve()
run=sys.argv[2]
def check(cond,label):
 if not cond: raise SystemExit('STOP '+label)
def load(p): return json.loads(p.read_bytes())
def path(a):
 parts=Path(a['path']).parts
 i=parts.index('raw')
 p=root.joinpath(*parts[i:]).resolve()
 check(p.is_relative_to(root/'raw') and p.is_file(),'ruta')
 return p
def specs(s):
 yield from s.get('specs',[])
 for x in s.get('suites',[]):yield from specs(x)
report=load(root/'results.json')
rows={r['id']:r for r in csv.DictReader(open(Path(__file__).with_name('matrix.csv')))}
seen=set()
dest=Path('review')
dest.mkdir()
failed=bool(report.get('errors'))
with open(dest/'audit.tsv','x') as out:
 for s in specs(report):
  for test in s['tests']:
   check(len(test['results'])==1,'reintento')
   result=test['results'][0]
   att=result['attachments']
   meta=[a for a in att if a['name']=='execution.json']
   if len(meta)!=1:
    failed=True
    print(s['title'],result['status'],'SIN METADATOS',file=out,sep='\t')
    continue
   m=load(path(meta[0]));r=m['row'];key=r['id']
   check(key in rows and key not in seen and {k:str(v) for k,v in r.items()}==rows[key],key)
   seen.add(key)
   check(m['sha']=='522d3af1e8c9125b08ddc3c313da104468210265' and m['attempt']=='1' and m['run']==run,'origen')
   check(m['browserName']==test['projectName']==r['engine'] and m['version'],key)
   check(m['actual']==dict(width=r['width'],height=r['height'],lang=r['lang'],dark=r['theme']=='dark',url=r['url']),key)
   evidence={a['name']:path(a) for a in att if a['name'].endswith(('.json','.png')) and 'path' in a}
   required={key+'.png','focus.png'}
   if r['kind']=='core':
    required.update(['fold.png','assets-cold.json','assets-reload.json','axe-initial.json','axe-'+('theme' if r['site']=='SL' else 'learn')+'.json'])
   missing=sorted(required-evidence.keys())
   failed |= bool(missing) or result['status']!='passed' or test['expectedStatus']!='passed'
   print(key,result['status'],m['version'],missing,file=out,sep='\t')
   for name,p in evidence.items():
    if name==key+'.png':shutil.copyfile(p,dest/name)
    if name.startswith('axe-'):
     axe=load(p)
     print(key,name,'violations',len(axe['violations']),'incomplete',len(axe['incomplete']),file=out,sep='\t')
     failed |= bool(axe['violations'])
 print('NOT RUN / SIN IDENTIFICAR',sorted(rows.keys()-seen),file=out)
check(len(seen)==234 and not failed,'consultar review/audit.tsv')
print('Resultados automáticos cotejados. Faltan revisión de incomplete, histórico, imágenes y decisión humana.')
