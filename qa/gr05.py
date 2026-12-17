import re, csv, hashlib, json, os, pathlib, subprocess, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
root=pathlib.Path('06_WEB/development/work-packages/PT3/PT3.5-EDITORIAL-REVIEW-001/GRAPHIC-CANDIDATE-v0.3')
engine=os.environ['ENGINE']
out=pathlib.Path('gr05-output'); out.mkdir(exist_ok=True)
rows=list(csv.DictReader((root/'MANIFEST.csv').open()))
assert len(rows)==156 and len({r['destino'] for r in rows})==156
assert len({(r['unidad'],r['id']) for r in rows})==39
font=pathlib.Path('qa-font/IBM-Plex-Sans.woff2')
import base64
fontdata=base64.b64encode(font.read_bytes()).decode()
results=[]
with sync_playwright() as p:
 browser=getattr(p,engine).launch()
 page=browser.new_page()
 for r in rows:
  path=pathlib.Path(r['destino']); data=path.read_bytes()
  assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==r['git_blob']
  node=ET.fromstring(data)
  labels=' '.join(''.join(e.itertext()) for e in node.iter() if e.tag.split('}')[-1] in ('text','title','desc'))
  hits=re.findall(r'\b(?:NEXT\d*|U2-NULL|PASS|FAIL|STOP|B\d{3,4}|MC0\d|HS-AC01|V00\d|PT3|LOT0\d|R00\d)\b',labels)
  if hits: print('EDITORIAL_CODE',r['destino'],hits)
  svg=data.decode()
  for width in [320,390,768,1024,1440]:
   page.set_viewport_size({'width':width,'height':1000})
   page.set_content('<style>@font-face{font-family:"IBM Plex Sans";src:url(data:font/woff2;base64,'+fontdata+')}body{margin:0}main{max-width:800px;margin:auto}svg{display:block;width:100%;height:auto}</style><main>'+svg+'</main>')
   page.evaluate('document.fonts.load(\'20px "IBM Plex Sans"\')')
   page.locator('main svg').wait_for(state='visible')
   page.evaluate("() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))")
   m=page.evaluate("""() => {const s=document.querySelector('main svg'),v=s.viewBox.baseVal,ts=[...s.querySelectorAll('text')].filter(t=>t.getComputedTextLength()>0),bs=ts.map(t=>{let b=t.getBBox(),m=t.getScreenCTM(),q=s.getScreenCTM().inverse().multiply(m),p=[new DOMPoint(b.x,b.y),new DOMPoint(b.x+b.width,b.y),new DOMPoint(b.x,b.y+b.height),new DOMPoint(b.x+b.width,b.y+b.height)].map(x=>x.matrixTransform(q));return {x:Math.min(...p.map(x=>x.x)),y:Math.min(...p.map(x=>x.y)),r:Math.max(...p.map(x=>x.x)),b:Math.max(...p.map(x=>x.y)),text:t.textContent}});let issues=[];for(let i=0;i<bs.length;i++){let a=bs[i];if(a.x<v.x-2||a.y<v.y-2||a.r>v.x+v.width+2||a.b>v.y+v.height+2)issues.push(['overflow',a.text]);for(let j=0;j<i;j++){let b=bs[j];if(Math.min(a.r,b.r)-Math.max(a.x,b.x)>2&&Math.min(a.b,b.b)-Math.max(a.y,b.y)>2)issues.push(['overlap',a.text,b.text]);}}if(document.documentElement.scrollWidth>innerWidth)issues.push(['horizontal overflow']);return {issues,fontLoaded:[...document.fonts].some(f=>f.family.includes('IBM Plex Sans')&&f.status==='loaded'),minFont:Math.min(...ts.map(t=>parseFloat(getComputedStyle(t).fontSize)*s.getBoundingClientRect().width/v.width))}}""")
   results.append({'file':r['destino'],'width':width,**m})
   if width in [390,1440]: page.locator('main svg').screenshot(path=str(out/(r['unidad']+'-'+path.stem+'-'+str(width)+'.png')))
 browser.close()
(out/'report.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
bad=[r for r in results if r['issues'] or not r['fontLoaded']]
print(f'{engine}: {len(results)} renders; {len(bad)} geometry/font failures')
for r in bad: print(json.dumps(r,ensure_ascii=False))
assert len(results)==780 and not bad
