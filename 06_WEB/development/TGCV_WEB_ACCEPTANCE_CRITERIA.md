# TGCV — Criterios de aceptación

## Decisión operativa vigente — DEC-PT0-CLOUD-004 (2026-12-11)

[Decisión aprobada por Dirección](work-packages/PT0/DEC-PT0-CLOUD-004.md). Arquitectura B vigente: Codex Cloud ingeniería y corrección; GitHub fuente de verdad; Actions navegador y control independiente; realimentación humana. Circuito autónomo PT0-TRANS-04B/C y PT0-C-MOUNT-CONTRACT-001 congelados, no bloqueantes para F1. Esta decisión prevalece sobre dependencias históricas contradictorias. R03 abierta, C01–C04 STOP, 7/11 despachos consumidos, cuatro reservados, API 0 USD reportado. PT0 pendiente de aceptación mínima por vía B; F1 no iniciada ni autorizada. Sin nuevos despachos ni cambios técnicos. Mantener todos los requisitos de calidad y aceptación.


## 2026-12-11 · Recepción PT0-CLOUD-NATIVE-POC-001 (no equivale a aprobación de Dirección)

**Evidencia comunicada y recepción documental:** [informe P01–P07](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md), recuperado como declaración del ejecutor; logs temporales no depositados ni revisados independientemente. Codex Cloud: validaciones técnicas PASS, 8/8 unitarias; 0/3 motores Playwright con navegación efectiva y sandbox exigido. Chrome gestionado: fixture funcional/responsive/axe 6/6 PASS, sin integración CDP/Playwright acreditada y sin suite TGCV E2E ejecutada. Arquitectura A **no acreditada**; arquitectura B (Codex Cloud + GitHub Actions navegador + realimentación humana) **recomendada, pendiente de decisión expresa de Dirección**. La automatización avanzada PT0-C/R03 queda no bloqueante si se acepta B, pero R03 abierta y C01–C04 operativos en STOP. 7/11 despachos consumidos, cuatro reservados, ninguno nuevo; API 0 USD. Antes de F1 comprobar workflow navegador, disparadores, suite/a11y, procedimiento de informes y aprobación de puerta. No alterar main ni ejecutar Actions por recepción documental.


Candidato de consolidación documental integral · 2026-12-09

## 1. Aplicación

Validar cada paquete conforme a su ficha autorizada y referencia candidata: ejecución en Codex Cloud, ejecución auxiliar de pruebas de navegador mediante GitHub Actions cuando sea aplicable y autorizada, revisión y aceptación por dirección, consolidación y verificación remota. Validar cada paquete conforme a su alcance y realizar en F5 una revisión integrada de la versión candidata. La compilación correcta es necesaria, no suficiente. La aceptación corresponde a la dirección del proyecto. Mantener revisión privada hasta autorización expresa de publicación.

Cuando el paquete incluya intercambio, exigir identidad, alcance autorizado, privacidad, SHA-256 y recuperación por commit; TGCV-Exchange para temporales y TGCV-Evidence solo para custodia permanente. T04 acredita texto inocuo, no binarios voluminosos.

### 1.1 Aplicación al modelo operativo

El paquete autorizado es la unidad de trabajo. Codex Cloud realiza la ingeniería principal; GitHub Actions proporciona validación de navegadores y, cuando esté acreditado y autorizado, el circuito auxiliar de realimentación. El entorno local es un respaldo excepcional, de alcance mínimo y autorizado.

La aceptación exige resultados efectivos, revisión humana y verificación de la consolidación en GitHub. No equivale a autorización de publicación.

![Niveles de aceptación](figures/niveles-aceptacion.svg)

| Nivel | Condición de aceptación |
|---|---|
| Paquete | Entregables y controles de su ficha autorizada satisfechos |
| Subproyecto | Paquetes aceptados, integración y objetivos del subproyecto verificados |
| Versión integrada | F5 comprueba el conjunto de la web; publicación requiere autorización separada |

### 1.2 Acreditación del entorno

