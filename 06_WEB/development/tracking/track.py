"""TRACK-001 y TRACK-002. Linux, Python 3.10+, sin paquetes externos."""
import json, os, fcntl, subprocess
from zipfile import ZipInfo
import csv, io, re, sys, hashlib
from pathlib import Path
from datetime import date
from zipfile import ZipFile
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
book = root/'TGCV-WEB-TRACK-001.xlsx'
history, status = (root/f'WP-{k}.csv' for k in ('HISTORY','STATUS'))
names = [f'xl/worksheets/sheet{i}.xml' for i in range(1,4)]
rel = 'xl/worksheets/_rels/sheet3.xml.rels'
ns = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
rid = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
ET.register_namespace('',ns[1:-1])
ET.register_namespace('r',rid)
fields = 'fecha wp anterior estado decision nota referencia aceptacion cierre integracion siguiente bloqueo pendiente'.split()

def require(ok, msg):
    if not ok:
        raise SystemExit(msg)

def encode(rows):
    buf = io.StringIO()
    csv.writer(buf,lineterminator='\n').writerows(rows)
    return buf.getvalue().encode()

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        header,*rows = csv.reader(f,strict=True)
    require(header==fields and rows and all(len(r)==13 for r in rows), 'Esquema incorrecto')
    return rows

def serial(day):
    return (date.fromisoformat(day)-date(1899,12,30)).days if day else ''

