#!/usr/bin/env bash
# PT5.1 local private review only. Never publish or copy dist to a hosting service.
set -euo pipefail
SHA="e6eba33070f078b723ba6026bbf300da4fdfa1dc"
BASE="${1:?Provide clean web directory of exact candidate worktree}"
PORT="${2:-4384}"
[[ "$PORT" =~ ^[0-9]+$ ]]
cd "$BASE"
test "$(git rev-parse HEAD)" = "$SHA"
test -z "$(git status --porcelain --untracked-files=no)"
EVIDENCE=$(mktemp -d /tmp/tgcv-pt51-evidence-XXXXXX)
echo "Evidence: $EVIDENCE"
# Base is not a generated preview. Install only if required by the generator.
if ! node --input-type=module -e "import('unified')" >/dev/null 2>&1; then
  npm ci --engine-strict --strict-peer-deps --include=optional
fi
EDITORIAL=$(node -p "require('./scripts/book-sync/admission.json').editorial_commit")
if ! git cat-file -e "$EDITORIAL^{commit}"; then git fetch --no-tags --depth=1 origin "$EDITORIAL"; fi
rc=0
node scripts/book-sync/sync.mjs --stage > "$EVIDENCE/sync.json" || rc=$?
test "$rc" = 1
STAGE=$(node -e '
const r=require(process.argv[1]);
if(r.status!=="STOP" || r.determinism!=="PASS" || r.validation.status!=="PASS" || !r.staging) process.exit(1);
console.log(r.staging);
' "$EVIDENCE/sync.json")
cp "$STAGE/manifest.json" "$EVIDENCE/book-manifest.json"
node scripts/book-sync/preview.mjs "$STAGE" > "$EVIDENCE/preview.json"
PREVIEW=$(node -e '
const r=require(process.argv[1]);
if(r.status!=="PREVIEW_ONLY" || r.head!==process.argv[2] || r.source!==process.argv[2] || !r.root) process.exit(1);
console.log(r.root);
' "$EVIDENCE/preview.json" "$SHA")
cd "$PREVIEW/web"
test "$(git rev-parse HEAD)" = "$SHA"
test "$PREVIEW" != "$(git -C "$BASE" rev-parse --show-toplevel)"
# Only this detached generated preview has its draft flag temporarily changed.
# The guard makes building or serving this derivative without the review flag fail.
python3 - <<'PY'
from pathlib import Path
import re
gate=Path('legal-availability.mjs')
s=gate.read_text()
old="export const legalAvailable = process.argv.includes('dev');"
assert s.count(old)==1, 'Unexpected legal availability contract'
gate.write_text(s.replace(old, "if (process.env.TGCV_PRIVATE_REVIEW !== '1') throw new Error('Private review only; never deploy');\nexport const legalAvailable = true;"))
for lang in ('es','en'):
    base=Path('src/content/docs') / ('en' if lang=='en' else '') / 'library/legal'
    assert sorted(p.stem for p in base.glob('*.md'))==['licensing','privacy','storage','terms']
    notice=('**BORRADOR — revisión privada. No publicar. Datos y aprobación jurídica pendientes.**' if lang=='es' else '**DRAFT — private review. Do not publish. Legal details and approval pending.**')
    for p in sorted(base.glob('*.md')):
        s=p.read_text()
        assert s.startswith('---\n') and s.count('\ndraft: true\n')==1, p
        s=s.replace('\ndraft: true\n','\ndraft: false\n',1)
        end=s.index('\n---\n',4)
        s=s[:end+5]+'\n'+notice+'\n'+s[end+5:]
        p.write_text(s)
PY
# Capture the exact tracked overlay separately, without changing branches.
git diff --binary > "$EVIDENCE/private-overlay.patch"
npm ci --engine-strict --strict-peer-deps --include=optional
TGCV_PRIVATE_REVIEW=1 TGCV_BOOK_PREVIEW=1 npm run build 2>&1 | tee "$EVIDENCE/build.log"
# Mark every HTML as not for indexing; noindex is not a security boundary.
# This preview is local, not a hosted or deployable candidate.
python3 - "$EVIDENCE" "$SHA" "$EDITORIAL" "$PREVIEW" <<'PY'
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote, urljoin
from collections import Counter
import hashlib,json,re,sys
evidence=Path(sys.argv[1]); dist=Path('dist').resolve()
html=sorted(dist.rglob('*.html'))
assert html, 'Empty build'
for path in html:
    s=path.read_text()
    s,n=re.subn(r'<head(?:\s[^>]*)?>',lambda m:m.group(0)+'<meta name="robots" content="noindex,nofollow,noarchive">',s,count=1,flags=re.I)
    assert n==1, path
    path.write_text(s)
(dist/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
required=['/','/en/','/explora/','/en/explore/','/investiga/','/en/investigate/','/aprende/','/en/learn/','/experimenta/','/en/experiment/','/conecta/','/en/connect/','/aprende/lecturas/','/en/learn/readings/']
for prefix in ('','/en'):
    required += [prefix+'/library/'+p+'/' for p in ['foundations','research','guides/demonstrator','guides/contribution','guides/participation-ecosystem','book','book/contents','book/glossary','book/references','book/part-01','book/part-01/synthesis',*[f'book/part-01/ch-0{i}' for i in range(1,7)],'legal/terms','legal/privacy','legal/storage','legal/licensing']]
def resolve(path):
    p=dist/unquote(path).lstrip('/')
    for q in (p,p/'index.html',p.with_suffix('.html') if p.name else p):
        if q.is_file() and q.resolve().is_relative_to(dist): return q.resolve()
    return None
missing=[p for p in required if resolve(p) is None]
assert not missing, missing
assert (dist/'pagefind/pagefind.js').is_file(), 'Pagefind missing'
class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.ids=set(); self.refs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag in ('a','link') and a.get('href'): self.refs.append(a['href'])
        if tag in ('img','script') and a.get('src'): self.refs.append(a['src'])
pages={}
for f in html:
    x=Parser(); x.feed(f.read_text()); pages[f.resolve()]=x
cta_routes={'/explora/':'/experimenta/#demonstrator','/en/explore/':'/en/experiment/#demonstrator'}
for source,dest in cta_routes.items():
    assert dest in pages[resolve(source)].refs, (source,dest)
    url=urlsplit(dest)
    assert url.fragment in pages[resolve(url.path)].ids, dest
print('CTA Explora ES/EN to demonstrator: PASS')
issues=[]; count=0; external=0
for f,x in pages.items():
    route='/'+f.relative_to(dist).as_posix()
    if route.endswith('/index.html'): route=route[:-10]
    for ref in x.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc: external+=1; continue
        target=urlsplit(urljoin(route,ref))
        path=resolve(target.path)
        count+=1
        if not path:
            issues.append({'source':route,'href':ref,'kind':'missing-target'})
        elif target.fragment and path in pages and ':~:text=' not in target.fragment and unquote(target.fragment) not in pages[path].ids:
            issues.append({'source':route,'href':ref,'kind':'missing-anchor'})
# Report rather than conceal gaps. Triage before acceptance; external references not fetched.
audit={'html_pages':len(html),'required_routes':len(required),'required_missing':missing,'local_refs_checked':count,'external_refs_not_fetched':external,'issue_count':len(issues),'issues':issues}
(evidence/'link-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
files=sorted(p for p in dist.rglob('*') if p.is_file())
(evidence/'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(dist).as_posix()+'\n' for p in files))
manifest={'mode':'PRIVATE_REVIEW_ONLY','technical_commit':sys.argv[2],'editorial_commit':sys.argv[3],'preview_worktree':sys.argv[4],'publication_authorized':False,'contact_authorized':False,'legal_drafts':8,'html_pages':len(html),'files':len(files),'local_ref_issues':len(issues),'checksums':'SHA256SUMS','book_manifest':'book-manifest.json','overlay':'private-overlay.patch'}
(evidence/'private-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in audit.items() if k!='issues'},indent=2))
print(json.dumps(manifest,indent=2))
PY
# Record audit findings separately; no package upgrades, no forced fix.
npm audit --json > "$EVIDENCE/npm-audit.json" || true
npm audit --omit=dev --json > "$EVIDENCE/npm-audit-runtime.json" || true
echo "PRIVATE_REVIEW_ONLY — never publish"
echo "Evidence: $EVIDENCE"
echo "Preview: $PREVIEW/web"
echo "URL: http://localhost:$PORT"
TGCV_PRIVATE_REVIEW=1 TGCV_BOOK_PREVIEW=1 TGCV_PLAYWRIGHT_PREVIEW=1 npm run preview -- --host 127.0.0.1 --port "$PORT"
