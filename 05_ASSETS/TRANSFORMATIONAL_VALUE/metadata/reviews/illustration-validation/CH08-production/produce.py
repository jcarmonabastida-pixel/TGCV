from pathlib import Path
import json, math, html, re
from PIL import ImageFont
from functools import lru_cache

ROOT=Path(__file__).parent
META=json.loads((ROOT/'metadata.json').read_text())
W=1100
TEAL="#176B78"; RUST="#9C542F"; INK="#242B31"; GREY="#52616B"; LIGHT="#EAF4F5"; NEUTRAL="#F4F6F7"; WARM="#F7EEE8"; WHITE="#FFFFFF"; LINE="#B7C7CA"
def esc(x):return html.escape(str(x),quote=True)
@lru_cache(None)
def font(size,weight):
    n={400:'Regular',500:'Medium',600:'SemiBold'}[weight]
    return ImageFont.truetype(str(ROOT/'fonts'/f'IBMPlexSans-{n}.ttf'),size)
def measure(s,size,weight):return font(size,weight).getlength(s)
def wrap(s,width,size,weight):
    lines=[]
    for p in s.split('\n'):
        line=''
        for word in p.split():
            test=(line+' '+word).strip()
            if line and measure(test,size,weight)>width:
                lines.append(line);line=word
            else:line=test
        lines.append(line)
    return lines
class SVG:
    def __init__(self,meta,lang,h):
        self.m=meta;self.lang=lang;self.h=h;self.items=[];self.bounds=[]
        self.title(meta['title'][lang])
    def t(self,es,en):return es if self.lang=='es' else en
    def rect(self,x,y,w,h,fill=NEUTRAL,stroke=LINE,rx=12,sw=1.6):
        self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def path(self,d,stroke=GREY,sw=2,dash=False,end=False,start=False):
        self.items.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'+(' stroke-dasharray="7 7"' if dash else '')+(' marker-end="url(#arrow)"' if end else '')+(' marker-start="url(#arrow)"' if start else '')+'/>')
    def circle(self,x,y,r,fill,stroke=fill if False else 'none',sw=2):
        self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def text(self,x,y,s,width=1000,size=23,weight=400,color=INK,anchor='middle',maxlines=10,lineheight=None,bottom=None):
        lh=lineheight or math.ceil(size*1.25)
        lines=wrap(s,width,size,weight)
        if len(lines)>maxlines:raise ValueError((self.m['fig'],self.lang,'too many lines',s,lines,maxlines))
        for i,line in enumerate(lines):
            yy=y+i*lh;mw=measure(line,size,weight)
            l=x-mw/2 if anchor=='middle' else x if anchor=='start' else x-mw
            r=l+mw
            if l<12 or r>W-12 or yy-size<0 or yy+size*.3>self.h:raise ValueError((self.m['fig'],self.lang,'bounds',line,l,r,yy,self.h))
            if bottom and yy+size*.26>bottom:raise ValueError((self.m['fig'],self.lang,'box height',line,yy,bottom))
            self.bounds.append([l,yy-size*.85,r,yy+size*.26,line])
            self.items.append(f'<text x="{x}" y="{yy}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{esc(line)}</text>')
        return y+(len(lines)-1)*lh
    def title(self,s):
        lines=wrap(s,1030,32,600)
        # 2-line titles get a reserved header
        self.top=90 if len(lines)==1 else 126
        self.text(550,42,s,1030,32,600,TEAL,maxlines=2)
        self.path(f'M40 {self.top-18} H1060',LINE,1.5)
    def box(self,x,y,w,h,title,body=None,fill=NEUTRAL,stroke=TEAL,align='middle',ts=26,bs=23):
        self.rect(x,y,w,h,fill,stroke)
        xx=x+w/2 if align=='middle' else x+20
        last=self.text(xx,y+35,title,w-36,ts,600,stroke,align,maxlines=3,bottom=y+h-12)
        if body:self.text(xx,last+bs+9,body,w-36,bs,400,INK,align,maxlines=8,bottom=y+h-10)
    def band(self,y,title,body=None,fill=LIGHT,stroke=TEAL,h=88):
        self.box(40,y,1020,h,title,body,fill,stroke,ts=24,bs=22)
    def note(self,y,s):
        self.text(550,y,s,1020,22,500,RUST,maxlines=3)
    def save(self):
        title=esc(self.m['title'][self.lang]);desc=esc(self.m['alt'][self.lang])
        self.items.insert(0,f'<rect width="{W}" height="{self.h}" fill="white"/>')
        out=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{self.h}" viewBox="0 0 {W} {self.h}" role="img" aria-labelledby="title" aria-describedby="desc" xml:lang="{self.lang}">\n<title id="title">{title}</title>\n<desc id="desc">{desc}</desc>\n<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L8 5 L1 9" fill="none" stroke="{GREY}" stroke-width="1.5"/></marker></defs>\n<g font-family="IBM Plex Sans, Arial, sans-serif">\n'+'\n'.join(self.items)+'\n</g></svg>\n'
        p=ROOT/'svg'/f"{self.m['id']}-{self.m['slug']}.{self.lang}.svg"
        p.write_text(out,encoding='utf-8')
        return p

