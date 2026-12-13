"""Pruebas de herramientas con datos sintéticos. Ninguna página ni navegador."""
from pathlib import Path
import tempfile,subprocess,sys,csv,json
from baseline import compare,Image,check
here=Path(__file__).resolve().parent
def run(args,cwd,ok=True):
 p=subprocess.run([sys.executable,*args],cwd=cwd,capture_output=True,text=True)
 check((p.returncode==0)==ok,(p.stdout,p.stderr))
 if not ok:check('STOP' in p.stderr,p.stderr)
with tempfile.TemporaryDirectory() as d:
 d=Path(d)
 a=Image.new('RGB',(90,900));a.paste('blue',(0,220,90,305));b=Image.new('RGB',(90,914));b.paste(a,(0,14))
 v=compare(a,b,d/'dummy',844)
 check(v['deltaY']==14 and v['alignedBounds']==None and v['originBounds']!=None,'alineación')
 b.putpixel((3,800),(255,0,0));check(compare(a,b,d/'fault',844)['alignedBounds']!=None,'diferencia')
 src=d/'package';src.mkdir()
 (src/'matrix.csv').write_bytes((here/'matrix.csv').read_bytes())
 raw=d/'raw';raw.mkdir()
 specs=[]
 (raw/'fixture').write_text('{"violations":[],"incomplete":[]}')
 for r in csv.DictReader(open(src/'matrix.csv')):
  for k in ('width','height'):r[k]=int(r[k])
  key=r['id']
  m=dict(row=r,attempt='1',sha='522d3af1e8c9125b08ddc3c313da104468210265',run='synthetic',browserName=r['engine'],version='synthetic',actual=dict(width=r['width'],height=r['height'],lang=r['lang'],dark=r['theme']=='dark',url=r['url']))
  (raw/key).write_text(json.dumps(m))
  att=[dict(name='execution.json',path='raw/'+key)]+[dict(name=k,path='raw/fixture') for k in [key+'.png','focus.png','fold.png','assets-cold.json','assets-reload.json','axe-initial.json','axe-theme.json','axe-learn.json']]
  specs.append(dict(title=key,tests=[dict(projectName=r['engine'],expectedStatus='passed',results=[dict(status='passed',attachments=att)])]))
 def fixture(label,ok):
  (d/'results.json').write_text(json.dumps(dict(specs=specs)))
  run([here/'collect.py',d,'synthetic'],src,ok)
  (src/'review').rename(d/label)
 fixture('complete',True)
 specs[0]['tests'][0]['projectName']='incorrect'
 fixture('wrong-engine',False)
 specs.pop(0)
 fixture('missing',False)
print('SINTÉTICO · alineación +14, píxel cambiado, inventario completo, motor falso y ausencia detectados')