def generate(rows, template=None):
    require(hashlib.sha256(encode([fields]+rows[:15])).hexdigest() ==
            '02b39b566479a2bd2813be0aff565d1711c5751b3622a7be42011bb1cab7c3a6','Base histórica alterada')
    with ZipFile(io.BytesIO(template) if template else book) as z:
        data = {n:z.read(n) for n in z.namelist()}
    sheets = [ET.fromstring(data[n]) for n in names]
    strings = [''.join(t.itertext()) for t in ET.fromstring(data['xl/sharedStrings.xml'])]
    d,s,h = [{c.get('r'):c for c in sheet.iter(ns+'c')} for sheet in sheets]
    def get(tab,key):
        c=tab[key]
        v=c.findtext(ns+'v','')
        return strings[int(v)] if c.get('t')=='s' else c.findtext(ns+'is/'+ns+'t',v)
    def put(tab,key,v):
        c=tab[key]
        formula=c.find(ns+'f') is not None
        for child in list(c):
            if child.tag!=ns+'f':
                c.remove(child)
        c.attrib.pop('t',None)
        if isinstance(v,str) and v and not formula:
            c.set('t','inlineStr')
            ET.SubElement(ET.SubElement(c,ns+'is'),ns+'t').text=v
        elif formula or v!='':
            if isinstance(v,str) and v:
                c.set('t','str')
            ET.SubElement(c,ns+'v').text=str(v)
    states=[get(d,f'E{i}') for i in range(6,13)]
    ids={get(s,f'A{i}'):str(i) for i in range(4,55) if get(s,f'U{i}')=='WP'}
    require(len(ids)==46 and len(set(states))==7,'Catálogo incorrecto')
    formulas=[(c.get('r'),c.findtext(ns+'f')) for sheet in sheets
              for c in sheet.iter(ns+'c') if c.find(ns+'f') is not None]
    require(hashlib.sha256(repr(formulas).encode()).hexdigest() ==
            '5a342b0b0f7bf03c51e77958f9fb0f0d6dfb8e649b994d110ce0d7ba0a07dcc3','Fórmulas alteradas')
    require(hashlib.sha256(repr(list(ids)).encode()).hexdigest() ==
            '31776dc2c52521f9ad4f3f2515dcd29c0f808113107e102b8221b38c38358b83','IDs alterados')
    # Restablecer las filas variables antes de reproducir el histórico completo.
    for line in list(sheets[2].iter(ns+'row'))[18:]:
        line.set('ht','28')
        for c in list(line):
            del h[c.get('r')]
            line.remove(c)
        key='A'+line.get('r')
        h[key]=ET.SubElement(line,ns+'c',r=key,s='16')
    # Las fechas de cierre se derivan de los eventos. No arrastrar al corte
    # inicial fechas de paquetes que solo figuran en revisiones posteriores.
    for i in ids.values():
        put(s, 'O'+i, '')
    initial=rows[12][6]
    current={wp:[states[0],'','','','Revisar dependencias y solicitar autorización.','','','','Catálogo',initial] for wp in ids}
    seen=set()
    links=sheets[2].find(ns+'hyperlinks')
    relations=ET.fromstring(data[rel])
    links.clear()
    relations.clear()
    require(len(rows)<=200,'Ampliar plantilla antes de continuar. No borrar eventos.')
    for j,row in enumerate(rows):
        day,wp,old,new,decision,note,url,acc,close,integration,*tasks=row
        require(not any(re.search(r"TGCV-(?:Evidence|Exchange)|https?://",v,re.I) for i,v in enumerate(row) if i!=6),"Referencia no pública o URL fuera de referencia")
        key=(wp,decision.strip().casefold())
        require(key not in seen and decision and re.fullmatch(
            r'https://github\.com/jcarmonabastida-pixel/TGCV/(?:commit|blob|tree)/[a-f0-9]{40}(?:/\S+)?',url),f'Duplicado o referencia inválida {wp}')
        seen.add(key)
        if j>=15:
            require(wp in ids and date.fromisoformat(day).isoformat()==day and decision.strip() and note.strip() and all(len(v)<=32767 and not re.search(r'[\x00-\x08\x0b-\x1f]',v) and not v.lstrip().startswith(('=','+','-','@')) for v in row),'Evento incompleto o inseguro')
        for k in ([p for p in ids if p.startswith('PT0.')] if j==0 else [wp] if wp in ids else []):
            prior=current[k]
            if j>=15:
                require(old==prior[0] and day>=max(prior[7],'2026-12-12') and
                        (new!=old or row[7:]!=prior[1:7]),'Transición incoherente '+k)
            require(new in states and (bool(acc)==(new==states[5])) and (not close or acc),'Revisar aceptación '+k)
            current[k]=[new,acc,close,integration,*tasks,day,decision,url]
            if acc and not prior[1]:
                put(s,'O'+ids[k],serial(day))
            if not acc:
                put(s,'O'+ids[k],'')
        n=str(j+4)
        line=sheets[2].find(f".//{ns}row[@r='{n}']")
        line.set('ht','48')
        for col,val in zip('ABCDEFG',[serial(day),*row[1:6],'Abrir en GitHub']):
            if col+n not in h:
                h[col+n]=ET.SubElement(line,ns+'c',r=col+n,s='17' if col=='G' else '3')
            put(h,col+n,val)
        ref='rId'+str(j+1)
        ET.SubElement(links,ns+'hyperlink',{'ref':'G'+n,'{'+rid+'}id':ref})
        ET.SubElement(relations,relations.tag[:-1],Id=ref,Type=rid+'/hyperlink',Target=url,TargetMode='External')
    data[rel]=ET.tostring(relations)
    put(h,'A2','Registro generado desde WP-HISTORY.csv. Las fechas vacías no constan en la fuente.')
    put(s,'A2','Actualizar mediante WP-HISTORY.csv. Usa + para abrir subtareas. Filtra Tipo por WP antes de sumar horas.')
    put(d,'A2','EXEC-001 v0.2   /   Base fbba9b2   /   Último registro fechado   '+max(r[0] for r in rows))
    output=[['wp','fase','nombre','estado',*fields[7:],'fecha_registro','decision','referencia']]
    active=[]
    for wp,i in ids.items():
        v=current[wp]
        output.append([wp,get(s,'B'+i),get(s,'C'+i),*v])
        for col,value in zip('FGHI',[v[0],*v[4:7]]):
            put(s,col+i,value)
        show=v[0] not in (states[0],states[5]) or any(v[5:7])
        put(s,'V'+i,int(i) if show else '')
        if show:
            active.append(i)
    for i in range(26,72):
        src=active[i-26] if i-26<len(active) else ''
        put(d,'J'+str(i),int(src) if src else '')
        for dest,col in zip('ABCEGH','ADFGHI'):
            put(d,dest+str(i),get(s,col+src) if src else '')
    counts=[sum(v[0]==state for v in current.values()) for state in states]
    ratios=[]
    for n,count in enumerate(counts,6):
        put(d,f'I{n}',count)
        if n<12:
            group=[r for r in output[1:] if r[1]==get(d,f'A{n}')]
            done=sum(r[3]==states[5] for r in group)
            ratios.append(done/len(group))
            for col,val in zip('BCD',[len(group),done,ratios[-1]]):
                put(d,col+str(n),val)
    for col,val in zip('ABCDEFGHI',[46,counts[5],counts[5]/46,*counts[2:5],*counts[:2],counts[6]]):
        put(d,col+'4',val)
    put(d,'D12',46-sum(counts))
    for n,vals in enumerate([ratios,counts],1):
        path=f'xl/charts/chart{n}.xml'
        it=iter(vals)
        data[path],qty=re.subn(rb'(<c:pt idx="\d+"><c:v>)[0-9.e+-]+(</c:v>)',
            lambda m:m[1]+str(next(it)).encode()+m[2],data[path])
        require(qty==len(vals),'Gráfico incompatible')
    for path,sheet in zip(names,sheets):
        data[path]=ET.tostring(sheet,encoding='utf-8')


    catalog=[]
    for wp,i in ids.items():
        item=dict(zip('wp fase nombre linea responsable dependencias inicioPrevisto finPrevisto inicioReal finReal humanoBase humanoReal agenteBase agenteReal'.split(),
                      [get(s,c+i) for c in 'ABCDEJKLMNPQRS']))
        catalog.append(item)
    return encode(output),data,catalog,states


