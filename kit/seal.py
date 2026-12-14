import os,hashlib,zipfile,json,sys,stat
from pathlib import Path
from admit import check
limit=480*1024**2
required='gate coordinator candidate identity node build browsers sandbox probe contracts suite lab perf cleanup'.split()
core={'identity.log','probe.log','unit.json','list.json','suite.json','review.log','A11.txt','timings.jsonl','html/index.html'}
def safe(n):
 check(n and '\\' not in n and ':' not in n and all(s not in ('','.','..') for s in n.split('/')) and n.isprintable(), 'unsafe path')
def digest(data):return hashlib.sha256(data).hexdigest()
def seal(root,out,meta):
 files={}
 check(root.is_dir() and not root.is_symlink(),'root')
 total=0
 for p in sorted(root.rglob('*')):
  check(not p.is_symlink(),'link')
  if p.is_dir():continue
  n=p.relative_to(root).as_posix()
  safe(n)
  check(p.is_file() and p.stat().st_nlink==1 and n!='manifest.json','file')
  if n.startswith('results/'):continue # HTML includes failure attachments
  check(n.startswith('html/') or ('/' not in n and p.suffix in ('.log','.json','.jsonl','.png','.txt')),'unexpected evidence')
  total+=p.stat().st_size
  if total>limit-2**20 or len(files)>=2000:
   files={};meta['overflow']=True;break
  files[n]=p
 meta['complete']=all(meta['phases'].get(k)=='success' for k in required) and core<=files.keys() and all(files[k].stat().st_size for k in core)
 meta['files']={}
 with zipfile.ZipFile(out,'x') as z:
  for n,p in files.items():
   data=p.read_bytes()
   z.writestr(n,data)
   meta['files'][n]=[len(data),digest(data)]
  z.writestr('manifest.json',json.dumps(meta,sort_keys=True))
 check(out.stat().st_size<=limit,'size')
 return meta['complete']
def verify(path):
 check(path.stat().st_size<=limit,'budget')
 with zipfile.ZipFile(path) as z:
  names=z.namelist()
  check(len(set(names))==len(names)<=2001 and sum(i.file_size for i in z.infolist())<=limit,'duplicates or size')
  for i in z.infolist():
   safe(i.filename)
   check(i.compress_type==0 and not stat.S_ISLNK(i.external_attr>>16),'format')
  m=json.loads(z.read('manifest.json'))
  check(set(names)==set(m['files'])|{'manifest.json'},'inventory')
  for n,v in m['files'].items():
   data=z.read(n); check(v==[len(data),digest(data)],'digest')
  check(m['complete'] and core<=m['files'].keys() and all(m['phases'][k]=='success' for k in required),'incomplete')
  print(json.dumps({k:v for k,v in m.items() if k!='files'}))
if __name__=='__main__':
 if len(sys.argv)==2:verify(Path(sys.argv[1]))
 else:
  m={k:os.environ[k] for k in ['GITHUB_RUN_ID','GITHUB_RUN_ATTEMPT','GITHUB_SHA','EXPECTED','GITHUB_REF']}
  m['phases']={k:v['outcome'] for k,v in json.loads(os.environ['PHASES']).items()}
  path=Path('payload.zip')
  seal(Path(os.environ['QA_OUT']),path,m)
  with open(os.environ["GITHUB_OUTPUT"],"a") as f:print("ready=yes",file=f)
  verify(path)
