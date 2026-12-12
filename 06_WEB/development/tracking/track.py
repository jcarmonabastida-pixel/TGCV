"""TRACK-001. Python 3.10+, sin paquetes externos."""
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

def generate(rows):
    require(hashlib.sha256(encode([fields]+rows[:15])).hexdigest() ==
            '3d58822806e0c375c8352e99998f8260baacb23391013cf6e2a6e02581b7ba24','Base histórica alterada')
    with ZipFile(book) as z:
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
        key=(wp,decision,old,new)
        require(key not in seen and decision and re.fullmatch(
            r'https://github\.com/jcarmonabastida-pixel/TGCV(?:-Exchange|-Evidence)?/(?:commit|blob|tree)/[a-f0-9]{40}(?:/\S+)?',url),f'Duplicado o referencia inválida {wp}')
        seen.add(key)
        if j>=15:
            require(wp in ids and day and note and all(not v.lstrip().startswith(('=','+','-','@')) for v in row),'Evento incompleto o inseguro')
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
    return encode(output),data

def main():
    args=sys.argv[1:]
    require(args in (['check'],['build']) or len(args)==2 and args[0]=='apply','check | build | apply lote.csv')
    rows=read(history)
    csvdata,parts=generate(rows)
    if args[0]!='build':
        with ZipFile(book) as z:
            require(status.read_bytes()==csvdata and all(z.read(k)==v for k,v in parts.items()),'CSV y libro incoherentes')
        if args[0]=='check':
            print('OK · 46 WP ·',len(rows),'registros')
            return
        rows+=read(Path(args[1]))
        csvdata,parts=generate(rows)
    temp=book.with_suffix('.tmp')
    with ZipFile(temp,'w',compression=8) as z:
        for name,value in parts.items():
            z.writestr(name,value)
    with ZipFile(temp) as z:
        require(z.testzip() is None,'ZIP incorrecto')
    for path,value in [(history,encode([fields]+rows)),(status,csvdata)]:
        tmp=path.with_suffix('.tmp')
        tmp.write_bytes(value)
        tmp.replace(path)
    temp.replace(book)

if __name__=='__main__':
    main()
