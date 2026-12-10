"""Validate original chapter SVGs and produce paired visual evidence."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
from xml.etree import ElementTree as ET
import cairosvg
from PIL import Image, ImageOps, ImageDraw

root = Path("05_ASSETS/TRANSFORMATIONAL_VALUE")
out = Path("illustration-evidence")
out.mkdir(exist_ok=True)
revision = subprocess.check_output(["git","rev-parse","HEAD"], text=True).strip()
records = []
for number in range(13,46):
    pair = []
    for lang in ("es","en"):
        paths = list((root / "assets/diagrams" / f"TV-DIA-{number:03d}" / "source").glob(f"*.{lang}.svg"))
        if len(paths) != 1:
            raise RuntimeError(f"Expected one SVG: {number} {lang}")
        p = paths[0]
        data = p.read_bytes()
        blob = hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
        expected = subprocess.check_output(["git","rev-parse",f"HEAD:{p.as_posix()}"],text=True).strip()
        if blob != expected:
            raise RuntimeError(f"Git identity mismatch: {p}")
        xml = ET.fromstring(data)
        if xml.tag != "{http://www.w3.org/2000/svg}svg":
            raise RuntimeError(f"Invalid SVG root: {p}")
        png = out / f"6.{number-12:02d}.{lang}.png"
        cairosvg.svg2png(bytestring=data,write_to=str(png),output_width=1440)
        with Image.open(png) as im:
            im.load()
            pair.append(im.convert("RGB"))
            records.append(dict(path=str(p),blob=blob,sha256=hashlib.sha256(data).hexdigest(),png_sha256=hashlib.sha256(png.read_bytes()).hexdigest(),dimensions=im.size,viewBox=xml.get("viewBox"),title=xml.findtext("{http://www.w3.org/2000/svg}title"),description=xml.findtext("{http://www.w3.org/2000/svg}desc")))
    if pair[0].size != pair[1].size:
        raise RuntimeError(f"Pair dimensions differ: {number}")
    w,h=pair[0].size
    sheet=Image.new("RGB",(2*w+30,h+50),"white")
    draw=ImageDraw.Draw(sheet)
    for i,im in enumerate(pair):
        x=i*(w+30)
        draw.text((x+10,10),f"Figure 6.{number-12} | {('ES','EN')[i]}",fill="black")
        sheet.paste(im,(x,40))
    sheet.save(out/f"6.{number-12:02d}.pair.png")
assert len(records)==66
(out/"manifest.json").write_text(json.dumps(dict(revision=revision,records=records,visual_review="pending"),ensure_ascii=False,indent=2))
print(f"PASS: {len(records)} SVGs parsed and rendered; 33 pairs; revision {revision}")