La validación de los tres navegadores está acreditada: 330 pruebas funcionales y 51 de accesibilidad superadas, ninguna fallida y 42 exclusiones justificadas. El aislamiento de Chromium se comprobó sin desactivar sus protecciones. Consultar [Work Packages, anexo A.1](TGCV_WEB_WORK_PACKAGES.md#a1-referencias-de-validación-de-navegadores) para referencias exactas y limitaciones de custodia.

La realimentación automática se acredita por etapas. B12 y CF03/B10 tienen dictámenes independientes en su alcance y la frontera conjunta C obtuvo PASS con credencial ficticia. C exige protección efectiva, permisos, transporte y conexión terminal acreditados. Integración en artefacto local sin escritura remota automática. Máximo siete despachos, tres consumidos y cuatro C reservados, 30 min, un intento y cero reintentos por caso, objetivo USD 10. Sin activación por defecto ni autorización de Fase 1. [Candidato operativo y matriz de puertas](work-packages/PT0/PT0-C-OPERATIONAL-INTEGRATION-001-REPORT.md).

[PT0-C-TRUST-CLOSURE-001](work-packages/PT0/PT0-C-TRUST-CLOSURE-001/README.md) define la matriz R01–R05, distingue el testigo J04 sin API de la verificación productiva y exige observar la conclusión terminal de ambos runs dentro de la ventana original. El criterio de intervención humana en el relevo permanece pendiente de decisión. C01–C04 STOP.

Corrección R01–R03 preparada para revisión independiente. Recibo económico firmado y verificado por el mediador, vínculo de caso y nonce con el workflow y consumo terminal, lanzador J04 con namespaces y testigos de egress. Pruebas focales PASS local; quedan fijación de la clave pública de Dirección, acreditación positiva del J04 aislado, R04 y R05. C01–C04 operativos siguen STOP. [Candidato corregido y pruebas](work-packages/PT0/PT0-C-OPERATIONAL-CORRECTION-001-REPORT.md).

Plus es la modalidad preferente de realimentación; Codex CLI en Actions con API de pago es auxiliar selectiva, acreditada y expresamente autorizada por paquete/caso. Páginas estáticas y detalle Starlight sin dependencia de API de pago; demás activos Plus por defecto. Playground y demostrador integrado son prioridades de eventual inversión, no autorización de gasto. No escalado automático a pago por fallo o cuota agotada. Retorno automático a Cloud no acreditado; distinguir intervención humana. No credenciales personales Plus en CI.

Aceptar cada paquete solo si respeta modalidad y presupuesto; estáticas y Starlight sin dependencia API. Evaluación económica PT0 mediante C01–C04 existentes: consumo, coste o estimación trazable, alternativas y limitaciones; no es puerta técnica adicional.

## 2. Dimensiones de validación

| Dimensión | Verificación |
| --- | --- |
| Técnica | Build, tipos, dependencias y errores de ejecución |
| Visual | Coherencia entre Astro, Starlight y demostradores |
| Responsive | Escritorio, tableta y móvil |
| Accesibilidad | WCAG 2.2 AA como objetivo |
| Rendimiento | Lighthouse y Core Web Vitals |
| SEO | Metadatos, indexabilidad, sitemap y enlaces |
| Editorial | Claridad, coherencia y ausencia de duplicidades |
| Científica | Fidelidad al Core, alcance y trazabilidad |
| Bilingüe | Correspondencia y redacción natural ES/EN |
| Seguridad | Dependencias, formularios y exposición de datos |
| Legal | Licencias, privacidad y atribuciones |
| Funcional | Recorridos completos y experiencias interactivas |

## 3. Criterios por subproyecto

**SP1.** Seis páginas principales revisadas, navegación coherente, contenido histórico seleccionado y reescrito con aprobación editorial, calidad y densidad comparables a Home, reutilización de componentes, responsive, rendimiento, SEO y accesibilidad. Home no alterada sin aprobación.

**Puerta PT1.1 → PT1.2.** Home ES y EN implementadas y aceptadas conforme al modelo Cloud-first; correspondencia editorial natural, componentes y estilos compartidos, rutas equivalentes y selector funcional en ambos sentidos, idioma del documento y metadatos correctos, navegación y enlaces disponibles verificados, destinos futuros identificados sin simular funcionalidad, compilación satisfactoria, revisión escritorio/tableta/móvil y accesibilidad, ausencia de regresiones visuales o funcionales en Home ES. Registrar evidencias y limitaciones, sin exigir implementación anticipada de demostradores o páginas futuras. Cada página PT1.2–PT1.6 debe superar aceptación ES/EN antes de iniciar la siguiente. Aceptación del candidato no equivale a autorización de publicación.

**SP2.** Starlight comparte identidad, colores, tipografía y navegación con Astro; fundamentos, investigación, libro, guías y legal accesibles. Capítulos revisados preservados; adaptación web, referencias cruzadas, diagramas y legibilidad comprobados. Definiciones no duplicadas; referencias principales enlazadas. Guía del demostrador aceptada tras SP4.

**SP3.** Todos los expedientes identificados en matriz y vinculados a fuentes originales. Cada ficha contiene:

| Campo | Contenido |
| --- | --- |
| Pregunta científica | Qué se investiga |
| Hipótesis o proposición | Qué se pretende contrastar |
| Método | Diseño experimental o analítico |
| Resultados | Qué se ha observado |
| Interpretación | Qué permiten concluir los resultados |
| Limitaciones | Qué no permiten concluir |
| Estado de evidencia | Nivel y alcance de validación |
| Reproducibilidad | Código, datos y procedimientos disponibles |
| Trazabilidad | Versiones, commits y artefactos de origen |

Verificar artefactos, resultados, alcance y trazabilidad. Interpretación científica aprobada; distinguir evidencia sintética, empírica, aceptación funcional y validación científica. Identificadores internos para trazabilidad, no denominación pública. Conforme a DEC-SP3-ARTIFACT-PUBLICATION-001, verificar destino público, enlace accesible y versionado, correspondencia e integridad de copias seleccionadas, permisos de publicación y ausencia de rutas locales expuestas; documentar limitaciones de acceso cuando no exista artefacto público autorizado. No exigir duplicación masiva ni confundir autorización de subida con despliegue web.

**SP4.** Playground breve y fiel al modelo, comparación antes/después e intervención comprensible; no confundir esquema con resultado real. Demostrador completo guiado, integrado en Experimenta, con guía Starlight y aceptación funcional. El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado. Comprobar recorrido único sin tránsito perceptible entre aplicaciones, continuidad de estado y trazabilidad de transformaciones, alternativas, decisiones y valor. Verificar que la especificación funcional aprobada relaciona fases VALUE y operaciones TGCV antes de desarrollar nuevas interacciones. Auditar código, dependencias, licencias, entradas, salidas y reutilización antes de integrar. Verificar correspondencia de paquete e interfaz antes de afirmar disponibilidad pública. No confundir reglas sintéticas con función científica canónica o predicción causal.

**Exploradores conceptuales de Learning (SP4).** Fuente canónica editorial: [TV_INTERACTIVE_RESOURCES_SPECIFICATION.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), rama strategy/transformational-value-learning, directorio 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/. Versión 1.0: TV-CE-001, TV-CE-002 y TV-CE-003 identificados y especificados; catálogo global y aprobación integral pendientes, sin código ejecutable recuperado ni implementación acreditada. Fijar revisión autorizada por paquete; SP2 autoridad editorial, SP4 implementación técnica. Verificar que cada recurso responde a una especificación editorial aprobada de TRANSFORMATIONAL VALUE, está vinculado a capítulos y objetivos didácticos, conserva significado y equivalencia ES/EN, funciona en Astro/Starlight y supera controles de interacción, accesibilidad y responsive. SP2 acepta fidelidad editorial y SP4 acredita implementación técnica; Dirección acepta el resultado. Identificar ejemplos didácticos como tales. No inventar el catálogo ni confundir una demostración con evidencia científica. El desglose de paquetes permanece provisional.

### 3.1 Aceptación de integración editorial SP2

<a id="aceptación-de-integración-editorial-sp2"></a>

Comprobar fuente canónica única, aprobación previa, referencia Git explícita, procedencia y trazabilidad de versión. Validar que las transformaciones técnicas preservan significado, estructura, alcance científico e integridad del contenido aprobado. Comprobar capítulos, traducciones, figuras, glosarios, referencias y recursos; navegación e índices Starlight, referencias cruzadas, notación matemática, diagramas, accesibilidad, diseño responsive y equivalencia ES/EN. Detectar discrepancias y generar informe de integración y validación antes de solicitar aceptación. No integrar borradores no aprobados, modificar fuente canónica desde web ni crear versiones editoriales competidoras. Verificar capacidad permanente de incorporar futuras versiones. La integración no autoriza publicación.

## 4. Cierre

### 4.1 Aceptación de PT0.7

<a id="aceptación-de-pt07"></a>

PT0.7 incluye una auditoría exhaustiva de los doce documentos de desarrollo y los dos AGENTS.md activos (14/14): estructura, integridad, coherencia normativa y operativa, referencias cruzadas, separación de estados históricos y vigentes, autorizaciones, continuidad independiente desde GitHub y correspondencia con la línea base técnica acreditada. Resolver discrepancias y verificar remotamente las correcciones antes de solicitar aceptación expresa de dirección y autorización de F1. La revisión documental anterior no sustituye este control.



Registrar pruebas y resultados reales, discrepancias y limitaciones. Resolver incumplimientos o someterlos a decisión explícita antes de cerrar. La validación integrada prepara una versión candidata, no autoriza despliegue público.

## 5. Aceptación PT0.1

Verificar acceso GitHub, rama y commit remoto, cinco maestros, carpetas históricas, estructura y dependencias Astro, AGENTS.md existentes, sincronización y compilación acreditadas en la ejecución histórica de PT0.1. Node compatible, dependencias instaladas correctamente, build salida 0 sin errores y árbol limpio. Registrar advertencias conocidas y asignar tratamiento a fase correspondiente sin resolver prematuramente. La línea base técnica no sustituye la aceptación visual PT0.6.

## 6. Equivalencia y reutilización SP4

Auditar motor Python, web, contratos, fixtures y pruebas. Verificar equivalencia funcional de la migración JS/TS/Astro antes de evolución funcional. Preservar Python como referencia; justificar tecnologías adicionales. Validar experiencia guiada, accesibilidad, fidelidad científica, rendimiento y revisión visual. No confundir presencia de archivos con funcionamiento o distribución verificados.

## 7. Integridad de artefactos y publicación

Consultar únicamente ubicaciones autorizadas en solo lectura. PT0.3 acredita localización, no integridad material; SP3 verifica cada artefacto. No seleccionar distribuciones Full Chain por nombre o prefijo de commit sin comprobar correspondencia.

Acreditar procedencia, identidad, integridad y correspondencia con manuscritos. Seleccionar material público conforme a permisos; registrar carencias sin inventar resultados ni repetir experimentos cerrados. Definir y aprobar licencias de investigación, contenidos y software, y guía pública de contribución antes de publicación.

### Aceptación de publicación organizativa

Comprobar selección autorizada, manifiesto, paridad ES/EN, reutilización de fichas por ID, enlaces públicos estables, trazabilidad a originales y ausencia de dependencia obligatoria de la cuenta personal o exposición de material restringido. Si la infraestructura organizativa aún no está aprobada o provisionada, registrar bloqueo de publicación sin declarar acreditada la independencia ni impedir desarrollo previo autorizado. No confundir aceptación editorial con autorización de despliegue. Véase [Plan Maestro §2.1](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#21-arquitectura-de-publicación-organizativa-y-selectiva).

### PT0-C · cierre independiente de cautelas TAR y STOP (estado documental)

**PT0-C-INTEGRATED-ACCEPTANCE-001 · revisión independiente (2026-12-11):** [dictamen final](work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-INDEPENDENT-REVIEW-001.md). Paquete [b2b572bd](https://github.com/jcarmonabastida-pixel/TGCV/tree/b2b572bd69b03eac986032849e0d11203ae6065e/06_WEB/development/work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-001) comprobado: cuatro SHA-256 PASS, inventario 11/11, objetos base 7/7, reconstrucción independiente de 11/11 blobs posteriores y árbol `43ed7475d54c1fce6621784ae1de7368ad380bc6` PASS. Las cautelas TAR exterior y semántica STOP se consideran resueltas **en diseño y pruebas locales**, no equivalen a ejecución positiva hospedada: parser USTAR/PAX con límites 128 MiB / 8192 cabeceras / 112 MiB payload / 32 MiB fichero, preflight sin extracción/ejecución y nueva verificación dentro de J04; Gate → registro canónico de admisión con digest/contexto → STOP `terminal_diagnostic` con `j04_positive_evidence=false` y evidencia de éxito separada. 28 Python y 4 JS PASS **reportadas por productor, no reejecutadas en revisión independiente**; Cloud bloquea correctamente `LAUNCH_APPARMOR`. **APTO condicionado para solicitar acreditación hospedada delimitada, NO autorización de publicación ni despacho; J04, Chromium, R03 siguen pendientes.** 6/10 despachos consumidos, 4 productores C reservados, 0 API real reportada, C01–C04 y publicación operativa STOP, PT0 abierto y F1 sin iniciar.

**Criterio restante:** ejecutar futuro testigo hospedado solo tras preflight de seguridad/coste y autorización independiente, con aislamiento J04, instalación offline y Chromium/seccomp efectivos, y comprobar identidad/nonce del recibo positivo. STOP no acredita J04; falta de STOP no acredita PASS. Los cuatro productores permanecen reservados.

## Anexo A. Controles técnicos de aceptación

### A.1 Entorno Cloud-first y navegador

Acreditar rama y SHA correctos, versiones y lockfile, aislamiento efectivo lectura/escritura/red, ausencia de exposición de credenciales, instalación reproducible, npm ci y npm run validate, descubrimiento y ejecución de pruebas aplicables, ciclo servidor, preview privada, recuperación íntegra de evidencias y continuidad independiente sin equipo local. Distinguir PASS, FAIL, BLOCKED y NOT RUN; ninguna prueba no ejecutada es PASS.

Aplicar [Plan Maestro, capítulo 9 y anexo A](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) y Codex Workflow capítulo 6. Para navegador: revisión estática del workflow y seguridad, instalación y lanzamiento seguro Chromium, Firefox y WebKit, nueve combinaciones de motor y dimensión, DOM, captura, axe efectivo, control positivo/restauración, suite A01–A08, resultados funcionales y exclusiones justificadas, informes estándar, SHA candidato y Run ID, limpieza y retención inicial siete días. Distinguir defecto de producto, infraestructura y cobertura. No exigir G01–G10 históricos ni declarar conformidad WCAG integral. Sandbox Chromium obligatorio, protecciones predeterminadas Firefox/WebKit, runner efímero, permisos mínimos, sin credenciales persistentes ni relajación global AppArmor. Revisar amenazas ante cambios de alcance, contenido no confiable o actualización de navegador. No reducir controles sin decisión expresa.

### A.2 Realimentación automática

**Control previo a acreditación hospedada J04 · PT0-C-INTEGRATED-RESOLUTION-001 (revisión independiente, 2026-12-11).** [Dictamen](work-packages/PT0/PT0-C-INTEGRATED-RESOLUTION-INDEPENDENT-REVIEW-001.md). El contrato Git superficial/completo y el árbol exacto del candidato se han contrastado independientemente y son aptos como preparación, pero no equivalen a ejecución positiva del worker. Antes de considerar R03 hospedado, comprobar expresamente que el TAR preanalizado por el runner confiable procede de la fuente revisada y está sujeto a límites efectivos de tamaño, número de entradas, enlaces y rutas; no ejecutar código de la propuesta durante esa fase. Interpretar la evidencia STOP `identity_verified` solo junto al resultado de la admisión GitHub previa. Exigir PASS real de namespaces, AppArmor, ausencia de credenciales, mounts readonly, instalación offline, Chromium y seccomp; mantener evidencia FAIL separada de prueba positiva. No relajar controles ni considerar esto autorización de publicación, Actions o API.


| Etapa | Condición verificable |
|---|---|
| Simulación local | S01–S14 PASS, coordinador determinista acotado, contrato validado, separación de responsabilidades, workflow y pruebas acreditados intactos, controles técnicos y sintaxis PASS, cero API, persistencia y relectura remota |
| A · LINUX-002 | Ubuntu 24.04, Codex CLI no interactivo, Bubblewrap de distribución y perfil AppArmor específico, V01–V08 (V05a/V05b y V06a/V06b: diez comprobaciones V efectivas) y D01–D08 (ocho comprobaciones D) efectivos; preservar restricción global, sin sudo, sin API real; H.1–H.3 cerrados, H.4 cerrado APTO (2026-12-09) |
| B | B01–B12 adaptados a Linux; cuatro jobs, defecto controlado FAIL, transferencia íntegra, corrección determinista, integración Git local, nuevo SHA y revalidación PASS; cero API; no acreditar escritura remota por inferencia |
| C | P01–P08, inferencia real, protección efectiva de API y red, límites e integración local/artefacto, aceptación humana; escritura remota solo si imprescindible y autorizada adicionalmente; ejecución y consumo condicionados |

Aplicar contratos J01–J04 y C01–C08 del maestro y web/AGENTS.md. J01/J04 sin API ni escritura Git; J02 sin sudo ni credenciales Git de escritura; J03 integración determinista sin agente ni API. Verificar identidad, procedencia, digest, esquema, tamaño, allowlist, pruebas y coordinador protegidos, SHA actual, deduplicación, límites y parada. PASS inicial omite corrección; PASS final exige aceptación humana. No reintentar sin autorización. Mantener Run workflow manual. Cada etapa exige revisión y aceptación antes de avanzar. DIAG-003 suspendido, preservar candidato y antecedentes, custodia pendiente. No reactivar macOS ni Landlock. No extrapolar aislamiento sintético a protección de credenciales reales.

#### Matriz de aceptación etapa B

| ID | Comprobación |
|---|---|
| B01 | Transferencia efectiva de artefactos entre runners |
| B02 | Identidad, procedencia e integridad mediante digest |
| B03 | Rechazo de artefactos ausentes o ajenos |
| B04 | Confinamiento Linux y ausencia de credenciales de escritura |
| B05 | Denegación de accesos fuera del perímetro autorizado |
| B06 | Rechazo de parches fuera de alcance |
| B07 | Integración Git local y generación de nuevo SHA |
| B08 | Detección de SHA concurrente u obsoleto |
| B09 | Deduplicación |
| B10 | Respeto de límites y condiciones de parada |
| B11 | PASS inicial omite corrección |
| B12 | Regresión S01–S14 |

Distinguir controles efectivos de simulaciones negativas; registrar evidencia y limitaciones por control. FAIL controlado → parche → nuevo SHA → PASS con pruebas intactas; PASS inicial omite J02. No acredita inferencia real ni escritura remota. Aceptación humana tras custodia y revisión.

### A.3 Preparación documental y fuentes

PT0.3 exige ocho controles resueltos, autoridad por ámbito, referencias exactas y carencias explícitas; localizar no acredita integridad material ni permisos efectivos. PT0.4 exige AGENTS raíz y web, ficha de diez campos e Initial Prompt reconciliados, preservación de instrucciones válidas y aceptación antes de activar. PT0.7 exige auditoría independiente 14/14 y aceptación expresa. No ejecutar diagnóstico F1 antes del cierre PT0.

### A.4 Referencias históricas

La [versión histórica íntegra](archive/2026-12-09/development/TGCV_WEB_ACCEPTANCE_CRITERIA.md) conserva los criterios específicos de PT0.1–PT0.7, CD1, PT0.5.6 y EXEC-004. Los procedimientos y autorizaciones consumidas no constituyen órdenes vigentes. Recuperar requisitos compatibles durante la auditoría de cobertura; consultar Technical Baseline, Work Packages y Development Progress. No ampliar EXEC-004.

Candidato pendiente de auditoría exhaustiva de cobertura y aceptación integral.

**PT0-C · Resolución integrada para revisión independiente.** Reproducción del defecto shallow con Git real, corrección en el fixture compartido y verificación del árbol antes de aprovisionar. Diagnóstico seguro por subfase, STOP diferenciado y pruebas locales PASS. R03 hospedada pendiente. C01–C04 STOP, cero nuevos despachos y cero API, 6/10 consumidos y cuatro productores reservados. [Paquete único](work-packages/PT0/PT0-C-INTEGRATED-RESOLUTION-001/README.md).

**PT0-C-TRUST-W-003 · Ensayo hospedado FAIL antes de J04.** Run 48796482215, intento 1, aprovisionamiento exterior y limpieza PASS. Diagnóstico `WITNESS_FIXTURE / SUBPROCESS / 128`; sin evidencia positiva de J04 o Chromium confinado, cero artefactos, reintentos y API. 6/10 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003-HOSTED-001.md).

**PT0-C-TRUST-W-003 · Candidato documental para revisión.** Reproducción Git local, diagnóstico de fases sin salida cruda y controles de evidencia J04 reforzados. La causa hospedada exacta de W-002 permanece indeterminada y R03 sigue sin acreditación positiva. Cero nuevos despachos o API. C01–C04 y publicación operativa STOP, 5/9 despachos, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003/README.md).

**PT0-C-TRUST-W-002 · Corrección npm PASS; acreditación J04 pendiente.** El único nuevo W (48789461959, intento 1) superó el aprovisionamiento y falló posteriormente con `CalledProcessError` sin fase interna identificada. Sin artefactos, reintentos ni API. 5/9 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP; Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-002.md).

