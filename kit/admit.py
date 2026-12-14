import json,sys,hashlib,math,re,itertools
from pathlib import Path
from collections import Counter
kit=Path(__file__).resolve().parent
def check(ok,why):
 if not ok: raise ValueError(why)
def inventory(report,executed=False):
 cases={}
 def walk(s,parents):
  for spec in s['specs']:
   for test in spec['tests']:
    project=test['projectName']
    name=' › '.join([f"[{project}]","%s:%d:%d"%(spec['file'],spec['line'],spec['column']),*parents,spec['title']])
    skip=bool(re.search(r'-(desktop)\].* (A04|F(18|19|2[0-6])) —|-(tablet|mobile)\].* F3[34] —',name))
    check(name not in cases,name)
    cases[name]=skip
    if executed:
     res=test['results']
     check(len(res)==1 and res[0]['retry']==0 and res[0]['status']==('skipped' if skip else 'passed'),name)
  for child in s.get('suites',[]):walk(child,parents+[child['title']])
 for s in report['suites']:walk(s,[])
 pinned={x.strip() for x in (kit/'inventory.txt').read_text().splitlines() if x.strip().startswith('[')}
 check(not report.get('errors') and len(cases)==621 and set(cases)==pinned,'inventory missing or changed '+str(list(set(cases)^pinned)[:1]))
 check(sum(cases.values())==54 and sum('playground.spec.ts' in k for k in cases)==72,'skip or Playground')
 for project,n in Counter(k.split(']')[0] for k in cases).items():check(n==69,project)
 check(sum(' › e2e/' in k for k in cases)==531 and sum(' › a11y/' in k for k in cases)==90,'partition')
 print('621 cases, 531 E2E, 90 axe suite, 72 Playground, 54 scoped exclusions', 'results' if executed else 'inventory only')
def source(file):
 data=json.loads(file.read_text())
 check(hashlib.sha256(file.read_bytes()).hexdigest()=='b602c866585ef08c773c4f7636ca3275b20a4a09e192cec83321e2fb15aaba43','catalog')
 rows=data['rows']
 lines=(kit/'reference.txt').read_text().splitlines()[:15]
 check(len(lines)==len(rows)==15,'15 rows')
 for r,line in zip(rows,lines):
  fields=line.split()
  check([r['id']]+([r['lhs'],r['rhs']] if 'lhs' in r else [])==fields[:-5] and [r[k] for k in ['estimate','lower','upper']]==list(map(float,fields[-5:-2])),'reference '+line)
 print('9 profiles, 6 ordered contrasts, 45 magnitudes')
def perf(rows):
 def q(a):return sorted(a)[math.ceil(len(a)*.75)-1]
 check(len(rows)==80,'80 cold loads')
 for width,lang in itertools.product((360,1280),('es','en')):
  g=[r for r in rows if r['lang']==lang and r['width']==width]
  check({(r['control'],r['j']) for r in g}==set(itertools.product([True,False],range(10))),'incomplete pairs')
  for r in g:
   check(r['resources'] and all(i['name'].startswith('http://127.0.0.1:4391/') for i in r['resources']),'external resource')
   check(len(r['timings'])==(0 if r['control'] else 3) and r['lcp']>0 and r['bytes']>0 and all(math.isfinite(x) and x>=0 for x in [r['cls'],r['lcp'],r['bytes'],*r['timings']]),'invalid trace')
  for key,cap,delta in [('lcp',2500,200),('cls',.1,.02),('bytes',math.inf,102400)]:
   b,c=[q([r[key] for r in g if r['control']==v]) for v in (True,False)]
   print(width,lang,key,b,c,c-b,flush=True)
   check(b<=cap and c<=cap and c-b<=delta,'A11 '+key)
  t=q([x for r in g for x in r['timings']]);print('interaction',t)
  check(t<=200,'interaction')
def lab(root):
 lines=(root/'review.log').read_text().splitlines()
 for engine,lang in itertools.product(('chromium','firefox','webkit'),('es','en')):
  prefix=engine+'-'+lang+'-'
  for kind in ['integrity','duplicate','inverted','alternative','interference','d2','s3','structure','invalid','calculator']:
   check(lines.count(prefix+kind+' OBS01 PASS')==1 and (root/(prefix+kind+'.txt')).stat().st_size>0,kind)
  for w in ['320','360','768','1280']:check(lines.count(prefix+w+' OBS02 PASS')==1,w)
  for suffix in ['integrity','s3','alternative','structure','calculator','structure-recovered']+[w+'-'+m for w in ['320','360','768','1280'] for m in ['guide','profile','free']]:
   check((root/(prefix+suffix+'.png')).read_bytes().startswith(bytes.fromhex('89504e470d0a1a0a')),suffix)
 check(len(list(root.glob('*.png')))==108,'screens')
 print('60 recovery sequences, 24 layouts, 108 captures')
if __name__=='__main__':
 op,path=sys.argv[1:]; p=Path(path)
 if op in ['list','suite']:inventory(json.loads(p.read_text()),op=='suite')
 elif op=='source':source(p)
 elif op=='lab':lab(p)
 elif op=='perf':perf([json.loads(s) for s in p.read_text().splitlines()])
 elif op=='unit':
  a=json.loads(p.read_text());check(a['success'] and a['numTotalTests']==a['numPassedTests']==14,'unit')
  check(sorted(r['title'] for t in a['testResults'] for r in t['assertionResults'] if r['status']=='passed')==(kit/'unit.txt').read_text().splitlines(),'unit titles')
  print('14 unit and contract checks OK')
 else:raise SystemExit(2)
