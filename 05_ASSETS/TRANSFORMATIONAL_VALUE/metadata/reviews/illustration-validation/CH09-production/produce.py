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
        self.top=126 if self.m["fig"]=="9.4" else (90 if len(lines)==1 else 126)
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
    s=SVG(m,l,1130);t=s.t
    s.rect(40,120,1020,400,WHITE,TEAL)
    s.text(550,158,t('Sistema de interés · gestión de citas','System of interest · appointment management'),970,28,600,TEAL)
    s.box(65,185,470,140,t('Propósito atribuido','Attributed purpose'),t('Facilitar el acceso organizado a citas','Enable organised access to appointments'),LIGHT,TEAL,ts=25,bs=24)
    s.box(565,185,470,140,t('Función','Function'),t('Gestionar y asignar citas según reglas','Manage and assign appointments under existing rules'),NEUTRAL,TEAL,ts=25,bs=24)
    s.path('M535 255 H565',GREY,2)
    s.path('M300 325 V372 H550 V392',GREY,2)
    s.text(455,359,t('orienta la mejora','guides improvement'),380,22,500,GREY)
    s.box(65,392,970,104,t('Resultado deseado','Desired outcome'),t('Acceso oportuno preservando calidad, seguridad, equidad y carga sostenible','Timely access while safeguarding quality, safety, equity and sustainable workload'),LIGHT,TEAL,ts=25,bs=23)
    s.path('M550 520 V547 M550 575 V601',TEAL,2)
    s.text(550,570,t('Orientación del encargo, no efecto causal','Guides the engagement, not a causal effect'),920,23,500,TEAL)
    s.rect(40,601,1020,430,WHITE,TEAL)
    s.text(550,639,t('Encargo de construcción de valor','Value-construction engagement'),970,28,600,TEAL)
    s.box(65,665,970,105,t('Propósito del trabajo','Purpose of the work'),t('Comprender las demoras y fundamentar la siguiente actuación','Understand delays and ground the next action'),LIGHT,TEAL,ts=25,bs=23)
    s.path('M550 770 V801 H300 V820 M550 801 H800 V820',GREY,2)
    s.box(65,820,470,174,t('Qué necesitamos conocer','What we need to understand'),t('Perspectivas, condiciones y lagunas. Fundamento aún por contrastar.','Perspectives, conditions and gaps. Grounds still to be tested.'),NEUTRAL,TEAL,ts=25,bs=23)
    s.box(565,820,470,174,t('Pregunta de decisión','Decision question'),t('¿Qué actuación, si alguna, está justificada?','What action, if any, is justified?'),WARM,RUST,ts=25,bs=24)
    s.path('M535 905 H565',GREY,2)
    s.note(1070,t('Caso ficticio: las relaciones no establecen una mejora observada ni una decisión tomada.','Fictional case: these relationships establish neither observed improvement nor a decision already made.'))
    return s

def f2(m,l):
    s=SVG(m,l,1150);t=s.t
    s.band(135,t('Intención de valor y decisión por fundamentar','Value intent and decision to support'),t('Acceso oportuno con salvaguardas','Timely access with safeguards'),h=100)
    s.path('M550 235 V255 H290 V276 M550 255 H810 V276',GREY,2)
    s.box(40,276,500,230,t('Seguir la participación e influencia','Follow participation and influence'),t('¿Quién conoce, participa, evalúa o decide?\nEj.: recepción, administración, equipo asistencial, dirección','Who knows, participates, evaluates or decides?\nE.g. reception, administration, clinical team, management'),LIGHT,TEAL,ts=25,bs=23)
    s.box(560,276,500,230,t('Seguir las consecuencias posibles','Follow possible consequences'),t('¿Quién podría beneficiarse o soportar costes y riesgos?\nEj.: pacientes, cuidadores y personal','Who might benefit or bear costs and risks?\nE.g. patients, carers and staff'),LIGHT,TEAL,ts=25,bs=23)
    s.path('M290 506 V526 H550 V546 M810 506 V526 H550',GREY,2)
    s.band(546,t('Identificación única y revisable','Single, revisable identification'),t('Partes interesadas con papeles que pueden coincidir','Stakeholders with potentially overlapping roles'),h=99)
    s.path('M550 645 V668',GREY,2)
    s.band(675,t('Caracterizar perspectivas','Characterise perspectives'),t('Objeto · perspectiva · contexto · criterios iniciales · referencia · horizonte','Object · perspective · context · initial criteria · reference · horizon'),h=99,fill=NEUTRAL)
    s.path('M550 774 V797',GREY,2)
    s.box(40,803,1020,112,t('Comprobar cobertura y participación','Check coverage and participation'),t('¿Quién podría quedar sin voz? ¿Qué información y perspectiva faltan?','Who may be unheard? Which information and perspectives are missing?'),NEUTRAL,TEAL,ts=25,bs=23)
    # Feedback outside the cards; no arrow across text.
    s.path('M40 855 H20 V596 H40',GREY,2,True,end=True)
    s.text(550,900,t('Retorno punteado: revisar la identificación si procede','Dashed return: revisit identification where needed'),970,21,500,GREY)
    s.path('M550 915 V964',GREY,2)
    s.band(964,t('Aportación a A1 y al diseño de criterios','Contribution to A1 and criteria design'),t('Perspectivas, diferencias y cuestiones pendientes','Perspectives, differences and open matters'),h=100,fill=WARM,stroke=RUST)
    s.note(1105,t('Las dos vías se complementan; no clasifican ni ordenan a las personas.','The two routes complement one another; they do not classify or rank people.'))
    return s

