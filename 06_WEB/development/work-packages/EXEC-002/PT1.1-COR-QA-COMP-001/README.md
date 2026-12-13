# PT1.1-COR-QA-COMP-001 · Preparación del 13 de diciembre de 2026

**GO para revisar el diseño. STOP para ejecutar.** DEC-WEB-COR-QA-COMP-001 es una propuesta. Dirección autoriza preparar, registrar y conservar el trabajo. No hay autorización del cambio de infraestructura ni de despacho. Se mantiene la reserva anterior de un único despacho. No hay resultados de navegador nuevos.

## Entradas fijas

- TGCV · web/pt1-1-cor-001 · 522d3af1e8c9125b08ddc3c313da104468210265 · padre f8373034baff83ec0c7c5e08d9e7a20a36ab940b. Árbol 75e1191778dbb99468c06eae18aa4ee7ef29bbb9. La corrección afecta a diez archivos web. Sin cambios en dependencias, suites, configuración de Playwright o workflows.
- Contrato QA.md del expediente recibido. SHA-256 606e7894914da9d40c84f2608cb61563df2c006540670ea30b837c625010f571. No se redistribuyen expedientes privados. El contrato sigue prevaleciendo.
- [QA-002](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48918074368) y [acta histórica](../DEC-WEB-ACC-001.md). Solo lectura. El ZIP de revisión se verifica por su hash en baseline.py. Los 18 PNG originales tienen huellas fijadas en refs.json. Una referencia por motor, idioma y dispositivo, sin histórico separado por tema.

## Matriz y trazabilidad

[matrix.csv](matrix.csv) contiene una fila por escenario automatizado nuevo. El ID codifica motor, superficie, preferencia de color, familia y dispositivo o anchura. Cada motor ejecutaría 78 casos. ES y EN representan las Home y SL la 404 inglesa. Todos los cruces incluyen light y dark. La Home conserva su diseño claro en ambas preferencias. La tabla enlaza por proyecto histórico motor-dispositivo y por familia. No sumar exclusiones a ejecuciones.

| Contrato QA.md | Familia | Casos propuestos | Testigo histórico y contraste |
|---|---|---:|---|
| Home ES/EN | core ES/EN | 36 | H · F04/F07 y home-bilingual. Marca 64/48/48, alt y nombre único, descriptor localizado, separador, Plex, enlace, geometría, origen y página completa. |
| Starlight EN | core SL | 18 | Nuevo. 404, variante negativa, cambio de preferencia o selector, nombre único, búsqueda y retorno EN. Revisar visualmente solapes y contraste. |
| Teclado, menús e idioma | core | Incluidos | K · navegación, F17/F25/F26, A05 y bilingüismo. Tab, Shift+Tab, Enter, Escape, retorno del foco, selector de idioma y Aprende/Learn. |
| Axe | core | 108 auditorías previstas dentro de los 54 casos | AX · conserva las 51 históricas aparte. Inicial y desplegado en Home, inicial y tema invertido en SL. Sin infracciones. Revisar todos los incomplete, especialmente aria-prohibited-attr y label-content-name-mismatch. |
| Iconos | core | Incluidos | Nuevo. Enlaces, MIME, respuesta 200 sin redirección y SHA de los cinco activos antes y tras recargar. Directorio ICO 16/24/32/48. Petición explícita de recursos, sin inferir selección efectiva de pestaña o instalación. |
| Límites | edge | 126 | R · F28 y F33–34. 320, 384, 385, 480, 481, 1024 y 1025 por 844. Medir, intercambiar ejes y restaurar. |
| Zoom | reflow | 54 | Nuevo. Espacio CSS a mitad de cada eje, 720×450, 384×512 y 195×422. Rotación adicional. Las anchuras inferiores a 320 son exploratorias, registrar íntegro cualquier fallo y elevar su clasificación sin cambiar umbrales. El zoom nativo al 200 % requiere prueba humana. |
| Regresión | core ES/EN | 36 pares | H y R · emparejar cada captura con el PNG aprobado de su motor, idioma y tamaño. Comparar primer pliegue sin desplazar y página alineada por el hero. |

Los 234 escenarios están **sin ejecutar**. No existe Starlight ES real. No traducir el DOM, reutilizar la Home ni hacer pasar la 404 inglesa por una página ES. Solicitar a Dirección diferimiento explícito hasta disponer de ruta o mantener STOP. No constituye una exclusión ya aprobada.

