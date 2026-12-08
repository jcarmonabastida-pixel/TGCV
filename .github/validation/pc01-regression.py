import pathlib, tempfile, subprocess, os, sys
source=pathlib.Path(sys.argv[1]).read_text()
assert subprocess.check_output(['git','hash-object',sys.argv[1]],text=True).strip()=='1009ed6f876c3c20e5841fbfc0572041d0dae406'
for case,expected in [('normal',(0,0)),('existing',(1,1)),('disabled',(1,1)),('addfail',(1,0)),('partial',(1,0)),('removefail',(0,1)),('residual',(0,1)),('flagchange',(0,1)),('inventory',(0,1))]:
 with tempfile.TemporaryDirectory() as d:
  p=pathlib.Path(d); (p/'bin').mkdir(); (p/'candidate/web').mkdir(parents=True); chrome=p/'chromium-123/chrome-linux/chrome'; chrome.parent.mkdir(parents=True); chrome.touch(); chrome.chmod(0o755)
  (p/'os-release').write_text('ID=ubuntu\nVERSION_ID=24.04\n'); (p/'flag').write_text('0\n' if case=='disabled' else '1\n'); initial='base (enforce)\n'+('tgcv-playwright-chromium (unconfined)\n' if case=='existing' else ''); (p/'profiles').write_text(initial)
  s=source.replace('/etc/os-release',str(p/'os-release')).replace('/proc/sys/kernel/apparmor_restrict_unprivileged_userns',str(p/'flag')).replace('/sys/kernel/security/apparmor/profiles',str(p/'profiles')); (p/'module').write_text(s)
  (p/'bin/node').write_text('#!/bin/bash\nprintf "%s" "$CHROME"\n'); (p/'bin/sudo').write_text('''#!/bin/bash
shift
if [[ $1 == cat ]]; then exec cat "$2"; fi
[[ $1 == apparmor_parser ]] || exit 99
if [[ $2 == -a ]]; then
 [[ $CASE == addfail ]] && exit 1
 echo 'tgcv-playwright-chromium (unconfined)' >> "$ROOT/profiles"
 [[ $CASE == partial ]] && exit 1
else
 [[ $CASE == removefail ]] && exit 1
 [[ $CASE == residual ]] && exit 0
 sed -i '/^tgcv-playwright-chromium /d' "$ROOT/profiles"
fi
exit 0
''');
  for f in (p/'bin').iterdir(): f.chmod(0o755)
  env=dict(os.environ,PATH=str(p/'bin')+':'+os.environ['PATH'],RUNNER_OS='Linux',GITHUB_ACTIONS='true',RUNNER_TEMP=d,GITHUB_WORKSPACE=d,ROOT=d,CASE=case,CHROME=str(chrome)); state=p/'tgcv-apparmor'
  def run(mode): return subprocess.run(['bash',str(p/'module'),mode,str(state)],env=env).returncode
  a=run('prepare')
  if case=='flagchange': (p/'flag').write_text('0\n')
  if case=='inventory': (p/'profiles').write_text((p/'profiles').read_text()+'other (enforce)\n')
  b=run('cleanup'); assert (a,b)==expected,(case,a,b); assert (state/'prepare').exists()==(a==0); assert (state/'cleanup').exists()==(b==0)
  if b==0 or case=='existing': assert (p/'profiles').read_text()==initial
  print(f'{case}: {a}/{b} PASS')
print('9/9 PASS; 18 invocations')
