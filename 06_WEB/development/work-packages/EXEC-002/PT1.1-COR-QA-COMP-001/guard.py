"""Verifica un checkout y su exportación sin escribir en el repositorio."""
from pathlib import Path
import subprocess as sp,sys,hashlib
C='522d3af1e8c9125b08ddc3c313da104468210265'
B='f8373034baff83ec0c7c5e08d9e7a20a36ab940b'
def git(*args):
 return sp.check_output(['git','-C',sys.argv[1],*args])
def check(cond,label):
 if not cond: raise SystemExit('STOP '+str(label))
check(git('rev-parse','HEAD','HEAD^','HEAD^{tree}').decode().splitlines()==[C,B,'75e1191778dbb99468c06eae18aa4ee7ef29bbb9'],'commit')
check(not git('status','--porcelain','--untracked-files=all'),'checkout')
check(not git('diff','--name-only',B,C,'--','web/tests','web/playwright.config.ts','web/package.json','web/package-lock.json','.github'),'contrato')
web=Path(__file__).resolve().parent.parent/'web'
check(not web.is_relative_to(Path(sys.argv[1]).resolve()),'aislamiento')
files=set()
for line in git('ls-tree','-rz','HEAD','web').split(b'\0')[:-1]:
 meta,path=line.decode().split('\t',1)
 mode,kind,oid=meta.split()
 p=web.parent/path
 check(kind=='blob' and mode in ('100644','100755') and not p.is_symlink() and p.resolve().is_relative_to(web),path)
 data=p.read_bytes()
 check(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==oid,path)
 check(bool(p.stat().st_mode&0o111)==(mode=='100755'),path)
 files.add(p)
for p in web.rglob('*'):
 if p.relative_to(web).parts[0] in ('dist','.astro','node_modules','playwright-report','test-results'):continue
 check(not p.is_symlink() and (p.is_dir() or p in files),p)
print('Git + exportación OK',C,len(files),'blobs')