def f3(m,l):
    s=SVG(m,l,1145);t=s.t
    s.box(40,125,1020,101,t('Intención y perspectivas','Intent and perspectives'),t('Acceso oportuno con salvaguardas','Timely access with safeguards'),LIGHT,TEAL,ts=25,bs=23)
    s.path('M550 226 V248',GREY,2)
    s.box(40,248,1020,90,t('Resultado deseado','Desired outcome'),t('Mejorar el acceso oportuno','Improve timely access'),NEUTRAL,TEAL,ts=25,bs=23)
    s.path('M550 338 V360',GREY,2)
    s.box(40,360,1020,94,t('Criterio de juicio','Judgement criterion'),t('Oportunidad de asignación','Timeliness of assignment'),LIGHT,TEAL,ts=25,bs=23)
    s.path('M550 454 V475 H290 V495 M550 475 H810 V495',GREY,2)
    s.box(40,495,500,280,t('Indicador y definición operacional','Indicator and operational definition'),t('Proporción de solicitudes elegibles evaluables cuyo plazo aplicable ha transcurrido al corte y no asignadas a tiempo.\nCohorte · evento · unidad · fuente · cobertura','Proportion of assessable eligible requests whose applicable deadlines have elapsed at cut-off and which were not assigned on time.\nCohort · event · unit · source · coverage'),NEUTRAL,TEAL,ts=25,bs=23)
    s.box(560,495,500,280,t('Regla de interpretación','Interpretation rule'),t('Dirección · referencia · horizonte · estatuto del criterio · umbral, si procede','Direction · reference · horizon · criterion status · threshold, if applicable'),NEUTRAL,TEAL,ts=25,bs=23)
    s.path('M290 775 V795',GREY,2)
    s.box(40,795,500,135,t('Lectura o evidencia futura','Future reading or evidence'),t('Según definición y calidad verificadas','Using verified definition and quality'),LIGHT,TEAL,ts=25,bs=23)
    s.path('M290 930 V953 H550 V975 M810 775 V953 H550',GREY,2)
    s.box(40,975,1020,112,t('Juicio limitado al criterio','Criterion-bounded judgement'),t('Solo cuando información y regla ofrecen fundamento suficiente','Only when information and rule provide sufficient grounds'),WARM,RUST,ts=26,bs=23)
    s.note(1126,t('No hay lectura observada ni valor realizado.','No observed reading or realised value.'))
    return s