def f1(m,l):
    s=SVG(m,l,1190);t=s.t;y=125
    s.band(y,t('VALUE · Marco metodológico de referencia','VALUE · Methodological reference framework'),t('Orientar la construcción deliberada de valor','Orient deliberate value construction'),h=90)
    p=y+114
    s.rect(40,p,1020,678,WHITE,TEAL)
    s.text(550,p+36,t('Value Architecture · diseño integrador en evolución','Value Architecture · evolving integrating design'),970,27,600,TEAL,maxlines=2)
    s.box(65,p+67,475,105,t('Propósito','Purpose'),t('Criterios y restricciones','Criteria and constraints'),LIGHT,TEAL,ts=25,bs=22)
    s.box(560,p+67,475,105,t('Oportunidad de valor','Value opportunity'),t('Posibilidad plausible por comprender','Plausible possibility to understand'),LIGHT,TEAL,ts=25,bs=22)
    s.path(f'M540 {p+120} H560 M302 {p+172} V{p+192} H798 V{p+172} M302 {p+192} V{p+214} M798 {p+192} V{p+214}',GREY,1.8)
    s.box(65,p+214,475,146,t('Value Construction Framework (VCF)','Value Construction Framework (VCF)'),t('Proceso operativo: orienta las preguntas y el trabajo','Operational process: guides questions and work'),NEUTRAL,TEAL,ts=24,bs=23)
    s.box(560,p+214,475,146,t('Value System Model (VSM)','Value System Model (VSM)'),t('Un modelo del sistema; comprensión revisable','One system model; understanding open to revision'),NEUTRAL,TEAL,ts=24,bs=23)
    s.path(f'M540 {p+284} H560',GREY,2.4)
    s.text(302,p+390,t('VCF–VSM: preguntas y comprensión revisable','VCF–VSM: questions and revisable understanding'),475,20,500,GREY,maxlines=2)
    s.box(65,p+414,970,108,t('Vistas del mismo VSM','Views of the same VSM'),t('Principal · red · capacidades · inteligencia colectiva · flujos','Main · network · capabilities · collective intelligence · flows'),LIGHT,TEAL,ts=24,bs=22)
    s.path(f'M798 {p+360} V{p+414}',TEAL,2)
    s.text(550,p+553,t('Coherencia entre estas funciones','Coherence among these functions'),965,23,500,GREY)
    for x,label in [(65,t('Decisiones','Decisions')),(392,t('Posible intervención','Possible intervention')),(719,t('Resultados esperados','Anticipated outcomes'))]:
        s.box(x,p+572,316,78,label,None,NEUTRAL,TEAL,ts=24)
    q=p+700
    s.box(40,q,500,130,t('CCV · Capacidad de construcción de valor','CCV · Value construction capability'),t('Capacidad objetivo, no resultado garantizado','Target capability, not a guaranteed outcome'),LIGHT,TEAL,ts=24,bs=22)
    s.box(560,q,500,130,t('IVS · Índice de valor sistémico','IVS · System value index'),t('Propuesta de medición exploratoria; no obligatoria ni validada','Exploratory measurement proposal; not mandatory or validated'),WARM,RUST,ts=24,bs=22)
    s.note(q+166,t('Relaciones funcionales: no una secuencia, autorización ni valor garantizado.','Functional relationships: not a sequence, permission or guaranteed value.'))
    return s