**PT0-C-TRUST-W-001 · W ejecutado, J04 no ejecutado.** Aplicadas DEC-PT0-C-TRUST-W-RESIDUAL-001 y DEC-DEV-ADMIN-CONTINUITY-001. Rama auxiliar y árbol verificados, sin actividad inesperada visible antes del despacho. Run 48786842075, intento 1, FAIL antes de J04 por doble carga de `/dev/null` en la configuración npm. Cero artefactos, cero API y cero reintentos. 4/8 consumidos y cuatro productores reservados. C01–C04 STOP, publicación operativa STOP, Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Dictamen W](work-packages/PT0/PT0-C-TRUST-W-001.md).

**PT0-C-INTEGRATED-HOSTED-001 · Acreditación hospedada FAIL en montajes.** Run 48810972658, intento 1. Gate, fixture/TAR exterior y preparación PASS; worker detuvo en `WORKER_MOUNTS / REJECTED / NA`. Artefacto STOP verificado y vinculado a la admisión. Sin prueba positiva J04, sin reintentos ni API. 7/11 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, R03 abierta, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe y evaluación de viabilidad](work-packages/PT0/PT0-C-INTEGRATED-HOSTED-001.md).

**PT0-C · Cautelas de aceptación verificadas localmente.** Candidato único con TAR Git acotado y verificación exterior sin extracción, y STOP ligado al registro y digest de admisión con evidencia positiva J04 explícitamente falsa. 28 pruebas Python y cuatro comprobaciones JavaScript PASS; R03 hospedada pendiente. C01–C04 y publicación operativa STOP, 6/10 despachos consumidos, cuatro productores reservados, cero API, Plus preferente y USD 10. [Paquete consolidado](work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-001/README.md).
