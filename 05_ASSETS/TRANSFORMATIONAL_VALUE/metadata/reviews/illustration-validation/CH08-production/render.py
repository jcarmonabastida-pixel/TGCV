from pathlib import Path
import ctypes as C, os, xml.etree.ElementTree as ET, math, json, hashlib
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).parent
os.environ['FONTCONFIG_FILE']=str(root/'fonts.conf')
R=C.CDLL('librsvg-2.so.2'); cairo=C.CDLL('libcairo.so.2'); g=C.CDLL('libgobject-2.0.so.0')
P=C.c_void_p
class Rect(C.Structure):_fields_=[('x',C.c_double),('y',C.c_double),('width',C.c_double),('height',C.c_double)]
def sig(lib,n,restype,*argtypes):
 f=getattr(lib,n);f.argtypes=list(argtypes);f.restype=restype;return f
new=sig(R,'rsvg_handle_new_from_file',P,C.c_char_p,C.POINTER(P))
render=sig(R,'rsvg_handle_render_document',C.c_int,P,P,C.POINTER(Rect),C.POINTER(P))
surface=sig(cairo,'cairo_image_surface_create',P,C.c_int,C.c_int,C.c_int)
ctx=sig(cairo,'cairo_create',P,P)
write=sig(cairo,'cairo_surface_write_to_png',C.c_int,P,C.c_char_p)
cairo_destroy=sig(cairo,'cairo_destroy',None,P);surf_destroy=sig(cairo,'cairo_surface_destroy',None,P);unref=sig(g,'g_object_unref',None,P)
entries=[]
def hash(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for p in sorted((root/'svg').glob('*.svg')):
 e=ET.parse(p).getroot(); w,h=int(e.attrib['width']),int(e.attrib['height'])
 width=1440;height=math.ceil(h*1440/w)
 err=P();handle=new(os.fsencode(p),C.byref(err))
 if not handle:raise RuntimeError(('load error',p.name,err))
 surf=surface(0,width,height);cr=ctx(surf);rect=Rect(0,0,width,height)
 assert render(handle,cr,C.byref(rect),C.byref(err)),('render failed',p.name)
 out=root/'png'/(p.stem+'.png')
 assert write(surf,os.fsencode(out))==0
 cairo_destroy(cr);surf_destroy(surf);unref(handle)
 with Image.open(out) as im:assert im.size==(width,height)
 entries.append({'file':p.name,'svg_sha256':hash(p),'png':out.name,'png_sha256':hash(out),'size':[width,height]})
m=json.loads((root/'metadata.json').read_text())
for fig in m:
 es=Image.open(root/'png'/f"{fig['id']}-{fig['slug']}.es.png").convert('RGB')
 en=Image.open(root/'png'/f"{fig['id']}-{fig['slug']}.en.png").convert('RGB')
 sheet=Image.new('RGB',(es.width+en.width+60,max(es.height,en.height)+82),'white');d=ImageDraw.Draw(sheet);font=ImageFont.truetype(str(root/'fonts'/'IBMPlexSans-SemiBold.ttf'),27)
 d.text((24,16),f"Figura {fig['fig']} · ES",font=font,fill='#176B78');d.text((es.width+40,16),f"Figure {fig['fig']} · EN",font=font,fill='#176B78')
 sheet.paste(es,(20,70));sheet.paste(en,(es.width+40,70));sheet.save(root/'sheets'/f"{fig['id']}-pair.png")
(root/'render-manifest.json').write_text(json.dumps(entries,indent=2,ensure_ascii=False)+'\n')
print(f"{len(entries)} rendered; {len(m)} sheets")