def f2(m,l):
    s=SVG(m,l,1310);t=s.t;y=110
    s.band(y,t('ALIGN · Entrada y marco de gobernanza','ALIGN · Entry and governance'),t('A1 · Intención de valor','A1 · Value intent'),h=88)
    q=y+110
    s.rect(40,q,630,966,WHITE,TEAL)
    s.text(355,q+36,t('VCF · Seis fases de referencia','VCF · Six reference phases'),575,27,600,TEAL)
    s.text(355,q+68,t('Progresión no obligatoria','Progression is not compulsory'),575,22,500,GREY)
    rows=[
      (t('SENSE · Percibir y descubrir','SENSE · Sense and discover'),t('A2 · Oportunidad de valor','A2 · Value opportunity'),q+88),
      (t('CONNECT · Comprender e integrar','CONNECT · Understand and integrate'),t('A3 · VSM, un modelo que evoluciona','A3 · VSM, one evolving model'),q+215),
      (t('DESIGN · Diseñar alternativas','DESIGN · Design alternatives'),t('A4 · Hipótesis y alternativas; propuesta A7','A4 · Hypotheses and alternatives; A7 proposal'),q+342),
      (t('DECIDE · Decidir con evidencia','DECIDE · Decide with evidence'),t('A6 · Decisión y alcance autorizado','A6 · Decision and authorised scope'),q+469),
      (t('ACT · Ejecutar y adoptar','ACT · Act and adopt'),t('A7 · Plan autorizado y registro de lo realizado','A7 · Authorised plan and actual delivery record'),q+654),
      (t('LEARN · Aprender y renovar','LEARN · Learn and renew'),t('A8 · Aprendizaje','A8 · Learning'),q+808)]
    for i,(a,b,yy) in enumerate(rows):
        if i and i not in (4,5):s.path(f'M355 {rows[i-1][2]+104} V{yy-4}',GREY,2,end=True)
        s.box(64,yy,582,104,a,b,LIGHT,TEAL,ts=25,bs=22)
    s.path(f'M355 {q+573} V{q+590}',GREY,2)
    s.text(355,q+617,t('Solo autorización expresa de ejecución','Only explicit execution authorisation'),575,22,600,RUST)
    s.path(f'M355 {q+630} V{q+650}',GREY,2,end=True)
    s.path(f'M355 {q+758} V{q+804}',GREY,2,end=True)
    s.text(355,q+940,t('El aprendizaje puede darse sin ACT.','Learning can take place without ACT.'),575,22,500,GREY)
    x=694;w=366
    s.box(x,q,366,195,t('A5 · Registro de evidencia','A5 · Evidence Record'),t('Transversal: informa ALIGN, las fases y sus registros; especialmente DESIGN y DECIDE.','Transversal: informs ALIGN, the phases and their records; especially DESIGN and DECIDE.'),NEUTRAL,TEAL,ts=24,bs=22)
    # The dashed bracket spans all phase cards, with no arrow or implied temporal order.
    s.path(f'M684 {q+86} V{q+914} M677 {q+86} H691 M677 {q+914} H691 M684 {q+96} H694',TEAL,2,True)
    s.box(x,q+217,w,158,t('A3 · VSM evolutivo','A3 · Evolving VSM'),t('Se revisa cuando lo requieren preguntas y evidencias.','Revisited as questions and evidence require.'),NEUTRAL,TEAL,ts=24,bs=22)
    s.box(x,q+397,w,312,t('A7 · Una identidad y un historial','A7 · One identity and history'),None,WHITE,TEAL,ts=25)
    s.box(x+15,q+476,w-30,90,t('DESIGN','DESIGN'),t('Diseño / propuesta','Design / proposal'),LIGHT,TEAL,ts=22,bs=21)
    s.box(x+15,q+581,w-30,112,t('ACT · si se autoriza','ACT · if authorised'),t('Plan autorizado y registro de ejecución','Authorised plan and delivery record'),WARM,RUST,ts=22,bs=21)
    s.box(x,q+731,w,235,t('Alternativas legítimas','Legitimate alternatives'),t('Revisar, investigar, aplazar o detener. No iniciar ACT sin permiso; el aprendizaje puede cambiar propósito y criterios.','Revisit, investigate, defer or stop. No ACT without permission; learning can change purpose and criteria.'),WARM,RUST,ts=24,bs=22)
    s.note(q+1012,t('El mapa relaciona funciones y registros; no exige completar el recorrido.','The map relates functions and records; it does not require the entire route.'))
    return s
