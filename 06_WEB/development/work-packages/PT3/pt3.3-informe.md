# PT3.3 v0.1 · Retorno a Dirección

**Pendiente de aceptación.** Solicito revisión científica independiente y conformidad de interfaz antes de que Dirección decida la aceptación documental. Mantener el candidato en custodia local L2. La transferencia requerirá autorización separada.

## Admisión y custodia

DEC-WEB-EXEC-PT3.3-001 · F3 · L2 · SP3 · Codex Cloud · sesión L2-20261213-004719 · intento 1 · 13 diciembre 2026 UTC. Acuse y estimaciones en [progreso](https://github.com/jcarmonabastida-pixel/TGCV/blob/4b596fee557be94900d5e7af0ff03967c558c8a7/06_WEB/development/TGCV_WEB_DEVELOPMENT_PROGRESS.md). Vigencia aplicada al intento presente. [Ficha](../EXEC-002/PT3.3.md) verificada por SHA-256 6c1bb493921a869c6cdd0b4d27adfb122b3a4b716dafe7a6d983f78a2e22db71.

PASS · jcarmonabastida-pixel/TGCV · web/pt3-3-plantilla-evidencia · único cambio candidato sobre 463bb9ee6f16a0b8013bc621f216e0d40e9652d5. Identidad final, diff y huella del propio informe en el retorno externo para evitar autorreferencia. Checkout inicial limpio, LB0 e403490d y e4b0e319d5c2803882f4514302e8f5bf8e3d3761 antecesores. Cuatro cambios posteriores hasta 818d340c de PT1.1 y PT4.2 aislados en árbol administrativo. PASS 7/7 SHA-256 de las actas [PT3.1](../EXEC-002/DEC-WEB-PT3.1-001.md) y [PT3.2](../EXEC-002/DEC-WEB-PT3.2-001.md). Puntero de main d717c36831c7a203ec7cdc15c79bc23351f36e63 vigente v1.51, alias y versión con blob a81b1486378f55b83731665808d87ea9aef7b465.

Difusión propuesta para revisión documental, sin originales ni derechos de publicación otorgados. Destino exclusivo 06_WEB/development/work-packages/PT3/ en la rama local.

| Alta | Bytes | SHA-256 |
|---|---:|---|
| [Plantilla](pt3.3-plantilla.md) | 5816 | 68b4e25a054b66575da7be251ca97f41946d073d9c0af1362e1eb1a175ab6535 |
| [Contrato](pt3.3-contrato-st-ev.md) | 7082 | 45a491c088e1a79c72bbfd94dd83f798ad5c5e1cc46a01e568c4933b064b6c87 |

## Resultados reproducibles

PASS documental. Usar git ls-remote, git rev-parse, git merge-base --is-ancestor, git status -sb y sha256sum -c con las actas. Para repetir desde este directorio, exportar la matriz y el listado del árbol de main fijado a dos temporales nuevos y ejecutar con Python 3 el bloque siguiente sustituyendo sus rutas temporales. El cotejo solo consulta nombres de rutas y la matriz. Revisar git diff --check y git diff --stat contra la base.

- 16 ID únicos × 6 campos iguales a matriz y reconciliación. 226 relaciones conservadas con multiplicidad. 44 claves únicas, 31 secciones y 13 menciones. B551 y BT12 sin asignación. 204 dictámenes coherentes incluyen exclusiones. Mantener 19 referencias inciertas, dos atribuciones ambiguas y una ausencia comparativa BT13. BT01–BT11 y BT13 requieren lectura individual, sin inferir versiones por analogía. Gate C de I-01 indeterminado.
- 221 textos continuos de matriz y cinco composiciones reproducidas. Continuidad no acredita literalidad de originales. En L24, L25 y L31 la barra va seguida de un espacio, en L39 de dos. Las dos ocurrencias de L39 tienen brechas diferentes.

| Brecha | ID | Línea | Prueba de celdas 4 y 5 |
|---|---|---:|---|
| B614 | C01 | 24 | PASS |
| B614 | C02 | 25 | PASS |
| B614 | C08 | 31 | PASS |
| B614 | C16 | 39 | PASS |
| B668 | C16 | 39 | PASS |

- 71 rutas diferentes, 65 presentes y seis ausentes. Ninguna descarga autorizada por este inventario. Los 226 originales referidos por relación quedan pendientes, sin inferir 226 originales distintos.
- Paridad estructural de 14 posiciones y del ejemplo C09. Revisión de lectura ES/EN del alcance, polaridad y pendientes de C09, C10 y C16 sin divergencia detectada. El estado PASS de C10 se limita a generación sintética de V_CONT. Se conserva la pregunta amplia sobre generación y predicción sin conferir respaldo predictivo. C09 solo KGFS D5-A. C16 permanece H. Rust B812 solo Reach potencial H=1. Ninguna generalización.
- Simulación de 32 claves lógicas, 32 resoluciones únicas y 96 rechazos por duplicidad, idioma ajeno o revisión distinta. No son fichas producidas. Tabla de verdad de destino confirmado, verificación y permiso de distribución vigente, siete denegaciones y una combinación hipotética admisible. No prueba un control de software.

## Casos de aceptación manual

| Entrada heredada | Resultado documental comprobado y condición de rechazo |
|---|---|
| Marruecos B787 L792–793 | Dos alternativas sin TGCV_ pendientes de ratificar. Rechazar sustitución o causalidad inferida. |
| TR-131 B1253 L1262–1265 | VisitAll y PRISM E1, entrada y análisis V007 ausentes. Dos nombres E2 adicionales sin localizar fuera de las seis rutas. Rechazar V006 como reemplazo. |
| NEXT2 B196 | Separar contraste primario y MI secundaria NOT_EXECUTED en L205. 0.002143 bits en L225 no acredita cálculo. |
| TSTC/VSL | B939 conserva ambigüedad C10 y C16. TSTC v004 apunta primariamente a C16. Contrastar B1111 sin duplicar VSL ni adjudicar apoyo C10. |
| C10-S B1635 | Revisión 9c17fcf6b45102764e83d64aa357b1bb43c9c947. §12.1 recuperado históricamente en 7f95a725. Coincidencia declarada de huella, sin recálculo. |
| MT5 B1554 y B727 | Registro Git sin brutos Dataverse, congelación externa pendiente de cotejo. Adquisición controlada de B727. Ambas descargas bloqueadas. |
| Exclusiones | L1092 excluye C05 pese al nombre. Una mención compartida como L419 no permite fundir C02 y C07. |

Estas lecturas conservan los dictámenes de PT3.2. La aceptación semántica científica y el acuerdo con integración siguen pendientes. NOT RUN por alcance la auditoría material, redacción del catálogo, implementación, build, E2E web, transferencia, publicación y paquetes sucesores.

## Seguimiento y esfuerzo

TRACK-007 inicial ec5d1f47 verificado en GitHub. El lote inicial rechazó una clave repetida antes de persistir. Se distinguió el evento de inicio y pasó la validación. Hooks 403 y consulta de instalaciones 404 con vigilancia compensatoria. BLOCKED la comprobación en vivo de Pages por HTTP 403 del túnel. PASS de reproducción local del visor con datos recuperados, histórico y descarga idéntica. Conciliación pública pendiente de acceso. El corte de retorno se identifica por separado.

Estimación inicial de agente 10–20 min y humana 30–60 min de revisión. Al preparar el retorno han transcurrido unos seis minutos de sesión, incluida espera inicial de entorno de unos ocho segundos. Trabajo humano efectivo y facturación de plataforma desconocidos. Sin gasto de API de pago ni Actions solicitadas.

## Repetición del control local

```sh
main=d717c36831c7a203ec7cdc15c79bc23351f36e63
git show "$main:00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_v1.51.md" > /tmp/m33
git ls-tree -r --name-only "$main" > /tmp/tree33
```

```python
import csv,glob,collections as c
def read(n):return list(csv.DictReader(open(glob.glob('pt3.*-'+n+'*.csv')[0])))
m,b,v,e,r=map(read,['mat','bre','vin','exp','rec'])
l=['']+open('/tmp/m33').read().splitlines()
ids={x['id'] for x in m};bs={x['brecha']:x for x in b}
assert len(m)==len(ids)==16 and len(bs)==len(b)==44
assert bs.keys()-{x['brecha'] for x in v}=={'B551','BT12'}
for x in v+e:
 a=bs[x['brecha']]
 assert all(x[k]==a[k] for k in ['expediente','revision'])
h=[x for x in e if x['tipo']!='ruta']
assert len(h)==44 and {x['brecha'] for x in h}==bs.keys()
t=set(open('/tmp/tree33').read().splitlines())
p=[x for x in e if x['tipo']=='ruta']
assert len(p)==len({x['referencia'] for x in p})==71
assert all((x['referencia'] in t)==(x['estado']=='presente') for x in p)
print(c.Counter(x['tipo'] for x in e),c.Counter(x['acceso_efectivo'] for x in p))
cells=lambda n:[s.strip() for s in l[int(n)].strip('|').split('|')]
f=[x for x in r if x['tipo']=='campo']
a=[x for x in r if x['tipo']=='anclaje']
for x in m:
 vals=cells(x['linea'])
 assert vals==list(x.values())[:6],x['id']
 assert [z['texto_fuente'] for z in f if z['id']==x['id']]==vals
def keys(rows,n,k):return c.Counter((x['id'],x['brecha'],x['expediente'],x['revision'],x[n],x[k]) for x in rows)
assert len(f)==96 and len(v)==len(a)==226 and keys(v,'linea_relacion','funcion')==keys(a,'linea','campo_o_funcion')
assert all(x['id'] in ids and x['categoria']==bs[x['brecha']]['categoria'] and cells(x['linea_tabla'])[0]==x['id'] for x in v)
comp=set()
for x in a:
 n=int(x['linea']);s=x['texto_fuente']
 if s not in l[n]:
  print(x['brecha'],x['id'],n)
  comp.add((x["brecha"],x["id"],n))
  assert s==' | '.join(cells(n)[3:5])
assert comp=={("B614","C01",24),("B614","C02",25),("B614","C08",31),("B614","C16",39),("B668","C16",39)}
print(c.Counter(x['dictamen'] for x in a))
print([(x['id'],x['brecha']) for x in v if x['funcion']=='atribución ambigua'])
import re,itertools
doc=open('pt3.3-plantilla.md').read()
rows=re.findall(r'^\| (\d\d).*? \| (.+?) \| (.+?) \|',doc,re.M)
assert [z[0] for z in rows]==[f'{i:02}' for i in range(1,15)]*2
for i,es,en in rows[14:]:
 assert re.findall('C09|B693|D5-A|KGFS|L[0-9]+|PT3.4|v1.51|PASS',es)==re.findall('C09|B693|D5-A|KGFS|L[0-9]+|PT3.4|v1.51|PASS',en)
pairs=list(itertools.product(ids,['1'],['es','en']))
resolve=lambda k,p:p.count(k)==1
assert len(set(pairs))==32
for k in pairs:
 assert resolve(k,pairs) and not resolve(k,pairs+[k]) and not resolve(k,[j for j in pairs if j[2]!=k[2]]) and not resolve((k[0],'2',k[2]),pairs)
assert all(x['verificacion_original']=='pendiente PT3.4' for x in v)
assert sum(all(x) for x in itertools.product([False,True],repeat=3))==1
assert not re.search(r'\]\((?!pt3.3-)',doc+open('pt3.3-contrato-st-ev.md').read())
assert all(any(x['id']==i and x['brecha']==k and x['linea_relacion']==n for x in v) for i,k,n in [('C09','B693','704'),('C10','B1635','1740'),('C16','B196','233')])
print('PASS pares, enlaces, permisos y ejemplos')
```
