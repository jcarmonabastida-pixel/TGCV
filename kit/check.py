from pathlib import Path
import tempfile,subprocess,json,zipfile,sys,yaml,copy,re
import admit,seal
from admit import check
def reject(label,f,*a):
 try:f(*a)
 except (ValueError,KeyError,subprocess.CalledProcessError):print('STOP OK',label);return
 raise AssertionError(label)
cfg=yaml.load(Path('coordinator.yml').read_text(),Loader=yaml.BaseLoader)
j=cfg['jobs']['browser'];s=j['steps']
check(set(cfg['on'])=={'workflow_dispatch'} and cfg['permissions']=={'contents':'read'} and len(cfg['jobs'])==1,'scope')
check(j['runs-on']=='ubuntu-24.04' and int(j['timeout-minutes'])==120,'host')
budget=sum(int(t['timeout-minutes']) for t in s)
check(budget<=120,'time')
print('step ceilings',budget,'min')
for t in s:
 if 'uses' in t:check(re.fullmatch('actions/(checkout|setup-node|upload-artifact)@[0-9a-f]{40}',t['uses']),'pin')
 if 'checkout@' in t.get('uses',''):check(t['with']['persist-credentials']=='false','credentials')
 if 'run' in t:subprocess.run(['bash','-n','-c',t['run']],check=True)
raw=Path('coordinator.yml').read_text()
for token in ['--no-sandbox','continue-on-error','secrets.','pull_request','self-hosted']:check(token not in raw,token)
for token in ['github.ref_protected','github.run_attempt == 1','--retries=0','--no-new-privs','cleanup','tgcv-chromium-probe.mjs','retention-days: 7']:check(token in raw,token)
print('static checks OK')
rep=json.loads(Path(sys.argv[1]).read_text())
admit.inventory(rep)
reject('list is not a run',admit.inventory,rep,True)
x=rep['suites'].pop()
reject('missing',admit.inventory,rep)
rep['suites'] += [x,x]
reject('duplicate',admit.inventory,rep)
with tempfile.TemporaryDirectory() as d:
 p=Path(d);e=p/'data';e.mkdir()
 (e/'identity.log').write_text('local negative test')
 for k in ['cancelled','failure','skipped']:
  z=p/(k+'.zip');seal.seal(e,z,{'phases':{'suite':k}});reject(k,seal.verify,z)
 with (e/'A11.txt').open('wb') as f:f.truncate(seal.limit+1)
 seal.seal(e,p/'big',{'phases':{}})
 reject('overflow',seal.verify,p/'big')
 (e/'A11.txt').unlink(); (e/'link').symlink_to(e/'identity.log')
 reject('link',seal.seal,e,p/'bad',{})
 with zipfile.ZipFile(p/'path','w') as z:z.writestr('../path','x')
 reject('traversal',seal.verify,p/'path')
 with zipfile.ZipFile(p/'tamper','w') as z:
  z.writestr('x','1');z.writestr('manifest.json',json.dumps({'files':{'x':[1,'bad']}}))
 reject('tamper',seal.verify,p/'tamper')
 cat=p/'cat';cat.write_text('{}')
 reject('catalog',admit.source,cat)
if len(sys.argv)>2:
 r=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()]
 reject('79/80',admit.perf,r[:-1])
 for row in r:row['lcp']=3000
 reject('LCP',admit.perf,r)