def f3(m,l):
    s=SVG(m,l,1020);t=s.t;y=125
    s.text(550,y,t('Variante didáctica hipotética · no observaciones de una clínica real','Hypothetical teaching variant · not observations from an actual clinic'),1020,23,500,RUST,maxlines=2)
    p=y+32
    s.box(40,p,500,144,t('Antes · supuesto provisional','Before · provisional assumption'),t('Los registros permitirían reconstruir los estados de las solicitudes.','The records would allow request states to be reconstructed.'),NEUTRAL,TEAL,ts=24,bs=22)
    s.box(560,p,500,144,t('Nueva información hipotética','Hypothetical new information'),t('Algunos estados no pueden reconstruirse con esa fuente.','Some states cannot be reconstructed from that source.'),WARM,RUST,ts=24,bs=22)
    p+=170
    s.band(p,t('A5 · Actualizar evidencia y limitación','A5 · Update evidence and limitation'),t('Registrar procedencia y alcance; contrastar el supuesto','Record provenance and scope; test the assumption'),h=94)
    s.text(550,p+133,t('Examinar qué depende de ese supuesto','Examine what depends on that assumption'),1020,25,600,TEAL)
    for x,a,b in [(40,t('A2 / A3','A2 / A3'),t('Revisar preguntas y el mismo VSM si dependen de la cobertura.','Revisit questions and the same VSM if they depend on coverage.')),(386,t('A4','A4'),t('Reconsiderar hipótesis si el supuesto les afecta.','Reconsider hypotheses if the assumption affects them.')),(732,t('A6','A6'),t('Si hay decisión previa, reconsiderarla si depende de la información.','If a prior decision exists, reconsider it if it depends on the information.'))]:
        s.path(f'M{x+164} {p+142} V{p+158}',GREY,2,True)
        s.box(x,p+160,328,168,a,b,NEUTRAL,TEAL,ts=25,bs=22)
    s.band(p+350,t('Historial de todos los registros modificados','History of all changed records'),t('Identidad · versiones · fuente · responsable · fecha · motivo','Identity · versions · source · accountable person · date · reason'),h=94)
    s.band(p+468,t('Siguiente actuación justificada','Next justified action'),t('Seguir comprendiendo, revisar, aplazar o detener','Continue investigating, revisit, defer or stop'),h=94,fill=WARM,stroke=RUST)
    s.note(p+603,t('Revisar dependencias no implica causalidad ni autorización de ACT.','Reviewing dependencies implies neither causality nor ACT authorisation.'))
    return s