view=root/'TRACK-VIEW.json'
journal=root/'.track.pending'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def dump(obj):
    return (json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()

def workbook(parts):
    buf=io.BytesIO()
    with ZipFile(buf,'w') as z:
        for name,value in parts.items():
            z.writestr(ZipInfo(name,(2026,12,12,16,45,26)),value,compress_type=8)
    return buf.getvalue()

# Solo vocabulario revisado. Los textos nuevos quedan fuera por defecto.
vocab=[
    ('','Global','Sí','Con reservas'),
    ('','F0','Revisión','WP'),
    ('','Pendiente de autorización','Documental integrada','Integrada','No integrada')
]
summaries=[
    'Aceptación conjunta de los siete WP de F0. Fin individual desconocido.',
    'Diagnóstico aceptado y adopción del plan.',
    'Lanzamiento de tres líneas. Autorización parcial para L3.',
    'Desarrollo local completado. Primera QA autorizada.',
    'QA satisfactoria. Revisión final autorizada.',
    'Revisión superada. Integración y sucesores sin autorizar.',
    'Transferencia para revisión independiente.',
    'Integración documental con reservas. Sin revisión científica exhaustiva.',
    'Solo primer intento local. Se conserva la estimación base.',
    'Solo localización documental. Auditoría y cierre excluidos.',
    'Expediente en revisión. Ejecución parcial.',
    'Estimaciones restantes del plan. F0 a cero por cierre.',
    '46 WP. Cinco subtareas fuera del recuento.',
    'Líneas propuestas y tres frentes iniciales.',
    'Corte documental inicial.'
]

def products(rows, template=None):
    baseline=generate(rows[:15],template)[1]
    require(sha(b''.join(baseline.values()))=='62eeeb50fe599eedfca70c8b73a867c8c5a97eb89a7bc025ba8fc48cd43d03a3',
            'La plantilla no reproduce la base')
    csvdata,parts,catalog,states=generate(rows,template)
    require(sha(dump([catalog,states]))=='ef037c78d9390f5aa18e4ae00bdf999022baaff2146f8c4f8ca732a07f6da825','Catálogo sin revisar')
    files={history:encode([fields]+rows),status:csvdata,book:workbook(parts)}
    events=[]
    for i,r in enumerate(rows):
        e=dict(zip(fields[:4],r))
        for key,value,allowed in zip(fields[7:10],r[7:10],vocab):
            e[key]=value if value in allowed else ('Registrada' if key=='aceptacion' else 'Sin detalle público')
        e.update(resumen=summaries[i] if i<15 else '',
                 bloqueo=bool(r[11]),pendiente=bool(r[12]),accion=bool(r[10]))
        events.append(e)
    files[view]=dump(dict(version=1,generado=max(r[0] for r in rows),
                          sha256=dict(sorted((p.name,sha(b)) for p,b in files.items())),
                          catalogo=catalog,estados=states,eventos=events))
    return files

def write(path,data):
    temp=path.with_name('.'+path.name+'.tmp')
    with temp.open('wb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    temp.replace(path)
    os.fsync(lock)

def recover():
    if journal.exists():
        with ZipFile(journal) as z:
            require(z.testzip() is None,'Diario dañado')
            for p in (history,status,book,view):
                if p.name in z.namelist():
                    write(p,z.read(p.name))
                else:
                    p.unlink(missing_ok=True)
        journal.unlink()
        os.fsync(lock)

def commit(files):
    backup=io.BytesIO()
    with ZipFile(backup,'w') as z:
        for p in files:
            if p.exists():
                z.writestr(p.name,p.read_bytes())
    write(journal,backup.getvalue())
    for p,b in files.items():
        write(p,b)
    require(all(p.read_bytes()==b for p,b in files.items()),'Verificación fallida')
    journal.unlink()
    os.fsync(lock)

def main():
    global lock
    args=sys.argv[1:]
    require(args in (['check'],['build']) or len(args)==3 and args[0]=='apply','check | build | apply lote.csv SHA256_HISTORICO')
    lock=os.open(root,os.O_RDONLY)
    fcntl.flock(lock,fcntl.LOCK_EX)
    recover()
    if subprocess.run(['git','rev-parse','--git-dir'],cwd=root,capture_output=True).returncode==0:
        prefix=subprocess.check_output(['git','show','HEAD:./WP-HISTORY.csv'],cwd=root)
        require(history.read_bytes().startswith(prefix),'Prefijo de HEAD alterado')
    rows=read(history)
    files=products(rows)
    require(files[history]==history.read_bytes(),'Histórico no canónico')
    if args[0]=='build':
        commit(files)
    else:
        require(all(p.read_bytes()==v for p,v in files.items()),'Productos incoherentes')
        if args[0]=='apply':
            require(sha(files[history])==args[2],'Lote obsoleto')
            rows+=read(Path(args[1]))
            commit(products(rows))
    print('OK · 46 WP ·',len(rows),'registros')

if __name__=='__main__':
    main()
