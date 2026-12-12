"""Ejecutar desde tracking. Todas las respuestas de red son locales."""
import json,sys,shutil,tempfile,math
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path.cwd()))
import track as t

out=Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
base=json.loads(t.view.read_bytes())
rows=t.read(t.history)
last=next(r for r in reversed(rows) if r[1]=='PT1.1')
with t.status.open(encoding='utf-8-sig') as source:
    status=list(t.csv.DictReader(source))
states=t.json.loads(t.view.read_bytes())['estados']
counts=[sum(w['estado']==state for w in status) for state in states]
groups=[[w for w in status if w['fase']=='F'+str(i)] for i in range(6)]
accepted=[sum(w['estado']==states[5] for w in group) for group in groups]
e=last.copy()
e[2]=e[3]
e[4]='TEST'
e[9]='Integrada' if last[9]!='Integrada' else 'Documental integrada'
products=t.products(rows+[e])
new=json.loads(products[t.view])
rev='a'
calls=[]
def route(r):
    url=r.request.url
    assert r.request.method=='GET' and 'authorization' not in r.request.headers
    headers={'access-control-allow-origin':'*','access-control-expose-headers':'ETag, Retry-After','etag':'"test"'}
    if url.startswith('https://localhost/'):
        return r.fulfill(path=Path('viewer')/url.split('/')[-1])
    if url.startswith('https://api.github.com/'):
        calls.append(url)
        if rev=='limit':return r.fulfill(status=429,headers={**headers,'retry-after':'3600'})
        if rev=='same':return r.fulfill(status=304,headers=headers)
        return r.fulfill(json=[{'sha':rev*40}],headers=headers)
    assert 'raw.githubusercontent.com' in url
    if url.endswith('.xlsx'):
        assert 'b'*40 in url
        return r.fulfill(body=products[t.book] if rev=='b' else b'corrupt',headers=headers)
    assert rev*40 in url
    return r.fulfill(json=base if rev=='a' else new if rev=='b' else dict(new,catalogo=[]),headers=headers)

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
    print(browser.version)
    ctx=browser.new_context()
    ctx.route('**/*',route)
    p=ctx.new_page()
    errors=[]
    p.on('pageerror',lambda err:errors.append(str(err)))
    p.clock.install()
    p.goto('https://localhost/index.html')
    p.wait_for_selector('.grid')
    assert [v.replace('\xa0',' ') for v in p.locator('.grid b').all_text_contents()]==['46',str(counts[5]),format(100*counts[5]/46,'.1f').removesuffix('.0').replace('.',',')+' %',*map(str,counts[2:5]+counts[:2]+counts[6:])]
    series=p.locator('.row span:last-child').all_text_contents()
    assert [v.split(' · ')[0] for v in series]==[f'{n}/{len(g)}' for n,g in zip(accepted,groups)]+list(map(str,counts))
    for size in ['1920x1080','1440x900','1366x768','1024x768','820x1180','768x1024','430x932','390x844','360x800','320x400']:
        w,h=map(int,size.split('x'))
        p.set_viewport_size(dict(width=w,height=h))
        for i in range(3):
            p.locator('nav button').nth(i).click()
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),size
            p.screenshot(path=out/f'{size}-{i}.png')
    p.set_viewport_size(dict(width=1440,height=900))
    with tempfile.TemporaryDirectory() as profile:
        prefs=Path(profile)/'Default'/'Preferences'
        prefs.parent.mkdir()
        level=math.log(2,1.2)
        prefs.write_text(json.dumps({'partition':{'default_zoom_level':{'x':level}},'browser':{'default_zoom_level':level}}))
        zoom=pw.chromium.launch_persistent_context(profile,executable_path=shutil.which('chromium'),
                                                   viewport={'width':1440,'height':900})
        zoom.route('**/*',route)
        page=zoom.pages[0]
        page.goto('https://localhost/index.html')
        page.wait_for_selector('.grid')
        assert page.evaluate('innerWidth===720 && devicePixelRatio===2')
        for i in range(3):
            page.locator('nav button').nth(i).click()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            page.screenshot(path=out/f'zoom-{i}.png')
        zoom.close()
    assert p.locator('details').count()==len(rows)
    p.locator('nav button').nth(1).click()
    assert p.locator('details').count()==46
    assert p.get_attribute('#meta a','href')=='https://github.com/jcarmonabastida-pixel/TGCV/commit/'+'a'*40
    p.select_option('#aceptacion','yes')
    assert p.locator('details').count()==counts[5]
    p.select_option('#line','PT0')
    assert p.locator('details').count()==accepted[0]
    p.click('button[type=reset]')
    p.wait_for_function("document.querySelectorAll('details').length===46")
    p.clock.fast_forward(61000)
    before=len(calls)
    p.click('#refresh')
    p.wait_for_selector('#refresh:enabled')
    p.click('#refresh')
    p.wait_for_selector('#refresh:enabled')
    assert len(calls)==before+1
    p.select_option('#phase','F1')
    p.fill('input','PT1.')
    p.select_option('#sort','Nombre')
    s=p.locator('summary').filter(has_text='PT1.1').first
    s.focus()
    p.keyboard.press('Enter')
    assert p.locator('details[open]').count()==1
    p.evaluate('scrollTo(0,120)')
    y=p.evaluate('scrollY')
    rev='b'
    p.clock.fast_forward(181000)
    p.get_by_text('b'*40,exact=False).wait_for(timeout=4000)
    assert p.locator('details[open] summary:focus').count()==1 and abs(p.evaluate('scrollY')-y)<2
    assert p.input_value('#phase')=='F1' and p.input_value('input')=='PT1.' and p.input_value('#sort')=='Nombre'
    assert e[9] in p.locator('details[open]').inner_text()
    p.screenshot(path=out/'cambio.png')
    with p.expect_download(timeout=4000) as d:p.click('#excel')
    assert d.value.path().read_bytes()==products[t.book]
    rev='c'
    p.click('#excel')
    p.wait_for_selector('text=Descarga cancelada',timeout=4000)
    p.clock.fast_forward(181000)
    p.wait_for_selector('text=Error de sincronización',timeout=4000)
    assert 'b'*40 in p.inner_text('#meta')
    ctx.set_offline(True)
    p.wait_for_selector('text=Sin conexión',timeout=4000)
    rev='same'
    ctx.set_offline(False)
    p.clock.fast_forward(181000)
    p.wait_for_selector('text=Sincronizado',timeout=4000)
    rev='limit'
    p.clock.fast_forward(181000)
    p.wait_for_selector('text=Pausa prolongada',timeout=4000)
    n=len(calls)
    p.clock.fast_forward(600000)
    assert len(calls)==n
    p2=ctx.new_page()
    p2.goto('https://localhost/index.html')
    p2.wait_for_selector('.grid',timeout=4000)
    assert len(calls)==n and 'b'*40 in p2.inner_text('#meta')
    assert not errors,errors
    print('PASS 30 capturas, zoom 200%, teclado, contexto, 180 s, descarga, rechazo, desconexión, 304, cuota, caché compartida')
    browser.close()

def luminance(color):
    values=[int(color[i:i+2],16)/255 for i in (0,2,4)]
    return sum(k*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
               for k,v in zip([.2126,.7152,.0722],values))

for fg,bg in [('142f40','f2f5f6'),('405868','f2f5f6'),('81e5cf','102e40'),
              ('ffffff','102e40'),('006956','f2f5f6'),('076750','ffffff'),
              ('ffffff','006956'),('b04700','f2f5f6')]:
    a,b=sorted([luminance(fg),luminance(bg)])
    ratio=(b+.05)/(a+.05)
    print(fg,bg,round(ratio,2))
    assert ratio>=4.5
