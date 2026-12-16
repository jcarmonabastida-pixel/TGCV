import pathlib, json, hashlib, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
root=pathlib.Path("06_WEB/development/work-packages/PT3/PT3.5-EDITORIAL-REVIEW-001/NUCLEAR-GRAPHICS-v0.2")
out=pathlib.Path("nuclear-qa");out.mkdir(exist_ok=True)
files=sorted(root.glob("*.svg"))
assert len(files)==32
rows=[]
with sync_playwright() as p:
    browser=p.chromium.launch()
    for f in files:
        source=f.read_text()
        ET.fromstring(source)
        for width in (390,1440):
            page=browser.new_page(viewport={"width":width,"height":1000},device_scale_factor=1)
            page.set_content('<html><body style="margin:0"><main style="max-width:800px;margin:auto">'+source+'</main></body></html>')
            page.add_style_tag(content="svg {display:block;width:100%;height:auto}")
            page.evaluate("document.fonts.ready")
            data=page.evaluate("""() => {const s=document.querySelector('svg'), b=s.viewBox.baseVal; const texts=[...s.querySelectorAll('text')].map(t=>{let r=t.getBBox();return {text:t.textContent,x:r.x,y:r.y,w:r.width,h:r.height}});return {overflow:texts.filter(r=>r.x<-.5||r.y<-.5||r.x+r.w>b.width+.5||r.y+r.h>b.height+.5), overlaps:texts.flatMap((a,i)=>texts.slice(i+1).filter(b=>Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x)>2&&Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y)>2).map(b=>[a.text,b.text])), minRenderedFont:Math.min(...[...s.querySelectorAll('text')].map(t=>parseFloat(getComputedStyle(t).fontSize)*s.getBoundingClientRect().width/b.width)), horizontalOverflow:document.documentElement.scrollWidth>innerWidth}}""")
            page.locator("svg").screenshot(path=str(out/f"{f.stem}-{width}.png"))
            rows.append({"file":f.name,"width":width,"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),**data})
            page.close()
    browser.close()
(out/"report.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2))
assert len(rows)==64
bad=[r for r in rows if r["overflow"] or r["overlaps"] or r["horizontalOverflow"]]
print(f"{len(rows)} renders; {len(bad)} geometry failures")
assert not bad, bad