## Verificación independiente sin navegador

Copiar este directorio como package dentro de un espacio nuevo, fuera de un checkout limpio del candidato con su padre. Confirmar el SHA del paquete documental y la huella de SHA256SUMS por canal independiente. Desde package ejecutar lo siguiente.

```sh
sha256sum -c SHA256SUMS
bash prepare.sh /ruta/al/checkout
python3 -B selftest.py
```

prepare.sh crea un hermano web mediante git archive del SHA fijo. guard.py coteja HEAD, padre, árbol, limpieza y 55 blobs con modos antes y después. Se permiten solo directorios generados en la copia. No instalar en el checkout. Las dependencias proceden del lockfile del candidato. inventory.py coteja proyectos reales descubiertos por Playwright con la matriz y fija el listado histórico completo. Sin servidor ni navegador durante el descubrimiento. selftest.py requiere Pillow, usa solo imágenes y resultados sintéticos en un temporal y no forma parte del runner.

## Propuesta de ejecución, pendiente de decisión

1. El [workflow 445678261](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/.github/workflows/tgcv-web-browser-validation.yml) está activo, blob 29a1e220082fc8131916c68f241b215b72f16c30. Hoy full no admite inyectar estas pruebas. Se propone autorizar una **variante efímera** del mismo archivo solo en qa/pt1-1-cor-comp-001 desde esa revisión de main. Ninguna escritura en main ni en el workflow permanente. Requiere permiso explícito para crear la referencia y escribir el archivo de workflow en esa referencia. Si la política no lo permite, detener. No se ha generado ni instalado YAML.
2. Mantener el ID registrado, evento exclusivo workflow_dispatch, inputs originales y modo full, permisos contents read, sin secretos, sin cachés compartidas, credenciales no persistentes, sin servicios de pago ni corrector. Conservar íntegra la ejecución histórica en su job. Añadir un job L1 en otra VM efímera Ubuntu 24.04, máximo propuesto 60 minutos, sin reintentos. Mantener las acciones fijadas por SHA, sandbox, limpieza incondicional y Node 22.23.5 con npm 10.9.9. Rechazar cualquier intento distinto de 1 en ambos jobs. Confirmar cuota y coste antes de autorizar.
3. Antes de publicar cualquier referencia comprobar reglas, permisos, eventos push/create y PR, filtros por ruta y ramas en cada árbol, cambios en main, integraciones y vigilancia. Inspeccionar en particular si la propia escritura del YAML dispara otro workflow. Solo permitir el diff aprobado. Si falta garantía detener. Verificar por lectura remota los SHA de ambas ramas y el paquete. Fijar en el acta el SHA de coordinación, el documental, la huella del manifiesto y el candidato. Comprobar que GitHub acepta la variante manual sobre esa referencia sin prueba de despacho.
4. Un único workflow_dispatch sobre la referencia temporal verificada con candidate_branch web/pt1-1-cor-001, candidate_sha exacto y mode full. Sin segundo dispatch, workflow_run, workflow automático o reintento. Distinguir el head_sha del coordinador del HEAD probado. Registrar ambos y el ID del run, intento y jobs en sus informes. Comprobar ambos checkouts antes de ejecutar código. No reintentar una respuesta ambigua.
5. En L1 obtener el candidato por rama con profundidad al menos dos, cotejar SHA y padre, y extraer en otra carpeta package desde el commit documental fijado. Verificar SHA256SUMS y ejecutar prepare.sh. Desde la copia web instalar los motores con el mismo comando oficial del workflow, incluido --no-shell. Usar el script original del checkout por ruta absoluta y ejecutar el paso prepare con directorio de trabajo en la exportación web. El checkout inmutable no contiene las dependencias instaladas. Exportar TGCV_CHROMIUM_EXECUTABLE del paso, L1_SHA desde el HEAD comprobado y L1_RUN_ID desde el contexto del único run. Ejecutar bash package/hosted.sh /ruta/al/checkout. El wrapper exige Actions, evento, intento, ejecutable, exportación limpia y setpriv. Siempre auditar de nuevo la copia y el checkout, retirar el perfil y conservar resultados incluso en fallo. Cualquier alteración invalida el resultado.
6. Mantener artefactos históricos separados y añadir archivo L1 con result completo, log, inventarios, revisiones y manifiesto individual. Conservar JSON, HTML, PNG, axe y trazas de fallo. Subir sin sobrescribir, con nombre por run e intento y retención conforme al contrato. No exponer materiales privados de QA-002 en el runner. Comprobar previamente la clasificación de las salidas. En recepción verificar tamaños, digest de GitHub, CRC, rutas seguras, ausencia de enlaces y duplicados. Custodiar los ZIP originales en TGCV-Evidence tras autorización aplicable. Recuperar por commit exacto y comparar bytes antes de extraer copias de análisis.