def f4(m,l):
    s=SVG(m,l,1100);t=s.t;y=125
    s.band(y,t('A6 · Decisión y alcance autorizado','A6 · Decision and authorised scope'),t('Cuatro actos distintos, no una secuencia ni permisos acumulativos','Four distinct acts, not a sequence or cumulative permissions'),h=102)
    p=y+124
    rows=[
      (t('Selección de alternativa','Option selection'),t('No autoriza por sí sola actividades posteriores.','Does not itself authorise further activities.'),NEUTRAL,TEAL),
      (t('Autorización de diseño','Design authorisation'),t('Solo permite desarrollar el diseño en su alcance.','Permits design development only within its scope.'),NEUTRAL,TEAL),
      (t('Autorización expresa de preparativos','Explicit preparation authorisation'),t('Solo permite los preparativos incluidos.','Permits only the preparations specified.'),NEUTRAL,TEAL),
      (t('Autorización expresa de ejecución','Explicit execution authorisation'),t('Autoridad, alcance, recursos, condiciones, salvaguardas y límites.','Authority, scope, resources, conditions, safeguards and limits.'),WARM,RUST)]
    for i,(a,b,f,c) in enumerate(rows):
        s.box(40+520*(i%2),p+162*(i//2),500,150,a,b,f,c,ts=25,bs=22)
    z=p+346
    s.rect(40,z,1020,280,WHITE,TEAL,rx=12,sw=2)
    s.text(550,z+38,t('A7 · Un único registro: identidad e historial','A7 · One record: identity and history'),970,27,600,TEAL)
    s.box(64,z+66,472,180,t('Propuesta','Proposal'),t('Sin autorización de ejecución. Diseño y preparativos solo si se autorizan expresamente.','Without execution authorisation. Design and preparations only if explicitly authorised.'),NEUTRAL,TEAL,ts=26,bs=22)
    s.path(f'M550 {z+66} V{z+246}',GREY,2,True)
    s.box(564,z+66,472,180,t('Plan autorizado','Authorised plan'),t('Solo con autorización expresa de ejecución. Mantener el estado y registrar lo realizado si ocurre.','Only with explicit execution authorisation. Preserve status and record actual delivery if it occurs.'),WARM,RUST,ts=26,bs=22)
    s.path(f'M800 {z+280} V{z+307}',GREY,2,end=True)
    s.box(560,z+313,500,95,t('ACT · Ejecución habilitada','ACT · Execution permitted'),t('Únicamente dentro del alcance autorizado','Only within the authorised scope'),WARM,RUST,ts=24,bs=21)
    s.box(40,z+313,500,95,t('ACT no se inicia','ACT does not begin'),t('Sin autorización expresa de ejecución','Without explicit execution authorisation'),NEUTRAL,TEAL,ts=24,bs=21)
    s.note(z+446,t('Habilitar la ejecución no acredita que se haya realizado ni que haya creado valor.','Permitting execution establishes neither actual delivery nor value construction.'))
    return s
def f5(m,l):
    s=SVG(m,l,860);t=s.t;y=125
    s.band(y,t('A2 · Registro de oportunidad de valor','A2 · Value opportunity record'),t('Una identidad y una versión de referencia controlada','One identity and one controlled reference version'),h=104)
    s.text(550,y+134,t('Estado · responsable · fuentes · vínculos · historial y límites','Status · accountable person · sources · links · history and limits'),1020,22,500,GREY)
    p=y+178
    s.path(f'M550 {y+145} V{p-14} H290 V{p} M550 {p-14} H810 V{p}',GREY,1.8)
    s.rect(40,p,500,440,WHITE,TEAL)
    s.rect(560,p,500,440,WHITE,TEAL)
    s.text(290,p+37,t('Alternativas de soporte','Alternative media'),460,25,600,TEAL)
    s.text(810,p+37,t('Formas de consulta y captura','Ways to consult and capture'),460,25,600,TEAL,maxlines=2)
    s.box(60,p+70,460,134,t('Soporte manual','Manual medium'),t('Ficha y referencias localizables','Record sheet and traceable references'),LIGHT,TEAL,ts=25,bs=22)
    s.text(290,p+235,t('O','OR'),450,26,600,TEAL)
    s.box(60,p+252,460,134,t('Soporte digital','Digital medium'),t('Mismos datos y referencias','Same data and references'),LIGHT,TEAL,ts=25,bs=22)
    s.text(290,p+418,t('No son dos registros maestros','Not two authoritative records'),455,22,500,RUST)
    s.box(580,p+70,460,134,t('Vista resumida','Summary view'),t('Referencia al mismo registro y versión','Refers to the same record and version'),NEUTRAL,TEAL,ts=25,bs=22)
    s.box(580,p+252,460,134,t('Plantilla de captura','Capture template'),t('Permite elaborar el mismo registro','Helps develop the same record'),NEUTRAL,TEAL,ts=25,bs=22)
    s.text(810,p+418,t('No son otras fuentes de verdad','Not competing sources of truth'),455,22,500,RUST)
    s.note(p+480,t('Cambiar soporte o vista no modifica por sí solo evidencia, estado o aceptación.','Changing medium or view does not itself change evidence, status or acceptance.'))
    return s
def f6(m,l):
    s=SVG(m,l,825);t=s.t;y=150
    s.text(550,y,t('Tres ámbitos autónomos con funciones complementarias','Three distinct domains with complementary functions'),1020,26,600,TEAL)
    p=y+34
    rows=[
        (t('TGCV','TGCV'),t('Investigación','Research'),t('Estudia posibilidades y dinámicas de transformación. Formula y contrasta hipótesis.','Studies transformation possibilities and dynamics. Formulates and tests hypotheses.')),
        (t('VALUE','VALUE'),t('Metodología aplicada','Applied methodology'),t('Organiza comprensión, diseño, decisión, acción autorizada y aprendizaje.','Structures understanding, design, decision, authorised action and learning.')),
        (t('ValueLabOS','ValueLabOS'),t('Ecosistema de apoyo','Supporting ecosystem'),t('Facilita aplicación, experimentación, documentación, evaluación y evolución.','Supports application, experimentation, documentation, assessment and evolution.'))]
    for i,(a,b,c) in enumerate(rows):
        x=40+347*i
        s.rect(x,p,326,263,LIGHT,TEAL)
        s.text(x+163,p+45,a,294,32,600,TEAL)
        s.text(x+163,p+86,b,294,24,600,INK,maxlines=2)
        s.text(x+163,p+151,c,286,23,400,INK,maxlines=5,bottom=p+244)
    s.path(f'M366 {p+130} H387',GREY,2,True)
    s.path(f'M713 {p+130} H734',GREY,2)
    q=p+288
    s.box(40,q,500,135,t('TGCV — VALUE','TGCV — VALUE'),t('Puente de investigación por contrastar','Research bridge still to be tested'),NEUTRAL,TEAL,ts=25,bs=23)
    s.box(560,q,500,135,t('VALUE — ValueLabOS','VALUE — ValueLabOS'),t('Implementación y apoyo; no requisito','Implementation and support; not a prerequisite'),NEUTRAL,TEAL,ts=25,bs=23)
    s.band(q+157,t('Límite compartido','Shared limit'),t('Aplicación, resultados o funcionamiento de una herramienta no demuestran por sí solos causalidad ni validez científica.','Application, outcomes or the operation of a tool do not establish causality or scientific validity in themselves.'),h=125,fill=WARM,stroke=RUST)
    return s
for m,fn in zip(META,[f1,f2,f3,f4,f5,f6]):
    for lang in ['es','en']:
        s=fn(m,lang)
        s.save()
        print(m['id'],lang,len(s.bounds),'text lines')
