"""Contraste privado. ZIP de revisión QA-002, historial --list, [directorio de capturas L1]."""
import ast,collections,hashlib,io,json,re,sys,zipfile,csv
from pathlib import Path
from PIL import Image,ImageChops,ImageStat
def check(ok,why):
 if not ok: raise SystemExit('STOP '+str(why))
def compare(ref,new,dest,fold):
 check(ref.width==new.width,'anchura')
 # Estimar traslación en el tramo del hero sin alterar las capturas.
 a,b=[i.resize((64,i.height)) for i in (ref,new)]
 band=a.crop((0,160,64,440))
 def cost(d):
  return sum(ImageStat.Stat(ImageChops.difference(band,b.crop((0,160+d,64,440+d)))).sum)
 delta=min(range(-120,121),key=lambda d:(cost(d),abs(d)))
 first=ImageChops.difference(ref.crop((0,0,ref.width,min(fold,ref.height,new.height))),new.crop((0,0,new.width,min(fold,ref.height,new.height))))
 first.save(str(dest)+'-origin.png')
 y0=max(0,-delta);y1=max(0,delta);height=min(ref.height-y0,new.height-y1)
 diff=ImageChops.difference(ref.crop((0,y0,ref.width,y0+height)),new.crop((0,y1,new.width,y1+height)))
 diff.save(str(dest)+'-aligned.png')
 return dict(deltaY=delta,deltaHeight=new.height-ref.height,alignedBounds=diff.getbbox(),originBounds=first.getbbox(),decision='REVISIÓN HUMANA')
def main():
 z=Path(sys.argv[1])
 check(hashlib.sha256(z.read_bytes()).hexdigest()=='505b95216bb314a8a588e7333060b6b2275a8f4e566fa80141e789acf96656af','QA-002')
 with zipfile.ZipFile(z) as f:
  check(f.testzip() is None,'CRC')
  cases=[l.split('\t',4) for s in ['e2e','a11y'] for l in f.read(s+'-cases.tsv').decode().splitlines()]
  check(collections.Counter(x[3] for x in cases)=={'passed':477,'skipped':54},'resultados')
  check(all('description' in x[4] for x in cases if x[3]=='skipped'),'motivos')
  def key(x):
   return tuple(x[:4])+tuple(a.get('description','') for a in ast.literal_eval(x[4]) if a.get('type')=='skip')
  if len(sys.argv)>4:
   folder=Path(sys.argv[4])
   newcases=[l.split('\t',4) for s in ['e2e','a11y'] for l in (folder/(s+'-cases.tsv')).read_text().splitlines()]
   check(collections.Counter(map(key,newcases))==collections.Counter(map(key,cases)),'variación de casos, estado o motivo')
   check(collections.Counter((folder/'a11y-axe.tsv').read_text().splitlines())==collections.Counter(f.read('a11y-axe.tsv').decode().splitlines()),'variación de axe')
  listed=[(x.split(']')[0].strip()[1:],x.split(' › ')[1].split(':')[0],x.split(' › ')[-1]) for x in Path(sys.argv[2]).read_text().splitlines() if ' › ' in x]
  check(collections.Counter(listed)==collections.Counter(tuple(x[:3]) for x in cases),'casos')
  axe=f.read('a11y-axe.tsv').decode().splitlines()
  check(len(axe)==51 and all(x.split('\t')[2]=='passes' for x in axe),'axe')
  with open('history.csv','x') as out:
   writer=csv.writer(out,lineterminator='\n')
   writer.writerow(['project','suite','title','QA002','reason','link'])
   for row in cases:
    p,n,t,status,data=row
    writer.writerow([p,n,t,status,' '.join(key(row)[4:]),'AX' if n.startswith('a11y/') else 'R' if 'responsive' in n else 'K' if 'navigation' in n else 'H'])
  print('QA-002: 531 identificadores, 477 passed, 54 skipped motivados, 51 axe')
  targets=[r for r in csv.DictReader(open(Path(__file__).with_name('matrix.csv'))) if r['kind']=='core' and r['site']!='SL']
  refs={}
  if len(sys.argv)>3:Path('diff').mkdir()
  for r in targets:
   n=r['engine']+'-'+r['device']+'-e2e-home-'+r['lang']+'.png'
   data=f.read(n)
   refs[n]=hashlib.sha256(data).hexdigest()
   ref=Image.open(io.BytesIO(data)).convert('RGB')
   check(ref.width==int(r['width']),n)
   if len(sys.argv)>3:
    p=Path(sys.argv[3])/(r['id']+'.png')
    new=Image.open(p).convert('RGB')
    print(r['id'],compare(ref,new,Path('diff')/r['id'],int(r['height'])))
  check(len(refs)==18,'referencias')
  print('Referencias',len(refs),'pares previstos',len(targets))
  check(refs==json.loads(Path(__file__).with_name('refs.json').read_text()),'huellas PNG')
if __name__=='__main__':main()
