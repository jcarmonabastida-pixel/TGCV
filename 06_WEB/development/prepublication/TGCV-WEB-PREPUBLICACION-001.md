# TGCV-WEB-PREPUBLICACION-001 · Plan de preparación de la publicación

**Versión:** v0.5 · **Fecha:** 2026-12-31 · **Estado:** planificación actualizada por Dirección; identidad pública estratégica aprobada, reflexión jurídico-societaria incorporada y preparación de una oferta inicial de colaboración prevista para el lanzamiento. No se han decidido la forma jurídica, el modelo de gobernanza ni las condiciones comerciales. Ejecución de los lotes pendiente de autorización. No es autorización de publicación.

## 1. Contexto y línea base

El desarrollo de TGCV Web se encuentra aceptado y cerrado con reservas: 46/46 WP, 194 registros TRACK, F0–F5 cerradas. La web integrada completa ha sido comprobada por Dirección tras resolver el correctivo residual 404.

- Rama de integración: `web/integration-current-001`, [corte técnico 1781182c20b6317c3292edf1785756fc92e873e5](https://github.com/jcarmonabastida-pixel/TGCV/commit/1781182c20b6317c3292edf1785756fc92e873e5).
- Fuente documental: `strategy/tgcv-web-master`; [conformidad humana de la web completa](https://github.com/jcarmonabastida-pixel/TGCV/commit/58bed861367569162638091f118e972008dfb67e).
- [Acta de cierre PT5.1](../work-packages/EXEC-003/PT5.1/PT5.1-CLOSE-001.md) y [recepción integrada](../work-packages/EXEC-003/PT5.1/PT5.1-REC-001.md).
- [Reserva R404-001 resuelta](../work-packages/EXEC-003/PT5.1/PT5.1-R404-001.md).
- [TRACK sincronizado: 46/46 WP](https://github.com/jcarmonabastida-pixel/TGCV/commit/4f4a30034f72bd380f73159a85cb9c64e981bcc1).
- `main` no promovida en este corte; publicación y contacto no autorizados. Libro Parte I ES/EN en PREVIEW_ONLY, sin promoción editorial; Partes II/III excluidas. Corpus legal en borrador para revisión privada. Datos jurídicos y de contacto todavía no disponibles.

Esta etapa es independiente del alcance de desarrollo cerrado: no amplía ni reabre los 46 WP, no modifica TRACK ni presume el levantamiento de ninguna reserva. Los identificadores PRE son referencias de planificación de prepublicación, no nuevos WP aprobados.

## 2. Objetivo y criterios operativos

Preparar una candidata publicable, un procedimiento reproducible de despliegue y reversión y un expediente de decisión para Dirección, adelantando trabajos que no dependen de datos jurídicos ni de contacto. Incorporar la protección y gobernanza del patrimonio intelectual e industrial del programa TGCV antes de su lanzamiento público, diferenciando los registros voluntarios, los signos distintivos y la eventual protección de invenciones. Incorporar, asimismo, la evolución aprobada de la identidad pública del programa mediante una migración coordinada y verificable antes de su lanzamiento. Definir asimismo qué estructura jurídica y de gobernanza puede sostener la misión científica, la actividad económica y la financiación del programa, identificando al operador responsable de la web y de los actos jurídicos pertinentes. Preparar una oferta inicial de colaboración explícita que conecte el conocimiento abierto con necesidades reales, investigación aplicada, transferencia, aprendizaje y alianzas, sin anticipar servicios, financiación ni compromisos que no estén acreditados o autorizados.

1. Diagnosticar antes de intervenir: distinguir hallazgos confirmados, advertencias, restricciones y riesgos no evaluados.
2. Aprovechar evidencia ya obtenida; solicitar únicamente la evidencia faltante, no repetir matrices acumulativas por defecto.
3. No actualizar dependencias indiscriminadamente, ni emplear correcciones forzadas de npm. Justificar cada cambio y validar solo lo afectado.
4. Preservar el candidato aceptado y la trazabilidad; cualquier correctivo tendrá rama/corte identificable y autorización de integración.
5. Evitar consumo innecesario de créditos y seguimiento automatizado continuo. Dirección puede lanzar y consultar las ejecuciones; informes y decisiones se registran en GitHub. Codex no es obligatorio.
6. No activar contacto, habilitar legal para producción, promover Libro a distribución, promocionar main, contratar servicios, transferir dominios ni publicar sin las autorizaciones correspondientes. La vista privada y el artefacto publicable son distintos. No publicar el dist de revisión privada.
7. Inventariar y documentar derechos propios y de terceros, aportaciones creativas humanas, licencias y divulgaciones anteriores. No solicitar registros, asumir titularidad, declarar patentabilidad ni divulgar nuevos detalles potencialmente protegibles sin decisión específica. La protección de activos propios debe ser compatible con la investigación abierta y el régimen aprobado en PT2.6.
8. La nueva identidad se implementará de forma controlada, no mediante sustitución global indiscriminada. Preservar el significado científico y editorial, las fuentes autorizadas y los identificadores históricos o técnicos necesarios. La denominación seleccionada y los diseños no se divulgarán por esta revisión documental pública antes de decisión expresa sobre su difusión y protección.
9. Distinguir marca pública, programa de investigación, actividad económica, operador jurídico y titularidad de activos. No constituir entidades, transferir derechos, contratar ni asumir obligaciones fiscales o societarias por una preferencia nominal, gráfica o de dominio. El modelo jurídico se decidirá atendiendo a los fines y actividades reales, la financiación, los riesgos y los criterios de gobernanza, con asesoramiento especializado cuando proceda.
10. Distinguir contribución abierta, cooperación científica y eventual colaboración financiada. No presentar el potencial de una aplicación como evidencia de eficacia, el demostrador como producto comercial ni el ecosistema como capacidad operativa acreditada; no publicar tarifas, paquetes comerciales cerrados, promesas de resultados, captación de inversión ni mecanismos financieros sin decisiones específicas. Conservar la independencia científica, la apertura, las condiciones de reutilización y el acceso al conocimiento.

## 3. Actuaciones que pueden prepararse sin los datos pendientes

| Ref. | Actuación | Prioridad | Entregable / criterio de terminación |
|---|---|---|---|
| PRE-01 | Auditoría técnica de seguridad, dependencias y avisos de compilación | Alta | Inventario de avisos y alertas, alcance runtime/desarrollo, análisis de aplicabilidad, riesgos y propuesta de correctivos focalizados. Confrontar informes npm audit del corte exacto; distinguir deprecaciones y otros avisos de vulnerabilidades. |
| PRE-02 | SEO, metadatos, sitemap, indexación y paridad ES/EN | Alta | Inventario de títulos, descripciones, canonical/hreflang, rutas e indexabilidad, sitemap y robots; distinguir revisión privada de futura producción. Determinar qué puede verificarse localmente y qué depende del dominio final. |
| PRE-03 | Rendimiento y optimización de recursos | Alta | Baseline reproducible, páginas representativas, tamaños de recursos, imágenes, fuentes, scripts e índice de búsqueda; identificar cuellos de botella y correctivos justificados. Medición final en infraestructura real pendiente de disponer de ella. |
| PRE-04 | Accesibilidad y reservas acumuladas | Alta | Inventario de reservas pendientes, estrategia de verificación humana focalizada (contraste, teclado, foco, tecnologías asistivas y dispositivos físicos), evidencias existentes y resultados pendientes. No declarar certificación global sin evidencia. |
| PRE-05 | Infraestructura, hosting y dominio | Alta | Requisitos, alternativas, costes y condiciones a evaluar, decisión de ubicación/dominio y administración, HTTPS, DNS, configuración de seguridad, observabilidad, privacidad y mecanismo de despliegue. Mantener independencia organizativa exigida por el Plan Maestro. Coordinar con PRE-09, PRE-10 y PRE-11 la decisión de dominio, su titular y el operador de infraestructura. Sin contratación ni despliegue automático. |
| PRE-06 | Procedimiento de despliegue, promoción y reversión | Alta | Runbook reproducible: origen exacto del código y editorial, permisos, artefacto publicable, validación de gates, secretos fuera del repositorio, promoción a main, despliegue, comprobaciones y rollback. Ensayo solo si se autoriza; no crear/desplegar una release pública. |
| PRE-07 | Mantenimiento y actualización de contenidos | Media | Reconciliar procedimientos existentes (Libro, investigación, Lecturas, MOI, demostrador, legal y contacto), roles, revisión, publicación, evidencias, incidencias, backups y periodicidad. Evitar duplicar documentación canónica existente. |
| PRE-08 | Expediente final de autorización de publicación | Alta | Matriz de reservas y gates, manifiesto del artefacto publicable, comprobaciones proporcionales, decisiones, responsabilidades, acta de aceptación y autorización de publicación por Dirección. Puede prepararse el esquema mientras se esperan datos; no puede cerrarse sin resolver o delimitar y aceptar las condiciones pertinentes. |
| PRE-09 | Protección y gobernanza del patrimonio intelectual e industrial de TGCV | Muy alta | Inventario y matriz de activos, autoría/titularidad y licencias; análisis de marcas, obras, software, diseños e invenciones; expediente probatorio y estrategia de registro priorizada, compatible con PT2.6. Decisiones de protección y alcance público antes de nuevas divulgaciones pertinentes; cada solicitud requiere autorización expresa y, en su caso, asesoramiento especializado. |
| PRE-10 | Evolución de identidad y migración transversal de la marca pública | Muy alta | Decisión estratégica aprobada; identidad gráfica y criterios de denominación ES/EN validados; inventario de activos y matriz de sustituciones semánticas; candidata migrada coordinadamente con las fuentes editoriales y científicas autorizadas; reconciliación documental, verificación visual, funcional y editorial y gate de identidad para PRE-08. Coordinación temprana con PRE-09. |
| PRE-11 | Modelo jurídico, societario, económico y de gobernanza | Muy alta | Comparativa de formas jurídicas y escenarios de financiación y evolución, identificación del operador y titulares, matriz de riesgos/derechos/gobernanza y propuesta de decisión de Dirección con contraste jurídico-fiscal. Definir los datos y responsabilidades aplicables al lanzamiento, sin presumir la constitución de entidad alguna. |
| PRE-12 | Preparación de la oferta inicial y activación de la colaboración | Alta | Propuesta de valor y destinatarios, modalidades de colaboración caracterizadas y priorizadas según madurez, revisión del recorrido web ES/EN y documentación canónica, dossier institucional, procedimiento interno de recepción y evaluación, condiciones jurídicas y económicas y gate de alcance/disponibilidad para PRE-08; no implica activar contacto ni vender servicios. |

Las referencias PRE no se lanzan por este documento: deberán acordarse alcance, evidencia y ejecución antes de cada actuación. PRE-01 es el primer lote recomendado. PRE-02 a PRE-04 constituyen el diagnóstico técnico complementario; PRE-05 y PRE-07 pueden prepararse en paralelo una vez delimitado el diagnóstico, y PRE-06 depende de las decisiones de infraestructura y del contrato de artefacto. PRE-08 se prepara desde el principio como expediente vivo y culmina al converger todas las condiciones. PRE-09 puede comenzar en paralelo con PRE-01 cuando Dirección autorice la reanudación, con prioridad temprana para búsqueda/estrategia de marca y evaluación de divulgaciones y posible patentabilidad. Su inventario y diagnóstico no requieren esperar a los datos jurídicos/contacto definitivos, pero las solicitudes sí podrán depender de la titularidad, identificación y decisiones legales correspondientes. PRE-09 aporta a PRE-08 el dictamen de derechos y protección aplicable; no impone el registro universal ni el bloqueo automático de la publicación de todos los activos. PRE-10 se incorpora como línea prioritaria de prepublicación: el inventario y los fundamentos de diseño pueden adelantarse en paralelo con PRE-01 y PRE-09 cuando se autoricen; las decisiones de nombre y signos, protección y alcance público preceden a la migración definitiva y su difusión. PRE-02, PRE-03 y PRE-04 pueden diagnosticar la línea base anterior, pero su validación final y el manifiesto PRE-08 deben referirse al candidato efectivamente migrado; no repetir íntegramente evidencia no afectada. PRE-11 puede comenzar en paralelo con PRE-09 y PRE-10 una vez autorizado: su análisis preliminar no requiere los datos jurídicos definitivos. La decisión que identifique al operador y el modelo aplicable al lanzamiento debe preceder a la formalización del corpus legal y contacto, a los actos de contratación o registro que dependan de un titular y a la recepción final PRE-08. PRE-05, PRE-09 y PRE-10 pueden preparar sus diagnósticos y propuestas en paralelo, sin realizar esos actos anticipadamente. PRE-12 puede preparar el inventario de capacidades, la propuesta editorial y el procedimiento interno en paralelo con PRE-09, PRE-10 y PRE-11, una vez autorizado. Sus condiciones de oferta y recepción dependen de la madurez real, derechos, operador, recursos y privacidad; la revisión de la web se coordinará con la candidata de identidad definitiva, y su alcance autorizado convergerá en PRE-08.

## 4. Actuaciones condicionadas y puertas de decisión

| Actuación | Dependencia / condición | Situación |
|---|---|---|
| Formalización del corpus legal | Identificación del operador y responsables aplicables (PRE-11), datos jurídicos definitivos, reservas R02–R09 y aprobación de condiciones | Bloqueada hasta información y autorización |
| Activación del formulario de contacto | Datos, canal de recepción, configuración y condiciones de privacidad | Bloqueada hasta información y autorización |
| Publicación del Libro | Autorización editorial específica y verificación de alcance/derechos; no confundir PREVIEW_ONLY con publicación | Puerta editorial independiente |
| Patrimonio intelectual e industrial (PRE-09) | Identificación del titular, derechos, licencias, búsqueda de antecedentes y decisión sobre las modalidades que procedan; evaluar divulgaciones previas y futuras | Diagnóstico adelantable; solicitudes y divulgaciones sujetas a decisión expresa. No se presume que todas las obras requieran inscripción previa. |
| Evolución de identidad (PRE-10) | Identidad estratégica aprobada; validación del sistema gráfico y criterios nominales ES/EN, decisión de protección y difusión coordinada con PRE-09, autorizaciones de las fuentes editorial/científica y aceptación de la candidata migrada | Planificada; ejecución y divulgación no autorizadas por este documento |
| Modelo jurídico y de gobernanza (PRE-11) | Evaluación de alternativas, financiación, operador, titulares y responsabilidades, y decisión de Dirección sobre el régimen aplicable al lanzamiento; contraste especializado cuando corresponda | Análisis planificado; sin forma jurídica elegida, constitución, transmisión ni contratación autorizadas |
| Oferta inicial y activación de la colaboración (PRE-12) | Propuesta y modalidades aprobadas para el alcance real de lanzamiento, reconciliación de Copy/Experience, madurez, disponibilidad y derechos contrastados, condiciones y operador definidos según PRE-09/11; identidad y contenidos coordinados con PRE-10. Contacto y contratación requieren sus propias condiciones y autorización. | Planificada; definición editorial y operativa adelantables; sin oferta contractual, captación de fondos, canal operativo ni ejecución comercial autorizados |
| Promoción a main | Aceptación de candidata publicable, procedimiento y autorización expresa | No autorizada |
| Publicación efectiva | Infraestructura, gates aceptados y autorización final de Dirección | No autorizada |

La candidata publicable deberá excluir cualquier contenido o función que carezca de autorización, según la decisión de alcance adoptada. No debe transformar una revisión privada en publicación por accidente. Las referencias externas no verificadas en la auditoría privada y las reservas de derechos, independencia organizativa e infraestructura se incorporarán al expediente PRE-08.

## 5. Secuencia propuesta

```mermaid
flowchart TD
    A["Desarrollo completado: 46/46 WP<br/>Web integrada conforme"] --> B["PRE-01 a PRE-04<br/>Diagnóstico técnico: seguridad, SEO, rendimiento y accesibilidad"]
    A --> M["PRE-11<br/>Análisis jurídico, societario, financiación y gobernanza"]
    M --> N["Decisión de operador y modelo jurídico aplicable<br/>Titularidad y responsabilidades"]
    N -. "Condición para actos de registro o contratación" .-> Q
    N -. "Titular y operador para dominio e infraestructura" .-> E
    N --> F
    N --> H
    A --> P["PRE-09<br/>Inventario, titularidad, marcas y evaluación de invenciones"]
    P --> Q["Decisiones de protección y alcance público<br/>Registros solo cuando procedan y sean autorizados"]
    A --> V["PRE-10<br/>Identidad estratégica aprobada; inventario y diseño gráfico"]
    V --> W["Validación de identidad y criterios ES/EN"]
    Q --> W
    W --> X["Migración coordinada y documentación canónica<br/>Solo con alcance autorizado"]
    X --> Y["Validación focalizada de identidad y candidato migrado"]
    B -. "Reutilizar diagnóstico y evidencia" .-> Y
    Y --> H
    A --> O["PRE-12<br/>Propuesta de valor y preparación de colaboración"]
    O --> R["Reconciliación editorial; condiciones y alcance de colaboración"]
    N -. "Operador y condiciones" .-> R
    Q -. "Derechos y límites" .-> R
    W -. "Identidad y criterios ES/EN" .-> R
    R --> H
    Q --> H
    Q -. "Reconciliar derechos y licencias" .-> F
    B --> C["Correctivos justificados<br/>Solo si se autorizan y con validación focalizada"]
    B --> D["PRE-05 y PRE-07<br/>Infraestructura y mantenimiento"]
    D --> E["PRE-06<br/>Procedimiento de promoción, despliegue y reversión"]
    L["Datos jurídicos y de contacto<br/>Pendientes; pueden avanzar en paralelo cuando estén disponibles"] --> F["Aprobación legal y decisión sobre contacto"]
    G["Puerta editorial del Libro<br/>Autorización específica o exclusión del alcance público"] --> H
    C --> H["PRE-08<br/>Candidata publicable, manifiesto y recepción"]
    E --> H
    F --> H
    H --> I["Autorización de Dirección"]
    I --> J["Promoción a main"]
    J --> K["Publicación y comprobaciones de servicio"]
    B -. "Preparar expediente desde el inicio" .-> H
```

**Lectura del diagrama:** el desarrollo está cerrado. El diagnóstico no obliga a modificar; si no existen correctivos justificados, se documenta expresamente. Infraestructura y mantenimiento pueden prepararse mientras se resuelven datos y puertas independientes. PRE-09 es transversal y se inicia tempranamente en paralelo; sus decisiones alimentan el corpus legal y la recepción PRE-08. PRE-10 preserva la línea base aceptada, coordina decisiones sobre signos distintivos con PRE-09 y converge en una candidata final coherente antes de PRE-08. PRE-11 discurre en paralelo: sus resultados condicionan la identificación del operador responsable y titulares, la formalización legal, los actos de registro o contratación que los requieran y la aceptación final. No presupone que una sociedad nueva sea requisito para publicar; sí exige una decisión sobre el régimen y las responsabilidades reales del lanzamiento. PRE-12 se puede preparar en paralelo con los diagnósticos; su propuesta editorial y operativa se concilia con las decisiones de identidad, derechos y operador, sin desplazar la colaboración abierta ni habilitar contacto por sí misma. PRE-08 verifica el alcance de oferta que se autorice para el lanzamiento. La auditoría inicial de PRE-02 a PRE-04 puede avanzar en paralelo, pero los resultados afectados por el cambio de identidad se contrastan con la candidata definitiva. La evaluación de posibles invenciones debe preceder a nuevas divulgaciones que puedan afectar a la novedad. No hay paso automático desde recepción privada a publicación; cada condición se documenta, resuelve o delimita bajo autorización antes de avanzar.

## 6. Primer lote propuesto: PRE-01

Recuperar los informes existentes de la última compilación privada del candidato exacto, sin relanzar el build ni ejecutar pruebas:

- `private-manifest.json` y `link-audit.json`;
- `npm-audit.json` y `npm-audit-runtime.json`;
- avisos de compilación disponibles, y si procede el manifiesto del Libro y las decisiones técnicas anteriores.

Identificar dependencias directas y transitivas, diferencias entre desarrollo/runtime, explotación o exposición aplicable, versiones compatibles y acciones que requieran justificación. No interpretar automáticamente el recuento npm audit como vulnerabilidades explotables de la web publicada. Recoger cualquier resultado no disponible como pendiente; elaborar inventario y propuesta priorizada antes de autorizar cambios. Sin seguimiento continuo de runs ni Codex por defecto.

## 7. PRE-09 · Protección y gobernanza del patrimonio intelectual e industrial

### 7.1. Alcance y distinciones

La web es un vehículo de presentación y divulgación del patrimonio de TGCV, no una unidad registral que proteja automáticamente todo lo que contiene. En España, las obras originales protegibles generan derechos de autor por su creación; su inscripción en el RPI es voluntaria y tiene valor probatorio. El registro de marcas tiene régimen distinto. Las ideas, teorías, principios, métodos y algoritmos abstractos no se monopolizan por derechos de autor; se analiza su expresión original y, separadamente, si una invención técnica cumple los requisitos de patentabilidad. El diagnóstico no sustituye al asesoramiento jurídico especializado.

### 7.2. Inventario preliminar y prioridad orientativa

| Grupo | Activos TGCV | Tratamiento a estudiar | Prioridad |
|---|---|---|---|
| Identidad | TGCV y su identidad histórica, nueva denominación seleccionada por Dirección, logotipo, isotipo y demás signos gráficos por validar | Marca denominativa y figurativa, antecedentes, distintividad y alcance territorial; clases 9, 41, 42 y 16 solo como hipótesis por productos/servicios efectivamente previstos | Muy alta |
| Patrimonio científico y editorial | Libro Valor Transformacional y traducciones ES/EN, documentos científicos originales, textos teóricos y metodológicos, investigación propia | RPI: obras científicas/literarias y derivadas cuando proceda; valorar expedientes separados y derechos de cada versión | Muy alta / alta |
| Patrimonio tecnológico | Demostrador Integrado TGCV, Full Chain, VALUE, ValueLabOS según madurez, Playground TGCV, MOI, componentes y herramientas propias de la web | RPI: programas originales identificados por versión y autonomía; memoria técnica y documentación preparatoria. Diferenciar código propio de dependencias y licencias | Alta |
| Catálogos y datos | Catálogo MOI, colecciones y bases de datos originales | Examinar originalidad de estructura/selección y, si procede, protección específica del fabricante de base de datos, sin atribuir derechos sobre datos ajenos | Alta / evaluable |
| Patrimonio didáctico y gráfico | Guías, Lecturas, textos web, ilustraciones, diagramas, esquemas e iconografía original | RPI: obras originales, individualmente o en colecciones documentadas; verificar autoría, procedencia y derechos de reutilización | Media |
| Interfaces | Apariencia de interfaces propias y elementos gráficos distintivos | Evaluar diseño industrial si concurren requisitos; distinguirlo de funcionalidad, ideas y componentes de terceros | Evaluable |
| Posibles invenciones | Desarrollos computacionales singulares que pudieran aportar una contribución técnica inventiva | Evaluación cualificada de patentabilidad y estado de la técnica; no afirmar patentabilidad ni solicitar automáticamente. Revisar divulgaciones previas en GitHub, artículos, repositorios y presentaciones; preservar la confidencialidad de nuevos detalles pendientes de decisión | Muy alta y temprana |

La prioridad no confirma que un activo sea registrable ni que la titularidad corresponda a una persona o entidad concreta. El registro de la web como conjunto de obras originales aportadas puede ser complementario; no sustituye a la estrategia de activos.

### 7.3. Lotes propuestos

| Ref. | Actuación | Entregable |
|---|---|---|
| PRE-09.1 | Inventario y clasificación | Registro de activos con identificación, versión/SHA, clase de protección candidata, autoría, titulares acreditados, procedencia, licencias, divulgaciones y evidencias |
| PRE-09.2 | Titularidad y gobernanza | Matriz de derechos propios, contribuciones, cesiones/contratos si proceden, licencias de código abierto, contenidos/datos/activos de terceros y restricciones; reconciliación con PT2.6 |
| PRE-09.3 | Estrategia de protección | Búsqueda de antecedentes de marca, incluida la nueva denominación y los signos propuestos en PRE-10; examen de posibles invenciones y divulgaciones; selección justificada de obras, software, diseños y signos prioritarios, alcance territorial y costes. Consultar a especialista cuando proceda |
| PRE-09.4 | Expedientes probatorios y registrales | Paquetes de evidencias, versiones estables, memorias, diagramas, documentación de intervención creativa humana, código propio y documentación exigible por modalidad. Preparación no equivale a presentación; solicitudes únicamente autorizadas |
| PRE-09.5 | Integración con prepublicación | Dictamen de derechos, atribuciones y licencias para el corpus legal, Libro y candidata publicable. Registrar decisiones de presentar, aplazar, descartar o adoptar otras medidas, y trasladar las reservas a PRE-08 |

### 7.4. IA, ciencia abierta y titularidad

Documentar la aportación humana efectiva en la concepción, diseño, arquitectura, selección, revisión, transformación creativa y dirección del proyecto. No atribuir automáticamente autoría o registrabilidad a resultados generados por IA ni incluir código o activos de terceros como propios. La trazabilidad y los SHA de GitHub son evidencias útiles, pero no sustituyen por sí solos la acreditación de titularidad ni un registro oficial. La inscripción de activos propios puede coexistir con licencias abiertas: preservar los derechos de terceros y las decisiones de apertura y reutilización de PT2.6.

### 7.5. Fuentes oficiales de referencia y condición temporal

- [Registro de la Propiedad Intelectual — registro voluntario y valor probatorio](https://www.cultura.gob.es/cultura/propiedadintelectual/la-propiedad-intelectual/preguntas-mas-frecuentes/registro.html).
- [Qué obras registrar](https://www.cultura.gob.es/cultura/areas/propiedadintelectual/mc/rpi/registro-obras/que-registrar.html), [programas de ordenador](https://www.cultura.gob.es/cultura/areas/propiedadintelectual/mc/rpi/registro-obras/como-registrar/progordenador.html) y [páginas web y obras multimedia](https://www.cultura.gob.es/cultura/areas/propiedadintelectual/mc/rpi/registro-obras/como-registrar/multimedia.html).
- [Ley de Propiedad Intelectual](https://www.boe.es/eli/es/rdlg/1996/04/12/1), [Ley de Marcas](https://www.boe.es/eli/es/l/2001/12/07/17/con), [Ley de Patentes](https://www.boe.es/buscar/act.php?id=BOE-A-2015-8328).
- [Localizador de marcas OEPM](https://consultas2.oepm.es/LocalizadorWeb/) y [criterios EUIPO para interfaces gráficas y diseño](https://guidelines.euipo.europa.eu/2318651/2395932/designs-guidelines/4-1-3-icons-graphic-graphic-works-or-symbols-logos-and-graphical-user-interfaces-and-the-like).

La revisión y cualificación definitiva se desarrollarán al autorizar PRE-09, comprobando la normativa y procedimientos vigentes y la situación específica de cada activo. No se ha realizado búsqueda de disponibilidad de marcas, examen de patentabilidad, auditoría de titularidad ni solicitud registral.

## 8. PRE-10 · Evolución de identidad y migración transversal

### 8.1. Decisión de Dirección · 2026-12-30

Dirección aprueba la nueva identidad denominativa pública del programa y la incorporación de su transición al plan de prepublicación. La denominación elegida es la referencia conceptual para el diseño; su literal se mantiene fuera de esta revisión pública hasta resolver con Dirección las condiciones de difusión y protección de PRE-09. No se presupone disponibilidad registral.

Se adopta la marca completa como referencia pública preferente; de utilizarse una forma abreviada o sigla, se reservará para casos funcionales justificados. Los criterios de presentación ES/EN, composición del logotipo y posible abreviatura, isotipo, favicon y tratamiento del descriptor se validarán en el expediente de identidad. El descriptor histórico podrá conservarse en el discurso científico o explicativo cuando aporte significado, sin imponer su presencia en la marca visual principal. Se conservarán como punto de partida la paleta cromática y las imágenes Hero ya aceptadas: las metáforas del río y el sendero de Home y Explora ofrecen continuidad entre dinámica sistémica y exploración transformadora.

La aprobación estratégica no valida un logotipo o isotipo definitivo, no modifica los activos existentes y no autoriza ejecutar la migración, publicar el nombre, contratar dominios, registrar marcas ni publicar la web o el Libro. El expediente gráfico anterior se conserva íntegro como antecedente. Los identificadores internos del programa y la documentación histórica no se renombran automáticamente.

### 8.2. Lotes propuestos

| Ref. | Actuación | Entregable / criterio de terminación |
|---|---|---|
| PRE-10.1 | Arquitectura de marca y alcance | Fijar denominación, uso de marca completa/abreviatura, descriptor, criterios ES/EN y nomenclatura de productos; coordinar evaluación y difusión con PRE-09. |
| PRE-10.2 | Diseño y validación de identidad visual | Propuestas de logotipo, isotipo, favicon y variantes necesarias; pruebas de legibilidad, escala, contraste, fondos claro/oscuro y consistencia con los Hero y colores; manual y activos fuente versionados tras aprobación humana. |
| PRE-10.3 | Inventario de impacto | Matriz por activo y fuente canónica: web principal, Starlight ES/EN, ilustraciones y diagramas, Libro, investigación, guías, MOI, Playground y Demostrador Integrado, contenidos y materiales divulgativos, metadatos/SEO, rutas y recursos compartidos. Clasificar cambios nominales, gráficos, semánticos y excepciones históricas o técnicas. |
| PRE-10.4 | Migración coordinada | Actualizar primero la fuente autorizada de cada elemento (incluidos Copy, Experience, Blueprint, Brief e identidad); coordinar los cambios de Libro con su rama editorial independiente y los científicos con sus autoridades. Implementar en una rama candidata identificable, preservando la línea base aceptada y los mecanismos de sincronización. No alterar resultados, fórmulas, evidencia o identificadores por mera sustitución textual. |
| PRE-10.5 | Validación y aceptación | Barrido de ocurrencias con excepciones justificadas; revisión ES/EN, visual y funcional de páginas e ilustraciones afectadas, cobertura clara/oscura y responsive; comprobación de accesibilidad y navegación/buscador/enlaces/rutas, publicación y metadatos afectados, build y pruebas focalizadas cuando se autoricen. Verificar fuentes canónicas, fidelidad del Libro aplicable y paridad editorial. |
| PRE-10.6 | Reconciliación y gate de publicación | Inventario final, manifiesto del candidato exacto, evidencias, reservas y excepciones aprobadas, decisión de protección/difusión e identidad validada. Trasladar a PRE-08; no promover ni publicar por este lote. |

La migración afecta a identidad pública, presentación y referencias nominales; no autoriza cambios científicos ni una promoción editorial del Libro. Las referencias nominales en manuscritos, publicaciones, citas y objetos con versión deberán conservar la atribución y trazabilidad que procedan. Determinar redirecciones o ajustes de URL solo cuando sean necesarios; verificar que no se rompen enlaces, anclas, DOI ni contratos de navegación. La evaluación de marca y derechos se coordina con PRE-09 y las decisiones técnicas con PRE-01 a PRE-08.

## 9. PRE-11 · Modelo jurídico, societario, económico y de gobernanza

### 9.1. Reflexión estratégica y alcance

La evolución de identidad pública abre la posibilidad de articular bajo una misma marca un programa de investigación, un ecosistema de conocimiento y actividades de transferencia, formación, desarrollo tecnológico y servicios. La elección de marca o extensión de dominio no determina la forma jurídica. Deben distinguirse cuatro planos: identidad pública, misión científica y editorial, actividad económica y entidad u operador responsable. La denominación social, la marca y el nombre comercial pueden ser diferentes. El marco inicial de evaluación será el español, sin prejuzgar opciones territoriales ni el modelo final.

El objetivo es preservar la independencia científica, la apertura y el régimen de reutilización aprobado en PT2.6, asegurar la continuidad del programa y evaluar vías sostenibles de financiación. Distinguir ingresos por servicios, formación, licencias y proyectos, financiación de investigación y cooperación, ayudas, patrocinios, donaciones y mecenazgo; examinar elegibilidad y tratamiento de cada fuente, no presumir ventajas fiscales o ayudas por la mera forma jurídica. Cuantificar cargas, riesgos, costes de constitución y mantenimiento, fiscalidad y obligaciones según los escenarios reales, sin inventar cifras o previsiones.

### 9.2. Alternativas a contrastar

| Alternativa | Encaje orientativo | Condiciones y cuestiones a evaluar |
|---|---|---|
| Persona física / empresario individual | Fase inicial de alcance limitado, si resulta jurídicamente adecuada al servicio y actividad reales | Identificación del operador, obligaciones fiscales y de seguridad social, exposición patrimonial, costes y condiciones de continuidad. |
| Sociedad limitada unipersonal (SLU) | Hipótesis inicial si hay un único promotor y se prevé una actividad económica sostenida | Separación patrimonial con los límites legales, control, administración, remuneración, contratación, financiación y titularidad/uso de activos. |
| Sociedad limitada (SL) | Hipótesis si se incorporan socios empresariales o inversores | Participaciones, acuerdos y derechos de socios, control y entrada/salida de socios, capitalización, riesgos y protección de la misión. |
| Asociación | Comunidad de miembros con fines compartidos y gobernanza participativa | Coherencia con los fines, participación y destino de resultados; capacidad de contratar y realizar actividades económicas vinculadas a la misión dentro del régimen aplicable. |
| Fundación | Preservación institucional a largo plazo de una misión científica, educativa o de interés general | Patrimonio afecto, financiación suficiente, gobierno por Patronato, obligaciones, Protectorado y sostenibilidad. La ley estatal presume suficiente una dotación de 30.000 euros; una inferior requiere acreditar su suficiencia. |
| Modelo híbrido | Posible evolución institucional y empresarial: investigación, patrimonio y divulgación, por una parte; servicios, tecnología y transferencia, por otra | Titularidades, independencia, acuerdos y licencias entre entidades, separación de cuentas y responsabilidades, financiación y conflictos de interés, sin duplicar estructuras si no existe necesidad. Las fundaciones pueden participar en sociedades dentro de los límites legales aplicables. |

No se selecciona una alternativa en esta revisión. Se estudiará de forma preferente la simplicidad de la primera etapa y la posible evolución a un modelo híbrido a medio/largo plazo, si el desarrollo y la financiación lo justifican. No se constituirá una asociación o fundación exclusivamente por expectativa de subvenciones o beneficios fiscales. Tampoco se inferirá de la adopción de una marca o de un dominio comercial la necesidad de crear inmediatamente una sociedad. Se podrá considerar la extensión .com como opción de dominio para una marca de alcance amplio, junto con extensiones complementarias, sin revelar ni consultar la denominación reservada en esta revisión y sin presumir disponibilidad o autorización de compra.

### 9.3. Titularidad, independencia y gobernanza

Evaluar quién será titular registral o contractual de la marca, dominios, patrimonio científico e intelectual ya desarrollado, Libro y traducciones, herramientas, software, metodologías y demás derechos de explotación. Distinguir autoría, titularidad, licencia, explotación económica, operador de la web y responsable de tratamientos de datos. No transferir automáticamente el patrimonio preexistente a una futura entidad: considerar alternativas de licenciamiento, cesión, aportación y custodia, con sus consecuencias jurídicas, fiscales y organizativas, y conciliarlas con PRE-09 y PT2.6.

El modelo propuesto deberá definir responsabilidades, independencia científica, reglas de decisión, criterios de colaboración y financiación, protección de activos, gestión de riesgos y conflictos de interés, continuidad y eventual incorporación de socios o miembros. Una separación institucional y comercial, si se adopta, requerirá instrumentos claros de coordinación, uso de marca y activos, contratación y contabilidad. La figura jurídica no altera por sí misma la validez científica ni convierte el programa en una institución académica acreditada.

### 9.4. Lotes propuestos

| Ref. | Actuación | Entregable / criterio de terminación |
|---|---|---|
| PRE-11.1 | Misión, actividades y escenarios de financiación | Catálogo de actividades abiertas y económicas, fuentes potenciales de ingresos y financiación, horizonte inicial y evolución, hipótesis y restricciones; análisis de viabilidad sin datos inventados. |
| PRE-11.2 | Comparativa jurídico-societaria | Matriz de alternativas en España: responsabilidad, control, constitución, costes, fiscalidad, contratación, subvenciones/mecenazgo según elegibilidad, obligaciones y escalabilidad; cuestiones para asesoramiento profesional. |
| PRE-11.3 | Titularidad y arquitectura de gobernanza | Matriz de activos, posibles titulares y licencias, operador responsable, responsabilidades y preservación de independencia; coordinación con PRE-09 y PRE-10. |
| PRE-11.4 | Decisión de Dirección y delimitación de implementación | Propuesta motivada de modelo inicial y de evolución, contraste jurídico-fiscal, requisitos, riesgos y decisiones pendientes. Aceptación de Dirección del operador y condiciones que procedan antes de cualquier acto de constitución, registro, contratación o transmisión sujeto a autorización. |
| PRE-11.5 | Integración con la prepublicación | Datos jurídicos aplicables al operador, titular y responsable de la web/contacto, reconciliación con corpus legal y PT2.6, derechos y licencias (PRE-09), identidad (PRE-10), dominio/infraestructura (PRE-05) y expediente final PRE-08. Delimitar alcance público si alguna actividad no puede habilitarse todavía. |

### 9.5. Referencias jurídicas de partida

- [OEPM — cuestiones básicas de marcas, nombres comerciales y denominaciones sociales](https://www.oepm.es/export/sites/portal/comun/documentos_relacionados/PDF/cuestiones_basicas_Marcas_y_NombComer.pdf).
- [Real Decreto Legislativo 1/2010 — Ley de Sociedades de Capital](https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544), arts. 1, 4 y 12–16.
- [Ley Orgánica 1/2002 — Derecho de Asociación](https://www.boe.es/buscar/act.php?id=BOE-A-2002-5852), arts. 5 y 13.
- [Ley 50/2002 — Fundaciones](https://www.boe.es/buscar/act.php?id=BOE-A-2002-25180), arts. 12 y 24; [Ley 49/2002 — régimen fiscal de las entidades sin fines lucrativos e incentivos fiscales al mecenazgo](https://www.boe.es/buscar/act.php?id=BOE-A-2002-25039).
- [Ley 34/2002 — servicios de la sociedad de la información y comercio electrónico](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758), art. 10, según actividad y aplicabilidad.

Estas referencias sirven para delimitar el análisis; la selección de forma, obligaciones, régimen fiscal y alcance territorial requerirá comprobar la normativa vigente y la situación efectiva y, en su caso, asesoramiento jurídico-fiscal especializado. No se ha constituido entidad, evaluado disponibilidad nominal o de dominio, validado titularidad ni decidido la financiación del programa.

## 10. PRE-12 · Preparación de la oferta inicial y activación de la colaboración

### 10.1. Propósito y orientación

Dirección considera conveniente que el lanzamiento público incluya una propuesta de colaboración explícita, evitando que el interés generado por el conocimiento y las experiencias carezca de un siguiente paso concreto. La web es la infraestructura de proyección pública del programa, no un catálogo comercial convencional. La oferta inicial debe formularse desde las necesidades de personas, organizaciones e instituciones y distinguir qué se puede explorar conjuntamente, qué capacidad existe efectivamente y qué iniciativas requerirían investigación, desarrollo, recursos o acuerdos adicionales.

El conocimiento abierto se conserva como núcleo. La financiación de investigación y cooperación, los proyectos de transferencia, las alianzas institucionales, el desarrollo de capacidades y la eventual explotación selectiva de tecnología son líneas a evaluar para la sostenibilidad económica del programa, no prestaciones ni resultados garantizados. Su modelo de negocio, viabilidad, costes, fuentes de financiación y condiciones jurídicas se contrastarán con PRE-11 y con una estrategia específica de sostenibilidad posterior o paralela, sin aprobar aquí un modelo económico ni cifras comerciales.

### 10.2. Modalidades candidatas y encaje en Conecta

| Modalidad a caracterizar | Necesidad que podría abordar | Encaje principal en la arquitectura aprobada |
|---|---|---|
| Exploración de oportunidades de transformación | Comprender un reto e identificar perspectivas y posibilidades de transformación y construcción de valor | Aborda un reto real; Aplicación; MOI |
| Proyectos de investigación aplicada | Formular y contrastar preguntas en contextos concretos | Aborda un reto real / Contribuye al conocimiento; Investigación y Aplicación |
| Experimentación y desarrollo de soluciones | Explorar, desarrollar y evaluar instrumentos o capacidades en condiciones delimitadas | Aborda un reto real; Desarrollo tecnológico; Experimenta |
| Desarrollo de capacidades | Aprender, compartir métodos y diseñar experiencias de aprendizaje | Contribuye al conocimiento; Conocimiento y aprendizaje |
| Alianzas estratégicas | Cooperación científica e institucional, investigación patrocinada, innovación o transferencia sostenida | Impulsa el desarrollo de TGCV; transversal a los cuatro ámbitos |

Las modalidades no sustituyen las tres formas de acercamiento, los cuatro ámbitos de colaboración ni los cinco nodos de la visión del ecosistema. Son una posible concreción del recorrido existente. La investigación y la colaboración abierta seguirán accesibles y no se condicionarán a una relación económica. La tabla es una hipótesis de organización del trabajo, no el Copy definitivo ni una declaración de disponibilidad.

### 10.3. Reconciliación de la experiencia web y condiciones de activación

- Mantener la navegación principal de cinco destinos, la estructura aprobada de Conecta y el CTA de primer acercamiento. Valorar si la oferta se integra mediante enriquecimiento de bloques existentes o mediante un bloque específico, sin reiterar los ámbitos o nodos.
- Proponer una invitación breve en Home, modalidades y destinatarios en Conecta, y detalle de proceso, alcance, condiciones y principios en Starlight. Evaluar enlaces contextuales desde el MOI y el Demostrador Integrado sin duplicar contenidos, prometer resultados ni alterar las clasificaciones de potencial y madurez.
- Reconciliar antes de implementar [Conecta Copy v0.3](../../TGCV_WEB_CONECTA_COPY_v0.3.md), [Conecta Experience v0.3](../../TGCV_WEB_CONECTA_EXPERIENCE_v0.3.md), [estrategia de participación](../../TGCV_WEB_PARTICIPATION_ECOSYSTEM_v0.1.md), [detalle del ecosistema](../../TGCV_WEB_PARTICIPATION_DETAIL_COPY_v0.1.md), guía de contribución y demás fuentes afectadas. Estos documentos distinguen expresamente capacidades prospectivas de servicios operativos; sus condiciones vigentes se preservan hasta decisión y candidata específica. Mantener rigor científico, accesibilidad, ES/EN y licencias.
- Caracterizar destinatarios, necesidades, activos y madurez, responsables, capacidad de ejecución, disponibilidad y requisitos de colaboración. Definir qué información se puede publicar y qué conviene reservar a conversaciones cualificadas; no publicar precios, paquetes cerrados, compromisos de resultados ni oferta de inversión en el lanzamiento.
- Preparar un dossier institucional y un procedimiento de recepción, cualificación, delimitación, evaluación de viabilidad y eventual formalización de iniciativas. Proteger confidencialidad, datos personales, derechos y autonomía científica. Activar únicamente canales mantenidos, tras aprobación del operador, corpus legal, privacidad, seguridad y recursos. No asumir obligación de respuesta o aceptación automática.
- La identidad pública se coordinará con PRE-10 sin anticipar su difusión; las modalidades y acuerdos que puedan implicar tratamiento de datos, prestación, financiación, licencias o derechos requieren condiciones específicas y coordinación con PRE-09/11 y PT2.6. No contratar, captar fondos ni publicar por este documento.

### 10.4. Lotes propuestos

| Ref. | Actuación | Entregable / criterio de terminación |
|---|---|---|
| PRE-12.1 | Propuesta de valor y diagnóstico de capacidades | Destinatarios, necesidades, inventario de capacidades y límites, evidencia y madurez, priorización de modalidades de lanzamiento y dependencia de recursos. |
| PRE-12.2 | Diseño de la oferta y experiencia de colaboración | Reconciliación de Conecta, Home, Starlight, MOI, Experimenta y fuentes canónicas pertinentes; propuesta de Copy/Experience ES/EN sin duplicidad, con alcance editorial y recorridos a validar por Dirección. |
| PRE-12.3 | Preparación institucional y operativa | Dossier, criterios de cualificación, procedimiento de recepción y evaluación de iniciativas, responsabilidades y recursos, protección de información, derechos y condiciones de formalización; coordinación PRE-09, PRE-11 y PT2.6. |
| PRE-12.4 | Validación de candidata y gate de alcance | Propuesta de disponibilidad y límites aprobada, candidata específica si se autoriza, verificación editorial, funcional, responsive y accesibilidad ES/EN y actualización del expediente PRE-08. Si faltan condiciones, mantener el alcance prospectivo o excluir la función no habilitable; contacto requiere autorización separada. |

## 11. Control y reanudación

El documento queda custodiado para recuperar el trabajo cuando Dirección disponga de cuota y tiempo. Próximo paso: al reanudar, acordar y autorizar los diagnósticos iniciales de PRE-01, PRE-09, PRE-10, PRE-11 y PRE-12 según las dependencias, sin ejecutar solicitudes de registro, constitución, contratación, transmisión de derechos, migraciones definitivas ni divulgaciones. Reutilizar la compilación privada y evidencia ya existentes; corroborar el SHA de integración antes de trabajar. Las decisiones de cada lote y sus resultados se añadirán a los documentos canónicos pertinentes, sin alterar los cierres históricos.

**Estado al depósito v0.5:** se mantiene la aprobación estratégica de identidad y la planificación de PRE-11; se incorpora PRE-12 por conformidad de Dirección con la preparación de una oferta inicial de colaboración para el lanzamiento. No se aprueban condiciones comerciales, Copy definitivo, forma jurídica, modelo societario o de financiación ni se autoriza la ejecución de los lotes. No se han iniciado PRE-01, PRE-09, PRE-10, PRE-11, PRE-12 ni otros lotes, ni presentado solicitudes de registro, lanzado pruebas o modificado código, identidad gráfica, TRACK, main, corpus legal, contacto o infraestructura.