def f4(m,l):
    s=SVG(m,l,880);t=s.t
    s.text(550,145,t('Ejercicio inventado, independiente del caso','Invented exercise, independent of the case'),1000,25,600,RUST)
    s.text(550,187,t('20 solicitudes elegibles cuyo plazo aplicable ha transcurrido al corte','20 eligible requests whose applicable deadline has elapsed at cut-off'),1020,24,500,INK,maxlines=2)
    # Exact 20 equal units A=12 B=4 C=2 D=2. Neutral + redundant letters, no traffic light.
    x=62;step=49;w=42;y=320;h=66
    colors={'A':(LIGHT,TEAL),'B':(WARM,RUST),'C':('#F7EEE8',RUST),'D':('#F4F6F7',GREY)}
    for i,k in enumerate('A'*12+'B'*4+'C'*2+'D'*2):
        a,b=colors[k];s.rect(x+i*step,y,w,h,a,b,rx=5,sw=2)
        s.text(x+i*step+w/2,y+41,k,w-8,25,600,b,maxlines=1)
    def bracket(x1,x2,yy,up=False,col=TEAL):
        d=-12 if up else 12
        s.path(f'M{x1} {yy+d} V{yy} H{x2} V{yy+d}',col,2.4)
    bracket(x,x+17*step+w,265,False,TEAL)
    s.text(x+(17*step+w)/2,250,t('Denominador: 18 evaluables','Denominator: 18 assessable'),850,27,600,TEAL)
    bracket(x+12*step,x+17*step+w,421,True,RUST)
    s.text((x+12*step+x+17*step+w)/2,451,t('Numerador: 4 + 2 = 6','Numerator: 4 + 2 = 6'),450,25,600,RUST)
    bracket(x+18*step,x+19*step+w,265,False,GREY)
    s.text(988,225,t('Fuera de','Outside the'),126,18,500,GREY,maxlines=1)
    s.text(988,247,t('denominador','denominator'),126,18,500,GREY,maxlines=1)
    for i,(k,num,es,en) in enumerate([('A',12,'Asignadas a tiempo','Assigned on time'),('B',4,'Asignadas tarde','Assigned late'),('C',2,'Pendientes con plazo superado verificable','Pending, verifiably past deadline'),('D',2,'No evaluables: estado desconocido; no imputar','Unassessable: status unknown; do not impute')]):
        a,b=colors[k];xx=40+(i%2)*520;yy=493+(i//2)*93
        s.rect(xx,yy,500,80,WHITE,LINE)
        s.rect(xx+12,yy+15,53,50,a,b,rx=5,sw=2)
        s.text(xx+38,yy+47,k,44,24,600,b,maxlines=1)
        s.text(xx+84,yy+31,str(num),53,26,600,INK,'start')
        s.text(xx+131,yy+31,t(es,en),350,22,400,INK,'start',maxlines=2,bottom=yy+75)
    s.box(40,700,500,115,t('6 / 18 ≈ 33,3 %','6 / 18 ≈ 33.3%'),t('Proporción entre evaluables','Proportion among assessable requests'),WARM,RUST,ts=31,bs=22)
    s.box(560,700,500,115,t('18 / 20 = 90 %','18 / 20 = 90%'),t('Cobertura de la cohorte','Coverage of the cohort'),LIGHT,TEAL,ts=31,bs=22)
    s.note(853,t('No son datos de la clínica, una línea base ni un juicio de mejora.','Not clinic data, a baseline or a judgement of improvement.'))
    return s

def f5(m,l):
    s=SVG(m,l,1125);t=s.t
    s.band(125,t('Intención de valor y decisión por fundamentar','Value intent and decision to support'),t('Acceso oportuno con salvaguardas','Timely access with safeguards'),h=100)
    y=255
    for x in [40,387,734]:s.rect(x,y,326,660,WHITE,TEAL)
    s.text(203,291,t('Sistema y entorno','System and environment'),292,26,600,TEAL,maxlines=2)
    s.text(550,291,t('Alcance del estudio','Scope of inquiry'),292,26,600,TEAL,maxlines=2)
    s.text(897,291,t('Decisión y mandato','Decision and mandate'),292,26,600,TEAL,maxlines=2)
    # Visual boundary around administrative functions only; interfaces outside.
    s.rect(55,354,296,198,LIGHT,TEAL,rx=10,sw=2.5)
    s.text(203,388,t('Frontera funcional propuesta','Proposed functional boundary'),270,23,600,TEAL,maxlines=2)
    s.text(203,468,t('Gestión administrativa de solicitudes de citas','Administrative appointment request management'),260,22,400,INK,maxlines=3)
    s.path('M203 552 V584',GREY,2)
    s.box(55,584,296,188,t('Interfaces con el entorno','Interfaces with the environment'),t('Pacientes, reglas clínicas de prioridad y servicios pertinentes','Patients, clinical priority rules and relevant services'),NEUTRAL,TEAL,ts=23,bs=22)
    s.text(203,815,t('Interacciones y condicionantes','Interactions and conditioning factors'),270,22,500,GREY,maxlines=3)
    s.box(402,354,296,160,t('Comprender','Understand'),t('Demoras, condiciones, perspectivas y reglas de prioridad','Delays, conditions, perspectives and priority rules'),LIGHT,TEAL,ts=25,bs=22)
    s.box(402,533,296,160,t('Excluir','Exclude'),t('Diagnóstico y tratamiento; cambiar reglas clínicas','Diagnosis and treatment; changing clinical rules'),NEUTRAL,TEAL,ts=25,bs=22)
    s.box(402,712,296,160,t('Por confirmar','To confirm'),t('Periodo, recursos y condiciones de acceso','Period, resources and access conditions'),NEUTRAL,TEAL,ts=25,bs=22)
    s.box(749,354,296,160,t('Pregunta abierta','Open question'),t('¿Qué actuación, si alguna, conviene?','What action, if any, is warranted?'),LIGHT,TEAL,ts=25,bs=22)
    s.box(749,533,296,160,t('Por confirmar','To confirm'),t('Autoridad, condiciones y alcance del mandato','Authority, conditions and mandate scope'),NEUTRAL,TEAL,ts=25,bs=22)
    s.box(749,712,296,160,t('Límite','Limit'),t('No autoriza modificar reglas de prioridad ni realizar una prueba','Does not authorise changing priority rules or conducting a trial'),WARM,RUST,ts=25,bs=22)
    s.band(939,t('Contexto pertinente, dentro y fuera de la frontera','Relevant context inside and outside the boundary'),t('Necesidades · reglas · demanda · disponibilidad; sitúa la comprensión y orienta las preguntas','Needs · rules · demand · availability; situates understanding and guides questions'),h=112)
    s.note(1091,t('Conocer una interfaz no permite modificarla; fundamentar una decisión no equivale a autorizar.','Understanding an interface does not permit changing it; supporting a decision is not authorisation.'))
    return s

def f6(m,l):
    s=SVG(m,l,1150);t=s.t
    s.band(135,t('A1 · Intención y condiciones del encargo','A1 · Intent and conditions of the engagement'),None,h=69)
    s.path('M550 204 V230',GREY,2)
    s.rect(40,230,1020,300,WHITE,TEAL,sw=2)
    s.text(550,270,t('G0 · Revisión humana fundamentada','G0 · Reasoned human review'),970,29,600,TEAL)
    for i,(es,en) in enumerate([('Reto','Challenge'),('Alcance','Scope'),('Responsable','Accountable owner')]):
        s.box(62+i*328,292,320,65,t(es,en),None,LIGHT,TEAL,ts=23)
    for i,(es,en) in enumerate([('Participantes','Participants'),('Condiciones de trabajo','Working conditions')]):
        s.box(62+i*492,370,484,65,t(es,en),None,LIGHT,TEAL,ts=23)
    s.box(62,450,976,60,t('Acuerdo, fundamento y autoridad se consideran conjuntamente','Agreement, grounds and authority are considered jointly'),None,NEUTRAL,TEAL,ts=23)
    s.text(550,565,t('Disposiciones posibles, no resultados automáticos','Possible dispositions, not automatic outcomes'),1000,24,500,GREY)
    s.path('M550 530 V540 M550 578 V594 H203 V616 M550 594 V616 M550 594 H897 V616',GREY,2)
    s.box(40,616,326,294,t('Aceptar el encargo delimitado','Accept the bounded engagement'),t('Acuerdo suficiente para este mandato.\nSolo trabajo expresamente acordado. No autoriza una prueba o intervención.','Sufficient agreement for this mandate.\nOnly expressly agreed work. No trial or intervention authorisation.'),LIGHT,TEAL,ts=25,bs=23)
    s.box(387,616,326,294,t('Aclarar, reformular o aplazar','Clarify, reframe or defer'),t('Cuestiones materiales pendientes. Bloqueo si falta acuerdo mínimo sobre propósito o autoridad.','Material matters outstanding. Blockage if minimum agreement on purpose or authority is absent.'),WARM,RUST,ts=25,bs=23)
    s.box(734,616,326,294,t('No aceptar o no continuar','Decline or stop'),t('No procede o no cabe un acuerdo admisible.','Not warranted or no admissible agreement is possible.'),NEUTRAL,TEAL,ts=25,bs=23)
    s.path('M203 910 V930 H550 M550 910 V930 V946',GREY,2,True)
    s.box(40,946,1020,120,t('Reexaminar el mismo A1 cuando proceda','Re-examine the same A1 when warranted'),t('Ante cambios de condiciones o conocimiento, o al aclarar cuestiones materiales; conservar el fundamento y los límites.','When conditions or knowledge change, or material matters are clarified; retain grounds and limits.'),NEUTRAL,TEAL,ts=25,bs=22)
    s.path('M40 1006 H20 V169 H40',GREY,2,True,end=True)
    s.note(1110,t('Aceptar el encargo no acredita una intervención autorizada ni un resultado obtenido.','Accepting the engagement establishes neither an authorised intervention nor an obtained outcome.'))
    return s

for i,m in enumerate(META):
    for l in ['es','en']:
        s=[f1,f2,f3,f4,f5,f6][i](m,l)
        s.save()
print('12 SVG generated')