## Recepción y contraste privado

En un directorio de análisis nuevo, con Python y Pillow, ejecutar tras la recuperación real. No ejecutar código de los ZIP. Usar solo los scripts revisados de este paquete.

```sh
python3 /ruta/package/collect.py /copia/result ID_RUN
python3 /ruta/package/baseline.py /privado/PT1.1-QA-002-revision.zip /copia/log/history review /copia/normalizado
```

collect.py contrasta proyecto, motor, versión, idioma, URL, preferencia, viewport, intento y SHA, y conserva faltantes en review/audit.tsv. No aceptar un informe incompleto. Para el segundo comando, el revisor normaliza los dos informes históricos nuevos al formato de recepción QA-002. e2e-cases.tsv y a11y-cases.tsv contienen proyecto, ruta relativa a tests, título final, estado y lista literal de anotaciones. a11y-axe.tsv contiene proyecto, nombre del adjunto, clasificación y observaciones. Verificar la trazabilidad al ZIP sin modificarlo. baseline.py compara multiconjuntos, motivos y axe. Sin los dos últimos argumentos solo verifica la referencia y genera history.csv privado con la clave H/K/R/AX de cada caso. Con capturas produce diferencias RGB y cajas de cambio. La alineación estima un desplazamiento vertical de hasta 120 px en la banda del hero de 160 a 440 px. Confirmarlo manualmente, revisar extremos sin recorte y diferencias de altura. No hay actualización de referencias ni aceptación automática por tolerancia.

## Controles humanos pendientes

Registrar por ID, motor y versión, sistema, dispositivo, idioma, tema, tamaño, acción, resultado, captura y revisor. Separar FAIL, BLOCKED y NOT RUN. Revisar los 54 escenarios principales con zoom nativo 200 % donde esté disponible y registrar el viewport efectivo, zoom real, recortes, pérdida de controles, foco y solapes. Si el dispositivo solo admite ampliación táctil, registrar por separado y mantener pendiente el zoom solicitado. Verificar a tamaño real legibilidad L1, separación, correspondencia editorial, contraste, orden de foco y nombre anunciado con lector de pantalla. Revisar la selección real de icono de pestaña, caché y fallback en un cliente compatible. En iPhone o iPad físico añadir a inicio desde Safari en un entorno autorizado y comprobar icono, legibilidad y opacidad. No se autoriza despliegue. Ningún test WebKit, captura, simulación ni informe axe acredita por sí solo instalación Apple o conformidad WCAG 2.2 AA.


## Precisión del aislamiento del job L1

Usar tres directorios hermanos en una zona nueva, candidate (checkout limpio), package (anexo documental extraído y cotejado) y web (creado exclusivamente por prepare.sh). Resolver las rutas antes de cambiar de directorio. Tras instalar dependencias y motores, el futuro paso de sandbox conservará el directorio de trabajo web y ejecutará el script fijado del checkout. No copiar node_modules al checkout. Cada paso de Actions debe resolver sus propias rutas absolutas. No se debe ejecutar este paso durante la preparación.

```sh
# Esquema de la futura invocación, sujeto a autorización de infraestructura.
# ROOT identifica la zona aislada. El script consulta browsers.json respecto al cwd.
cd "$ROOT/web"
node ../package/sandbox-input.cjs "$ROOT/candidate"
bash "$ROOT/candidate/.github/scripts/tgcv-chromium-sandbox.sh" prepare
```

Antes de ejecutar cualquier script, verificar externamente el SHA del anexo y la huella de su manifiesto. El control auxiliar es de solo lectura. No reemplaza las comprobaciones del perfil, binario, permisos o limpieza del script original.
