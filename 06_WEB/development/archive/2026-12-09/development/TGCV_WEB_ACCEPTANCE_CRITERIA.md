# TGCV — Criterios de aceptación

## Estado operativo de realimentación — LINUX-002 (2026-12-09)

RA04–RA06 permanecen aprobados. Agente auxiliar objetivo: Codex CLI no interactivo con Bubblewrap y perfil AppArmor específico, en runner Ubuntu 24.04; Landlock heredado descartado. Resultado LINUX-002: **viabilidad documental favorable, preparación del candidato BLOCKED por checkout incorrecto**. Codex encontró checkout limpio en rama `work`/SHA `6d0c02b02fd1095ed309533a5798d76f0b5fa88e`, mientras rama autorizada remota `web/pt0-feedback-poc` apunta a `cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9`. `web/AGENTS.md` requiere verificar rama antes de operar. Sin archivos de LINUX-002, commit, push, Actions ni API. V01/V08 parciales locales, V02–V07 NOT RUN; ninguna prueba hospedada ni sandbox acreditados. DIAG-003 suspendido; custodia del parche anterior en sesión Cloud actual NO VERIFICADA. Proseguir solo con checkout limpio y switch seguro a rama técnica exacta; no ejecutar reset/clean/stash ni eliminar otros trabajos. Si faltan archivos históricos, registrar custodia como pendiente, sin reconstrucción inventada. Preparación permitida limitada a dos nuevos archivos `web/feedback-poc/linux/probe.sh` y `web/feedback-poc/linux/workflow.yml` (workflow inactivo). Una ejecución hospedada eventual requerirá autorización específica y límites RA05: 1 run, 1 job Ubuntu24.04, máximo10min, cero API, solo lectura y AppArmor global intacto. Los párrafos anteriores sobre macOS, Landlock y autorizaciones consumidas son históricos, no sustituyen este estado.


## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Antecedente RA04–RA05, anterior al resultado LINUX-001 y sustituido en la selección tecnológica por el estado operativo LINUX-002 anterior. Codex Cloud conserva ingeniería principal; GitHub Actions Ubuntu 24.04 ejecuta J01 validación, J02 agente auxiliar Codex CLI con Landlock inicialmente candidato, J03 integración determinista y J04 revalidación. J02 recibe copia aislada autorizada y devuelve diagnóstico/parche; sin sudo ni credenciales Git de escritura. Mantener AppArmor global intacto, protección de credenciales API, red y archivos, pruebas/coordinador protegidos, control SHA, alcance, límites, deduplicación y aceptación humana. Reutilizar C01–C03/C05–C08 sujetos a compatibilidad; sustituir C04 si se acredita Linux. Modalidad manual Run workflow permanece vigente; autonomía no acreditada ni activada por defecto.

### Plan operativo 4B aprobado inicialmente (antecedente técnico, selección de Landlock superada)
- A — PT0-FEEDBACK-LINUX-001: viabilidad, un job Ubuntu 24.04, una ejecución hospedada máxima 10 min, cero API, contents:read, checkout sin credenciales persistentes, sin reintentos. V01 versión fijada; V02 Landlock efectivo; V03 AppArmor global intacto; V04 elevación denegada; V05 escritura autorizada permitida y exterior denegada; V06 archivos protegidos y credenciales ficticias inaccesibles según perímetro; V07 red de comandos restringida; V08 compatibilidad no interactiva hasta donde permita prueba sin API. Usar mecanismo oficial de prueba de la versión elegida, sin sandbox propio. Distinguir cobertura de Landlock y controles complementarios; ausencia de credenciales reales no acredita protección de API real. PASS solo con evidencia efectiva de controles obligatorios; compatibilidad real con inferencia pendiente de C. Si mecanismo no disponible o control no acreditable, BLOCKED; no simular PASS. Si falla, evaluar Bubblewrap con perfil AppArmor específico, sin cadena diagnóstica ni relajación global.
- B — realimentación sintética distribuida: cuatro jobs Ubuntu, defecto controlado, FAIL, transferencia, corrección determinista, integración, nuevo SHA, revalidación PASS; sin API. Reutilizar B01–B12 adaptando B04/B05 a Linux; distinguir integración Git local de escritura remota acreditada.
- C — realimentación real: sustituir adaptador por Codex CLI, acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operación autónoma. Consumo y ejecución requieren autorización expresa separada.
- Cada etapa exige revisión y aceptación antes de avanzar. PT0 abierto; F1 no autorizado. DIAG-003 suspendido, sin activación ni nuevas correcciones; conservar candidato local, parches e históricos RO-001/DIAG-001/DIAG-002. Custodia permanente pendiente, artefactos siete días, revisión de sensibilidad antes de publicación.

### Siguiente paquete: preparación local A
Codex Cloud TGCV Web Solo yo, rama web/pt0-feedback-poc, base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Preservar candidato DIAG-003 fuera del nuevo diff; no borrar trabajo sin copia verificada. Verificar fuente oficial y versión exacta CLI, mecanismo de sandbox sin API, perímetro y controles; STOP si no soportado. Proponer lista cerrada de archivos nuevos bajo web/feedback-poc/linux/ y plantilla inactiva fuera de .github/workflows; no modificar históricos ni componentes aceptados. Pruebas sintéticas inocuas, manifiesto SHA256, resultados individuales PASS/FAIL/BLOCKED/NOT RUN, evidencia de identidad y configuración antes/después, sin secretos. Regresión existente, distinguir B12 histórico si falla; no modificarlo sin autorización. Entregar parche íntegro, hash, bytes, líneas, árbol previsto, estado local/remoto e índice real vacío. Dirección autoriza diseño y preparación del encargo; ejecución local por lanzamiento expreso de Codex, sin commit técnico, push, Actions, API, main, publicación ni ampliación de permisos. Activación hospedada requiere revisión independiente y autorización separada.

Las especificaciones macOS, autorizaciones consumidas y secuencias 4B anteriores conservadas a continuación son antecedentes históricos, no instrucciones vigentes. RA04–RA06 sustituyen exclusivamente la selección tecnológica y secuencia operativa de realimentación; restantes restricciones y contratos siguen vigentes.


## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Dirección aprueba RA04 y RA05. Codex Cloud conserva ingeniería principal; GitHub Actions Ubuntu 24.04 ejecuta J01 validación, J02 agente auxiliar Codex CLI con Landlock candidato, J03 integración determinista y J04 revalidación. J02 recibe copia aislada autorizada y devuelve diagnóstico/parche; sin sudo ni credenciales Git de escritura. Mantener AppArmor global intacto, protección de credenciales API, red y archivos, pruebas/coordinador protegidos, control SHA, alcance, límites, deduplicación y aceptación humana. Reutilizar C01–C03/C05–C08 sujetos a compatibilidad; sustituir C04 si se acredita Linux. Modalidad manual Run workflow permanece vigente; autonomía no acreditada ni activada por defecto.

### Plan operativo 4B vigente
- A — PT0-FEEDBACK-LINUX-001: viabilidad, un job Ubuntu 24.04, una ejecución hospedada máxima 10 min, cero API, contents:read, checkout sin credenciales persistentes, sin reintentos. V01 versión fijada; V02 Landlock efectivo; V03 AppArmor global intacto; V04 elevación denegada; V05 escritura autorizada permitida y exterior denegada; V06 archivos protegidos y credenciales ficticias inaccesibles según perímetro; V07 red de comandos restringida; V08 compatibilidad no interactiva hasta donde permita prueba sin API. Usar mecanismo oficial de prueba de la versión elegida, sin sandbox propio. Distinguir cobertura de Landlock y controles complementarios; ausencia de credenciales reales no acredita protección de API real. PASS solo con evidencia efectiva de controles obligatorios; compatibilidad real con inferencia pendiente de C. Si mecanismo no disponible o control no acreditable, BLOCKED; no simular PASS. Si falla, evaluar Bubblewrap con perfil AppArmor específico, sin cadena diagnóstica ni relajación global.
- B — realimentación sintética distribuida: cuatro jobs Ubuntu, defecto controlado, FAIL, transferencia, corrección determinista, integración, nuevo SHA, revalidación PASS; sin API. Reutilizar B01–B12 adaptando B04/B05 a Linux; distinguir integración Git local de escritura remota acreditada.
- C — realimentación real: sustituir adaptador por Codex CLI, acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operación autónoma. Consumo y ejecución requieren autorización expresa separada.
- Cada etapa exige revisión y aceptación antes de avanzar. PT0 abierto; F1 no autorizado. DIAG-003 suspendido, sin activación ni nuevas correcciones; conservar candidato local, parches e históricos RO-001/DIAG-001/DIAG-002. Custodia permanente pendiente, artefactos siete días, revisión de sensibilidad antes de publicación.

### Siguiente paquete: preparación local A
Codex Cloud TGCV Web Solo yo, rama web/pt0-feedback-poc, base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Preservar candidato DIAG-003 fuera del nuevo diff; no borrar trabajo sin copia verificada. Verificar fuente oficial y versión exacta CLI, mecanismo de sandbox sin API, perímetro y controles; STOP si no soportado. Proponer lista cerrada de archivos nuevos bajo web/feedback-poc/linux/ y plantilla inactiva fuera de .github/workflows; no modificar históricos ni componentes aceptados. Pruebas sintéticas inocuas, manifiesto SHA256, resultados individuales PASS/FAIL/BLOCKED/NOT RUN, evidencia de identidad y configuración antes/después, sin secretos. Regresión existente, distinguir B12 histórico si falla; no modificarlo sin autorización. Entregar parche íntegro, hash, bytes, líneas, árbol previsto, estado local/remoto e índice real vacío. Dirección autoriza diseño y preparación del encargo; ejecución local por lanzamiento expreso de Codex, sin commit técnico, push, Actions, API, main, publicación ni ampliación de permisos. Activación hospedada requiere revisión independiente y autorización separada.

Las especificaciones macOS, autorizaciones consumidas y secuencias 4B anteriores conservadas a continuación son antecedentes históricos, no instrucciones vigentes. RA04–RA06 sustituyen exclusivamente la selección tecnológica y secuencia operativa de realimentación; restantes restricciones y contratos siguen vigentes.


## Índice

- [1. Aplicación](#1-aplicación)
- [2. Dimensiones de validación](#2-dimensiones-de-validación)
- [3. Criterios por subproyecto](#3-criterios-por-subproyecto)
- [4. Cierre](#4-cierre)
- [5. Aceptación PT0.1](#5-aceptación-pt01)
- [6. Equivalencia y reutilización SP4](#6-equivalencia-y-reutilización-sp4)
- [7. Integridad de artefactos y publicación](#7-integridad-de-artefactos-y-publicación)
- [Anexo A. Controles específicos y antecedentes de PT0](#anexo-a-controles-específicos-y-antecedentes-de-pt0)

Establecer las condiciones verificables de aceptación de paquetes, subproyectos y versión integrada.

## 1. Aplicación

Validar cada paquete conforme a su ficha autorizada y referencia candidata: ejecución en Codex Cloud, ejecución auxiliar de pruebas de navegador mediante GitHub Actions cuando sea aplicable y autorizada, revisión y aceptación por dirección, consolidación y verificación remota. Validar cada paquete conforme a su alcance y realizar en F5 una revisión integrada de la versión candidata. La compilación correcta es necesaria, no suficiente. La aceptación corresponde a la dirección del proyecto. Mantener revisión privada hasta autorización expresa de publicación.

### 1.1 Aplicación al modelo operativo

La aceptación sigue DEC-PT0-CLOUD-003 y Plan Maestro §7.7. Codex Cloud ejecuta npm ci, validate y controles técnicos aplicables; Actions ejecuta Playwright y axe-core únicamente cuando el paquete requiera navegador. Para PT0 acreditar instalación y lanzamiento seguro de Chromium, Firefox y WebKit, página/DOM, captura y análisis axe efectivo, con referencia candidata y Run ID, informes estándar y limpieza. Una suite ausente o no ejecutada no es PASS. Distinguir PASS, FAIL y BLOCKED. No exigir G01–G10 del contrato histórico ni equiparar revisión estática con ejecución real. La aceptación exige revisión humana, editorial y científica cuando corresponda y relectura remota de maestros.

<a id="aplicación-al-modelo-operativo"></a>

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.



El modelo operativo de TGCV Web es híbrido Cloud-first (DEC-PT0-CLOUD-003). El paquete autorizado es la unidad de trabajo. PT0 comprende la preparación y acreditación del entorno; el diagnóstico inicial y el desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica por esta definición.

Antes de aceptar operatividad remota, acreditar rama correcta, versiones y lockfile, aislamiento efectivo lectura/escritura/red, ausencia de exposición de credenciales, instalación reproducible, validate, descubrimiento y pruebas aplicables, ciclo servidor, preview privada, recuperación íntegra de evidencias y continuidad independiente sin equipo local. Mantener todos los criterios existentes y distinguir evidencia histórica de nueva; ningún control no ejecutado es PASS. No declarar PT0 cerrado ni F1 iniciado.

Para PT0-TRANS-03 aplicar Plan Maestro §7.7 (contrato técnico, modalidades y suite A01–A08). Paso 3: npm ci, validate, descubrimiento de E2E y a11y, revisión estática del workflow y seguridad, candidato documentado. Paso 4: ejecución real segura en nueve combinaciones, DOM, captura, axe y control positivo/restauración, resultados funcionales y exclusiones justificadas. Distinguir defecto de producto, infraestructura y cobertura; no declarar conformidad WCAG integral. Informes estándar con retención inicial siete días, sin publicación.

C03.4 (run 48132749450) acredita sandbox efectivo mediante perfil específico, UID ordinario, PID anidado y seccomp; C03.5 (run 48134895690, job 147720644781) acredita full: 330/369 E2E y 51/54 a11y PASS, cero FAIL, 42 exclusiones justificadas (F18–F26 escritorio, F33–F34 tableta/móvil, A04 escritorio); A04 6/6 PASS. Candidato 8314cbf205619f75f4a2222a5835eefdd1cbdcff; workflow main 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Informes 16201093024 y 16200448566, retención siete días; metadatos y logs verificados, ZIP no inspeccionados. Véase Development Progress.

Seguridad proporcional al riesgo como principio rector SP1–SP4; conservar sandbox Chromium obligatorio, protecciones predeterminadas de Firefox/WebKit, runner efímero, SHA autorizado, permisos mínimos, sin credenciales persistentes ni relajación global de AppArmor. Revisar amenazas ante cambios de alcance, contenido no confiable o actualización de navegador; no reducir controles sin decisión expresa.

PT0-TRANS-04B: aplicar contrato aprobado en Plan Maestro §7.7. Para 4B.3b, especificación aprobada: B01–B12 según ficha Work Packages, evidencia efectiva entre jobs, aislamiento, procedencia y control Git; no extrapolar simulación al agente real. Para 4B.3a exigir contrato validado, coordinador determinista acotado, S01–S14 PASS según ficha Work Packages, separación de responsabilidades, workflow y pruebas acreditados intactos, controles técnicos/sintaxis PASS, cero API y persistencia/relectura remota. Simulación no equivale a acreditación real. Acreditar P01–P08, aislamiento macOS, permisos mínimos, identidad y trazabilidad, prueba intacta, PASS sin intervención intermedia, parada y deduplicación. Mantener Run workflow manual. No aceptar PT0 sin evidencia y revisión humana; ejecución y consumo requieren autorización separada.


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

**Puerta PT1.1 → PT1.2.** Home ES y EN implementadas y aceptadas localmente; correspondencia editorial natural, componentes y estilos compartidos, rutas equivalentes y selector funcional en ambos sentidos, idioma del documento y metadatos correctos, navegación y enlaces disponibles verificados, destinos futuros identificados sin simular funcionalidad, compilación satisfactoria, revisión escritorio/tableta/móvil y accesibilidad, ausencia de regresiones visuales o funcionales en Home ES. Registrar evidencias y limitaciones, sin exigir implementación anticipada de demostradores o páginas futuras. Cada página PT1.2–PT1.6 debe superar aceptación ES/EN antes de iniciar la siguiente. Aceptación local no equivale a autorización de publicación.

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

### 3.1 Aceptación de integración editorial SP2

<a id="aceptación-de-integración-editorial-sp2"></a>

Comprobar fuente canónica única, aprobación previa, referencia Git explícita, procedencia y trazabilidad de versión. Validar que las transformaciones técnicas preservan significado, estructura, alcance científico e integridad del contenido aprobado. Comprobar capítulos, traducciones, figuras, glosarios, referencias y recursos; navegación e índices Starlight, referencias cruzadas, notación matemática, diagramas, accesibilidad, diseño responsive y equivalencia ES/EN. Detectar discrepancias y generar informe de integración y validación antes de solicitar aceptación. No integrar borradores no aprobados, modificar fuente canónica desde web ni crear versiones editoriales competidoras. Verificar capacidad permanente de incorporar futuras versiones. La integración no autoriza publicación.

## 4. Cierre

### 4.1 Aceptación de PT0.7

<a id="aceptación-de-pt07"></a>

PT0.7 incluye una auditoría exhaustiva de los doce documentos de desarrollo y los dos AGENTS.md activos (14/14): estructura, integridad, coherencia normativa y operativa, referencias cruzadas, separación de estados históricos y vigentes, autorizaciones, continuidad independiente desde GitHub y correspondencia con la línea base técnica acreditada. Resolver discrepancias y verificar remotamente las correcciones antes de solicitar aceptación expresa de dirección y autorización de F1. La revisión documental anterior no sustituye este control.



Registrar pruebas y resultados reales, discrepancias y limitaciones. Resolver incumplimientos o someterlos a decisión explícita antes de cerrar. La validación integrada prepara una versión candidata, no autoriza despliegue público.

## 5. Aceptación PT0.1

Verificar acceso GitHub, rama y commit remoto, cinco maestros, carpetas históricas, estructura y dependencias Astro, AGENTS.md existentes, sincronización local y compilación. Node compatible, dependencias instaladas correctamente, build salida 0 sin errores y árbol limpio. Registrar advertencias conocidas y asignar tratamiento a fase correspondiente sin resolver prematuramente. La línea base técnica no sustituye la aceptación visual PT0.6.

## 6. Equivalencia y reutilización SP4

Auditar motor Python, web, contratos, fixtures y pruebas. Verificar equivalencia funcional de la migración JS/TS/Astro antes de evolución funcional. Preservar Python como referencia; justificar tecnologías adicionales. Validar experiencia guiada, accesibilidad, fidelidad científica, rendimiento y revisión visual. No confundir presencia de archivos con funcionamiento o distribución verificados.

## 7. Integridad de artefactos y publicación

Consultar únicamente ubicaciones autorizadas en solo lectura. PT0.3 acredita localización, no integridad material; SP3 verifica cada artefacto. No seleccionar distribuciones Full Chain por nombre o prefijo de commit sin comprobar correspondencia.

Acreditar procedencia, identidad, integridad y correspondencia con manuscritos. Seleccionar material público conforme a permisos; registrar carencias sin inventar resultados ni repetir experimentos cerrados. Definir y aprobar licencias de investigación, contenidos y software, y guía pública de contribución antes de publicación.

## Anexo A. Controles específicos y antecedentes de PT0

### PT0.3 y PT0.4 — Fuentes e instrucciones permanentes

Aplicar los criterios y procedimientos completos de [Work Packages](TGCV_WEB_WORK_PACKAGES.md), apartados PT0.3 y PT0.4. PT0.3 exige ocho controles resueltos, autoridad por ámbito, referencias exactas y carencias explícitas; siete controles históricos resueltos de ocho, sin acreditar integridad material ni permisos efectivos. PT0.4 exige textos completos raíz y web, ficha de diez campos e Initial Prompt, reconciliación de decisiones posteriores, preservación de instrucciones válidas y aceptación antes de activar. Estado histórico de redacción 90 %, no cierre. La incorporación efectiva y verificación de AGENTS se realizan conforme a CD1.4 y CD1.5; no anticipar ejecución del diagnóstico ni ampliar permisos.

### PT0.5.1 y PT0.5.2 — Controles históricos de preparación local

Los resultados de estos controles se conservan como evidencia histórica. Para la aceptación remota se comprueban capacidades equivalentes en Cloud, sin exigir instalación local.

PT0.5.1: registrar distribución y kernel WSL, versiones de herramientas existentes, prefijo npm, rama y commit, scripts y dependencias; confirmar árbol limpio y distinguir carencias y advertencias no bloqueantes. No modificar entorno durante inspección.

PT0.5.2: verificar instalación y versiones de Codex CLI, gh, rg y jq; confirmar autenticación Codex mediante codex login status; confirmar autenticación GitHub mediante gh auth status y acceso mediante gh repo view con nameWithOwner, viewerPermission y visibility; preservar configuración SSH existente y árbol Git limpio. No modificar dependencias web, divulgar credenciales ni iniciar desarrollo antes de comprobar permisos efectivos. No declarar cierre mientras falte acceso GitHub.

### PT0.5.3 — Aislamiento efectivo: evidencia histórica local y equivalencia remota

La matriz de perfiles locales registra controles históricos; la aceptación vigente exige demostrar aislamiento efectivo de auditoría y desarrollo limitado en Cloud.

Comprobar capacidades de versión instalada, perfiles, matriz de ubicaciones, diagnóstico WSL, configuración local y pruebas controladas de lectura, escritura y red. Verificar denegación de directorios externos no autorizados y credenciales; no considerar ayuda CLI o instrucciones AGENTS.md como prueba de aislamiento. Separar autorización de desarrollo local, subida a GitHub y despliegue público. El repositorio TGCV fue verificado como PUBLIC con permisos ADMIN del usuario; cualquier subida a una rama pública expone su contenido. No proporcionar credenciales SSH o GitHub al agente; consolidar mediante operaciones supervisadas. No utilizar danger-full-access ni --add-dir para fuentes históricas. Las restricciones de AGENTS.md deben complementarse con permisos técnicos comprobados.

### Matriz de aceptación de perfiles

| Operación | Auditoría | Desarrollo |
|---|---|---|
| Lectura interna | Permitida | Permitida |
| Escritura interna | Denegada | Permitida |
| Lectura externa no autorizada | Denegada | Denegada |
| Escritura externa | Denegada | Denegada |
| Red de comandos | Denegada | Denegada |

Confirmar controles positivos fuera del sandbox: archivo externo existente y conectividad HTTP. Verificar reconocimiento de ambos TOML y aplicación en sesiones reales; comprobar trazas de comandos y efectos reales, no solo el informe del agente. El fallo DNS acredita bloqueo de la conexión probada, no aislamiento exhaustivo. Verificar que TGCV-web dispone de metadatos Git propios, equivalencia de archivos y commits con la base remota, restauración de dependencias y Astro, funcionamiento Git dentro del sandbox, repetición de pruebas audit/dev y limpieza de temporales. Preservar el worktree original como respaldo registrado hasta completar validaciones Astro y Codex. Verificar inventario de ignorados, conservación de recursos no regenerables, detención de servidor, movimiento registrado y ausencia de destino antes de sustitución; comprobar ruta definitiva, HEAD, árbol limpio y .git propio. No alterar ramas remotas ni otros worktrees. Restauración mediante npm ci sin cambios versionados, build y Home funcional; timeout background diferible a PT0.5.4 si primer plano funciona. No equiparar confirmación visual general con revisión separada de escritorio y móvil. Verificar acceso Git real y denegación de escritura mediante traza o comprobación directa. No confundir diagnóstico doctor ni pwd con prueba de restricciones. Resultados y comandos completos en Technical Baseline 7.3.

Acta PT0.5.3: PASS de ambos perfiles dentro del alcance ensayado, confirmación directa de ausencia de archivo audit, creación efectiva dev, limpieza, HEAD ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, upstream local 0/0, .git propio. Mantener respaldo y política de aprobación; acceso externo selectivo requiere nueva validación. PT0.5.4.1: solución reproducible de arranque, diagnóstico de proceso hijo, lock, logs y timeout, sin modificar dependencias instaladas ni ampliar artificialmente timeout; documentar causa si demostrada y limitaciones.

PT0.5.4.1: acta PASS de arranque nohup, lock/PID, Home, HTTP200, localhost, status/logs/stop y puerto libre. Tiempo 22,693 s; Exit143 esperado tras SIGTERM. Causa raíz no demostrada; scripts propuestos no implementados. PT0.5.4.2: caracterizar los siete paquetes, contrastar lockfile y justificar su conservación antes de decidir cambios; no eliminar por etiqueta extraneous ni exigir una causa raíz de esa clasificación que no quedó demostrada.

PT0.5.4.2 cerrado: lockfile 7/7, versiones 7/7, optional:true 7/7, npm ci/build/Home PASS, auditoría anterior 0 vulnerabilidades notificadas. Conservar paquetes y lockfile; causa de clasificación no demostrada. PT0.5.4.3 cerrado: política completa aprobada en Technical Baseline 7.4.3, integrada en web/AGENTS.md sección 12, incorporada en CD1.4; verificación integral CD1.5 pendiente. PT0.5.4.4: catálogo homogéneo de desarrollo, calidad, subproyectos, Codex y Git; distinguir comandos existentes y previstos, no ejecutar ni implementar por anticipado. Catálogo aprobado; implementación de scripts pendientes.

PT0.5.4.4 aprobado página 85; catálogo completo Technical Baseline 7.4.4, scripts pendientes. PT0.5.4.5 PASS según acta 7.4.5: rama, commit, árbol limpio antes de build, upstream local 0/0, versiones, servidor detenido, build 9,83 s, dos páginas y Pagefind. PT0.5.4 cerrado. CD1: documentos completos y autocontenidos, no meros resúmenes; auditoría de cobertura de decisiones, condiciones, restricciones, procedimientos, entregables y criterios, según deficiencias históricas registradas en Development Progress. Verificar commits y no integrar sin autorización. PT0.5.5: compatibilidad y necesidad de herramientas demostradas antes de aprobación e instalación; pruebas vinculadas a requisitos reales, sin cobertura artificial.


### Criterios de aceptación de CD1

| Criterio | Condición verificable |
|---|---|
| Completitud | Ninguna decisión aprobada queda sin trasladar. |
| Integridad | Preservar contenido operativo relevante, procedimientos, tablas, restricciones, justificaciones y criterios de aceptación al reorganizarlo. |
| Coherencia | Prevalecen las últimas decisiones aprobadas; identificar expresamente las sustituidas. |
| Trazabilidad | Cada decisión tiene ubicación documental identificable y documentos afectados. |
| Operatividad | Codex dispone de instrucciones suficientes para ejecutar paquetes concretos sin reconstruir conversaciones. |
| Continuidad | Es posible cerrar el chat y continuar desde GitHub sin depender de memoria conversacional. |

Verificar contenido, no solo existencia de archivos. Identificar explícitamente información original no recuperable. No solicitar nuevamente aprobación de decisiones ya aprobadas. Mantener PT0.5.5 suspendido y no integrar la rama hasta superar la auditoría y obtener autorización.


### Prueba definitiva de continuidad CD1

Iniciar una conversación nueva sin acceso a la memoria de esta conversación ni al PDF y comprobar que puede continuar el desarrollo utilizando exclusivamente los documentos persistidos en GitHub y las fuentes que identifican. Verificar las quince unidades de aceptación (doce documentos, dos AGENTS y conjunto de maestros afectados), no solo el porcentaje de páginas procesadas. Cada unidad requiere comprobación de contenido completo, coherencia, operatividad y persistencia. No declarar superada esta prueba hasta realizarla. Contrastar visualmente los diagramas del PDF cuando aporten información no recogida en la extracción textual.

### Aceptación diferenciada de continuidad CD1.5 y PT0.7

CD1.5 exige una prueba independiente de continuidad documental desde GitHub, sin memoria de conversaciones anteriores ni PDF: recuperar decisiones, procedimientos, estado de suspensión y pendientes, sin exigir la operacionalización todavía pendiente. PT0.7 exige una segunda prueba independiente de continuidad y operatividad integral tras completar y aceptar PT0.5.5–PT0.5.8 y PT0.6: comprobar la línea base técnica, visual y funcional, herramientas y controles de calidad, perfiles y procedimientos efectivos, y preparación para iniciar F1. Reutilizar evidencias vigentes de CD1 sin duplicar comprobaciones innecesarias; verificar cambios y carencias posteriores. Ninguna prueba autoriza por sí misma reanudar F0, iniciar F1 o publicar.

### Resultado CD1.5 — 2026-12-06

Aceptación documental 15/15, matriz 90/90, controles 7/7. Consultar actas y límites en Development Progress. No constituye aceptación técnica de F0 ni autorización de CD1.6 o reanudación.

### Actualización operativa PT0.5.5 — 2026-12-06

Estado histórico previo a consolidación (2026-12-06): PT0.5.5 reanudado expresamente tras CD1; 6/8 actividades completadas. Selección aprobada e instalación local verificada; configuración, validación efectiva y consolidación pendientes. No autoriza otros paquetes.

Aceptación parcial PT0.5.5.1–6: inventario, compatibilidad declarada, resolución, autorización, instalación reproducible, versiones protegidas, build y auditoría favorables según Development Progress. Pendientes configuración, ejecución efectiva, revisión de cambios y consolidación autorizada; no confundir instalación con aceptación integral.

### PT0.5.5.7 — Diagnóstico efectivo de herramientas (2026-12-06)

Salida local: Astro Check 17 archivos, 0 errores/warnings/hints, exit 0; ESLint exit 0; Prettier exit 1 por 14 archivos (12 Astro, tokens.css, web/AGENTS.md); Vitest arranca 5.1.2, sin pruebas, exit 1; build exit 0, 11 s, dos páginas y Pagefind, advertencias conocidas; git diff --check exit 0 limitado a archivos seguidos. Seis archivos técnicos previstos, sin cambios fuente. No se recibió el texto de eslint.config.mjs en la salida aportada; verificar contenido antes de cierre. Quality no aceptado ni ejecutado conjuntamente. Propuesta pendiente de aprobación: limitar formato automático a archivos técnicos y proteger documentos normativos/editoriales; normalización inicial controlada de 13 archivos fuente con revisión de diff y regresión; identificar prueba unitaria de requisito real sin refactorización innecesaria, o mantener ausencia de pruebas explícita. No passWithNoTests ni pruebas artificiales. No ejecutar formato ni modificar AGENTS aún. PT0.5.5 6/8, configuración en curso; no consolidación técnica.

### PT0.5.5.7 — Resolución autorizada (2026-12-06)

Usuario aprueba proteger documentación normativa/editorial del formato automático, limitar scripts a archivos técnicos, normalizar controladamente los 13 archivos fuente señalados por Prettier, preservar contenido/diseño/comportamiento Home, identificar requisitos unitarios reales sin pruebas artificiales ni refactorización innecesaria, mantener exigencia quality y no instalar dependencias adicionales. Primero previsualizar diff de formato sin escribir fuentes y comprobar configuración ESLint; después aplicar únicamente cambios revisados y validar regresión. Vitest sin pruebas no es PASS; si no hay requisito adecuado mantener pendiente explícito. PT0.5.5 6/8; configuración en curso, sin consolidación técnica autorizada. Actualizar AGENTS y texto normativo Workflow conjuntamente tras verificar reglas efectivas.

### PT0.5.5.7 — Normalización controlada PASS (2026-12-06)

Usuario confirma formato de 13 fuentes revisadas, Astro Check 17 archivos sin errores/warnings/hints, ESLint y Prettier PASS, builds 10.53 y 10.48 s, dos páginas y Pagefind, advertencias conocidas. diff -qr entre referencia /tmp/tgcv-format-baseline.adwF5n/dist y dist sin diferencias reportadas; evidencia de equivalencia de artefactos, no prueba visual ejecutada ni benchmark. git diff --check sin incidencias en archivos seguidos; 15 modificados y 4 nuevos previstos, documentación local intacta. Conservar referencia hasta cierre. Pendiente comprobación visual breve, identificación de requisito unitario real, Vitest, aggregate y reglas operativas/consolidación. 6/8 actividades, sin autorización de commit técnico ni publicación.

### PT0.5.5.7 — Confirmación visual y cierre de formato (2026-12-06)

Usuario confirma que Home se ve bien en escritorio 1440×900, tableta 768×1024 y móvil 390×844. Evidencia declarada por usuario, sin capturas ni comprobación independiente de interacción del menú. Junto con diff de builds sin diferencias, se acepta normalización y Prettier. Pendiente Vitest: evaluar requisito real de selección de enlaces sociales, sin dependencias ni pruebas artificiales; después control conjunto y reglas operativas. PT0.5.5 6/8, no consolidación técnica autorizada.

### PT0.5.5.7 — Extracción funcional y pruebas unitarias autorizadas (2026-12-06)

Usuario aprueba extracción mínima de selección de canales de SocialLinks.astro a src/lib/social-links.ts y ocho pruebas en src/lib/social-links.test.ts: ausencia en producción, placeholders en desarrollo, HTTPS, vacío, HTTP, espacios, mezcla y canales activos en desarrollo. Preservar regex y comportamiento existente, tipos, orden, marcado, estilos y condiciones de publicación; sin dependencias adicionales. Validar ocho pruebas, check/lint/formato/build y equivalencia con referencia de artefactos anterior. No constituye validación completa de URL ni de interacción DOM. Pendiente ejecución local y aceptación; PT0.5.5 6/8. Sin autorización de commit técnico ni publicación.

### PT0.5.5.7 — Vitest y control conjunto PASS (2026-12-06)

Salida local: ocho pruebas superadas en ejecución independiente (2.02 s) y conjunta (1.51 s); Astro Check 19 archivos 0/0/0; ESLint, Prettier, quality y build PASS (9.58 s, dos páginas, Pagefind, advertencias conocidas). diff -qr frente a /tmp/tgcv-format-baseline.adwF5n/dist sin diferencias reportadas; git diff --check limpio en archivos seguidos. Pendiente revisar nuevos archivos, reconciliar nombre del agregado con catálogo normativo, reglas operativas y AGENTS, checkpoint y consolidación supervisada. PT0.5.5 6/8 hasta cierre de configuración. No autorización de commit técnico ni publicación.

### PT0.5.5.7 — Validate y revisión de configuraciones PASS (2026-12-06)

Usuario aporta scripts y contenido completo de ESLint, Prettier, exclusiones, Vitest, módulo y ocho pruebas; revisión favorable. validate sustituye quality, cadena estricta 5/5 PASS; Astro Check 19 archivos 0/0/0, Vitest 8/8 en 1.59 s, build 9.37 s dos páginas y Pagefind, advertencias conocidas; diff -qr estricto sin diferencias frente a referencia; git diff --check limpio en seguidos. Pendiente comprobar watch, revisar inventario de nuevos archivos y reglas permanentes AGENTS/Workflow, consolidación supervisada. No commit técnico autorizado. PT0.5.5 6/8.


### Estado de consolidación PT0.5.5 — 2026-12-06

PT0.5.5: consolidación técnica verificada en GitHub, commit 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900, rama strategy/tgcv-web-master. 21 archivos (15 modificados, 6 nuevos), 2913 inserciones y 269 eliminaciones. Validación local final aportada por usuario: Astro Check 19 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 (1,51 s), build 9,78 s, dos páginas y Pagefind; advertencias docs/i18n/site conocidas. Push y árbol limpio, divergencia 0/0 según salida local; cabecera, inventario y package.json recuperados directamente de GitHub. Nueve devDependencies exactas, validate secuencial estricto; test:watch confirmado por usuario. Instalación limpia final no repetida; dos extraneous residuales no se eliminan manualmente. No equivale a validación integral de navegador, accesibilidad o Codex. PT0.5.5.8 técnicamente completado; cierre formal en Development Progress tras reconciliación. PT0.5.6 requiere autorización expresa.


### PT0.5.6 — Inicio autorizado y definición de alcance (2026-12-06)

Dirección aprueba el desglose y planteamiento general, autorizando iniciar PT0.5.6.1. Base sincronizada localmente según salida del usuario: df83cabd2, siete commits exclusivamente documentales, fast-forward, árbol limpio, divergencia 0/0. Objetivo: capacidad reutilizable de validación funcional, visual y accesibilidad mediante Playwright y axe-core, preservando Vitest y controles existentes. Desglose aprobado: .1 alcance y criterios; .2 inventario de navegadores y entorno; .3 compatibilidad y selección; .4 autorización e instalación controlada; .5 configuración y comandos; .6 pruebas funcionales y responsive; .7 accesibilidad y evaluación; .8 consolidación técnica y documental. Criterios generales aprobados: escritorio/tableta/móvil, navegación y menús, teclado y foco, objetivo WCAG 2.2 AA, desbordamientos horizontales, reproducibilidad y requisitos reales, sin supresión injustificada de errores. Automatización no acredita conformidad WCAG completa. Home existente como referencia, sin rediseño; PT0.6 conserva aceptación y línea base visual. No instalar herramientas ni seleccionar versiones todavía. PT0.5.6.1 en curso; criterios específicos y procedimiento pendientes de definición.


### PT0.5.6.1 — Alcance y criterios específicos aprobados (2026-12-06)

Dirección aprueba criterios específicos y dimensiones: escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px. Controles: carga Home y respuesta HTTP satisfactoria; navegación y enlaces implementados (no exigir destinos todavía pendientes); apertura/cierre de desplegables; ausencia de desbordamiento horizontal; navegación, activación y foco por teclado; evaluación automatizada con objetivo WCAG 2.2 AA sin afirmar conformidad integral; preservación de diseño y comportamiento aprobados; reproducibilidad mediante scripts npm. Mantener separación Vitest, Playwright, axe-core y revisión manual. No establecer capturas permanentes de regresión visual hasta PT0.6. PT0.5.6.1 cerrado, 1/8 (12,5 %). Siguiente actividad prevista: PT0.5.6.2 inventario de navegadores y entorno, exclusivamente diagnóstico sin instalación ni modificación técnica. No se autoriza selección definitiva de versiones ni instalación.


### PT0.5.6.4 — Resultado técnico verificado, consolidación pendiente (2026-12-06)

PT0.5.6.4: criterios de instalación satisfechos según evidencia local: versiones exactas, resolución sin cambios de versiones previas, npm ci, requisitos efectivos satisfechos, descarga y arranque headless 3/3 con HTML/JS, regresión check/lint/formato/test/build 5/5, Vitest 8/8, hashes 2/2 y diff limpio limitado a manifest y lock (75 inserciones). Avisos conocidos docs/i18n/site no bloqueantes para este alcance. No constituye prueba funcional Home, auditoría axe, conformidad WCAG ni aceptación visual. Consolidación Git pendiente.


### PT0.5.6.4 — Consolidación y cierre (2026-12-06)

Dirección autorizó expresamente commit/push y sincronización. Commit técnico e710bbc7ef531e45f2dfb67fae8af93d1249311b verificado directamente en GitHub: únicamente web/package.json y web/package-lock.json, 75 inserciones según salida local y diff remoto, dos devDependencies exactas y cinco registros nuevos; sin cambios de scripts ni versiones previas. Rebase sin conflictos, hashes 2/2, árbol limpio y divergencia 0/0 en el checkpoint técnico aportado. PT0.5.6.4 cerrado técnicamente; PT0.5.6 4/8 (50 %), PT0.5 5/8 (62,5 %). Siguiente .5 configuración, previa sincronización de estos cierres documentales. No se acredita aún prueba Home, axe ni operacionalización integral.


### PT0.5.6.5 — Configuración aprobada (2026-12-06)

Dirección aprueba arquitectura y secuencia PT0.5.6.5: tests/e2e y tests/a11y separados de Vitest; configuración compartida playwright.config.ts; matriz Chromium, Firefox y WebKit × escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px (9 combinaciones). Servidor gestionado por Playwright independiente del habitual; headless, ejecución serial inicial, cero reintentos, capturas y trazas en fallo, informes terminal y HTML local, artefactos excluidos de Git. Objetivo WCAG 2.2 AA sin certificación integral. Mantener npm run validate sin cambios; añadir test:e2e y test:a11y; evitar descubrimiento cruzado Vitest/Playwright. Sin referencias visuales permanentes hasta PT0.6. Secuencia: aprobación, configuración Playwright, separación de ámbitos, exclusiones, scripts, verificación y consolidación autorizada. Estado aprobado, no implementado.


### PT0.5.6.5 — Control 6.3 y cierre de verificación (2026-12-06)

Control 6.3: salida local Astro Preview 7.4.14 listo en 84 ms, loopback 4322, HTTP 200; Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2 conectividad HTTP 200 3/3 PASS. Cierre y liberación de puerto PASS, diff --check PASS, cuatro archivos técnicos previstos. Paso 6 cerrado: regresión integrada 5/5, reconocimiento proyectos 9/9, conectividad 3/3. PT0.5.6.5 6/7 (85,7 %); siguiente consolidación técnica y documental previa autorización de commit/push. No acredita gestión automática del servidor por Playwright, ejecución de matriz, aislamiento efectivo con pruebas reales, aceptación funcional, visual ni accesibilidad. Estos controles quedan pendientes en actividades correspondientes.


### PT0.5.6.5 — Consolidación técnica (2026-12-06)

Configuración técnica consolidada en e2c4b68b2745c6893740cb6082d2aa964fbba0f3, verificado directamente en GitHub: cuatro archivos previstos, scripts separados, validate intacto, matriz de nueve proyectos y exclusiones. Salida local: 55 inserciones/1 eliminación, lockfile intacto, hashes 4/4, rebase sin conflictos, push y divergencia 0/0. Configuración y conectividad verificadas; ejecución real de pruebas, aislamiento efectivo y gestión automática del servidor pendientes de PT0.5.6.6/.7. No acredita aceptación visual ni WCAG. Siguiente sincronización documental antes de iniciar PT0.5.6.6.


### PT0.5.6.6 — Especificación funcional aprobada (2026-12-06)

Dirección aprueba catálogo de 41 controles, siete ámbitos, cinco archivos y criterios de superación. Catálogo trazable:
- F01 HTTP 200; F02 cabecera/main/footer; F03 orden secciones; F04 identidad completa sin duplicación Hero; F05 carga ilustración/iconos; F06 ausencia de excepciones JS no controladas.
- F07 enlace identidad a Home; F08 cinco opciones ordenadas; F09 dos CTA Hero; F10 enlace Conceptos; F11 cinco invitaciones y enlaces; F12 ES activo y EN no operativo. Validar destinos actuales sin exigir rutas futuras.
- F13 apertura Aprende clic; F14 cierre clic; F15 cierre exterior; F16 Enter; F17 Escape y recuperación foco.
- F18 menú compacto inicialmente cerrado; F19 apertura; F20 cierre; F21 aria-expanded coherente; F22 Aprende operativo dentro; F23 cierre conjunto; F24 teclado apertura/cierre; F25 Escape y foco; F26 Escape consecutivo primero Aprende después menú.
- F27 ausencia desbordamiento horizontal; F28 cabecera adaptada; F29 distribución Conceptos; F30 Ámbitos; F31 Descubre; F32 Footer; F33 reset al cambiar anchura; F34 límites responsive.
- F35 recorrido Tab; F36 foco visible; F37 ocultos no enfocables; F38 activación enlaces por teclado.
- F39 maqueta no renderizada en producción; F40 introducción visible; F41 iconos sociales provisionales ausentes en producción.
Archivos bajo web/tests/e2e/: home.spec.ts, navigation.spec.ts, responsive.spec.ts, keyboard.spec.ts, production.spec.ts. Los controles pueden agruparse sin perder trazabilidad. Comunes en nueve proyectos, menú compacto en seis; cambios dinámicos asignados explícitamente sin redundancia. Anchuras complementarias aprobadas 320, 640, 641, 768, 769, 1024, 1025 CSS px, sin nuevos proyectos. 320 reflujo; 640/641 transición columnas; 768/769 Hero y secciones; 1024/1025 cabecera. Preservar diseño, contenido y comportamiento. Selectores semánticos preferidos, esperas automáticas, independencia, sin pausas arbitrarias, enlaces ficticios, supresiones ni baselines visuales permanentes. Superación: 9/9 proyectos, 100 % aplicables, cero fallos/omisiones injustificadas/reintentos, gestión automática servidor arranque/cierre, aislamiento Vitest con E2E reales, validate 5/5, preservación y consolidación Git verificada. Axe reservado .7 y línea base visual PT0.6. Aprobación de especificación; no autorización de commit/push técnico ni cambios de Home. Sin ejecución todavía.

### PT0.5.6.7 — Inventario y especificación aprobados (2026-12-07)

PT0.5.6.7 — Inventario y especificación aprobados expresamente por dirección (2026-12-07); pasos 1–2 cerrados metodológicamente (5/5 y 6/6), paso 3 persistencia documental en curso hasta verificación 6/6. PT0.5.6.7 2/7 (28,6 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). PT0.5.6.6 permanece cerrado. No autorización de implementación, ejecución, instalación, commit técnico, merge a main ni publicación. Siguiente: verificar persistencia y solicitar autorización técnica para paso 4.

Objetivo WCAG 2.2 AA, no certificación. CT01 dependencias fijadas; CT02 10 controles; CT03 9/9 proyectos; CT04 72 aplicables/18 exclusiones; CT05 48 análisis axe; CT06 aislamiento tres suites; CT07 cero retries; CT08 ciclo servidor; CT09 validate 5/5; CT10 evidencias completas; CT11 regresión 330 PASS/39 exclusiones/0 FAIL; CT12 cambios autorizados exclusivamente. CA01 cero incumplimientos normativos axe confirmados sin resolver; CA02 revisar y clasificar todos incomplete; CA03 100 % complementarios aplicables superados; CA04 M01–M08 resultado o limitación; CA05 HA01–HA12 evaluados y clasificados; CA06 cero incumplimientos manuales confirmados sin resolver; CA07 evaluar buenas prácticas; CA08 preservar diseño; CA09 trazabilidad por control/proyecto/estado; CA10 declarar límites. Manuales: M01 equivalencia ilustración (1.1.1); M02 orden/semántica (1.3.1/2); M03 contraste no textual (1.4.11); M04 omisión bloques (2.4.1); M05 propósito enlaces/etiquetas (2.4.4/6); M06 idioma (3.1.1/2); M07 lector de pantalla (NVDA Windows Firefox o Chromium, disponibilidad pendiente, instalación no autorizada); M08 ampliación real, reflujo, espaciado y foco (1.4.4/10/12, 2.4.7/11). No evaluado nunca PASS. Incidencias INC-N normativa, INC-T técnica, INC-R regresión, INC-P pendiente, INC-B buena práctica, INC-F falso positivo acreditado, INC-L límite. Conservar evidencia original, identificar causa, autorizar corrección mínima, repetir control y regresión. Sin supresión artificial ni excepciones injustificadas. Dictámenes PASS técnico y accesibilidad acotada; PASS TÉCNICO si evaluación incompleta; PENDIENTE evidencia insuficiente; FAIL incumplimiento. Incumplimientos normativos confirmados sin resolver bloquean aceptación de accesibilidad; no PASS condicionado para ocultarlos. Dirección acepta finalmente.

### PT0.5.6.7 — Implementación auditada y consolidación 4.7.3 (2026-12-07)

PT0.5.6.7 — Paso 4: implementación autorizada y auditada (2026-12-07), 4.7.2 cerrado, 4.7.3 consolidación documental en curso; pendiente 4.7.4 verificación y cierre. Paso 4 6/7; 4.7 2/4; PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Base local y remota comprobada antes de consolidar: 1a75c578ce798894cd099b0b872e40782d7f5e5e. Dos suites nuevas sin commit, validación estática PASS, descubrimiento 467/467, siete manifiestos 38/38 según salidas locales de dirección. Paso 5 requiere autorización expresa y preflight/sincronización preservando las dos altas. Sin ejecución de pruebas de accesibilidad, instalación, commit técnico, merge a main, publicación, conformidad WCAG ni aceptación visual.

CT01 dependencias preservadas, CT02 10 controles, CT03 9 proyectos, CT06 aislamiento por descubrimiento, CT07 configuración cero retries, CT12 alcance de cambios conforme según auditoría local. CT10 evidencia de implementación 38/38, no evidencia completa de ejecución. CT04/05/08/09/11 pendientes de ejecución; CA01–CA10 pendientes de evaluación. R01 inventario independiente de foco y recorrido; R02 ampliar detección textual y desbordamiento; R03 aplicar mecanismo textual al espaciado. Correcciones estáticamente validadas, no eficacia demostrada. Geometría, CSS y candidatos no sustituyen revisión manual ni acreditan incumplimiento o conformidad por sí solos. Advertencia Starlight por directorio docs inexistente no bloquea esta fase; Astro 27 archivos 0 errores/advertencias/hints, tsc, ESLint y Prettier PASS.

### PT0.5.6.7 — Acta de cierre del paso 4 (4.7.4)

PT0.5.6.7 — Paso 4 CERRADO (2026-12-07): implementación autorizada, validación estática y descubrimiento PASS, 4.7 cerrado 4/4; paso 4 7/7; PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Consolidación 4.7.3 verificada 6/6; comparación directa GitHub 1a75c578ce798894cd099b0b872e40782d7f5e5e..f63c17c4eef7d5976624074441a765efc2dc6458: seis commits, seis maestros exclusivamente, 52 inserciones/4 eliminaciones. Dos altas a11y locales sin commit; 467 casos descubiertos, siete manifiestos/38 entradas según auditoría local comunicada. Siguiente paso 5, pendiente autorización expresa: sincronización segura de documentación preservando altas y huellas, preflight PF01–PF10, piloto A01 Chromium escritorio y evaluación antes de matriz completa. No ejecución de pruebas de accesibilidad todavía, instalación, commit/push técnico, merge a main, publicación, conformidad WCAG ni aceptación visual. La sincronización local del acta de cierre queda pendiente del preflight siguiente.

### PT0.5.6.7 — Evaluación del piloto y resolución técnica (2026-12-07)

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Piloto A01 chromium-desktop intento 2 PASS, arranque integrado 142,4 s, HTTP 200, caso 3,578 s, total 156 s, exit 0, cero retries, dos análisis axe 4.14.1. Timeout 120 s insuficiente, 300 s validado; causa subyacente no demostrada. E01–E08 PASS tras corregir aserción de unicidad y verificar independientemente E07 (6/6). 64 reglas normativas únicas/65 entradas (22 passes, 0 violations, 1 incomplete, 42 inapplicable), 27 buenas prácticas (14/0/0/13); 91/91 habilitadas, cero solapamiento o inesperadas; nueve ausentes deshabilitadas por defecto (seis normativas, tres buenas prácticas). aria-prohibited-attr aparece en dos categorías; conservar categorías y contar IDs únicos. HA01 .header__languages y HA02 span[lang="en"] INC-P, revisión normativa pendiente paso 6; no modificar Home antes de autorización. Evidencia local comunicada por dirección, no acceso directo a bytes. 14 manifiestos/95 entradas acumuladas, no auditoría conjunta final.

CT04/05 solo piloto, CT08 arranque y cierre del piloto verificados, CT10 evidencia parcial, CT09/11 y CA01–CA10 pendientes de evaluación completa. Cobertura axe no equivale a cobertura WCAG. No activar reglas deshabilitadas artificialmente; revisar criterios aplicables manualmente.

Cierre formal 5.4 e INC-T-PT0.5.6.7-001: seis maestros escritos y releídos exactamente 6/6. Siguiente 5.5 pendiente autorización expresa; CA01–CA10 pendientes de evaluación completa.

### PT0.5.6.7 — Matriz completa y auditoría (2026-12-07)

EXEC-003 ejecutada. 5.5 y 5.6 cerrados localmente: 90/90 casos reconciliados, 72 aplicables, 18 exclusiones justificadas, 52 PASS, 20 FAIL, 48/48 análisis axe preservados (24 normativos y 24 buenas prácticas), cero violations, 24 incomplete normativos de aria-prohibited-attr (HA01/HA02), cero retries/flaky/errores globales. A05 9 FAIL, A07 9 FAIL, A08 2 FAIL (Firefox y WebKit móvil). I01 foco/obstrucción 6, I02 recorrido Firefox 3, I03 posible recorte 10, I04 decodificación imagen Firefox 1; causas pendientes, no equivalen a infracciones confirmadas. HA01/HA02 INC-P. A08 Firefox móvil sin JSON específico por fallo previo; 20/20 capturas, trazas y contextos. Auditoría local comunicada por dirección: 20 manifiestos/313 entradas (19/308 auditados conjuntamente y cinco nuevas verificadas), 12/12 huellas antes/después, puerto 4322 libre. Base local 95489d44021dad1d6b7212dd45bcc78705e8aed1, rama strategy/tgcv-web-master, configuración autorizada modificada y dos altas a11y sin seguimiento. 5.7 pendiente de verificación documental 6/6; paso 5 6/7 hasta entonces. Paso 6: diagnóstico, clasificación, revisión manual, autorización expresa de correcciones y regresión; aceptación técnica y accesibilidad pendientes. Sin autorización de cambios técnicos, instalaciones, commit/push técnico, main ni publicación. No conformidad WCAG declarada. Evidencias locales no accesibles directamente desde GitHub.

CT04/05/07 acreditados para matriz original; CT08 arranque y cierre, CT10 evidencia de ejecución preservada; CT09/11 y aceptación final pendientes. CA03 no satisfecha (20 fallos); CA02/04/05/06/07 pendientes de revisión; cero violations axe no acredita CA01 definitiva ni conformidad. A06 PASS de ejecución no elimina candidatos a revisar.

### PT0.5.6.7 — Cierre formal del paso 5 (5.7)

Paso 5 CERRADO (2026-12-07), ejecución y preservación, no aceptación: seis maestros escritos y releídos exactamente 6/6; comparación GitHub 95489d44021dad1d6b7212dd45bcc78705e8aed1..d105b0b8322760ad57e8cc33473373301e849161, seis commits, exclusivamente seis maestros, 47 inserciones/0 eliminaciones. Paso 5 7/7; PT0.5.6.7 5/7 (71,4 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente paso 6: diagnóstico y clasificación de I01–I04 y HA01–HA12, revisión manual, propuesta y autorización expresa antes de correcciones o nuevas ejecuciones, regresión y evaluación; sincronización documental segura pendiente. Aceptación técnica y accesibilidad pendientes. No commit/push técnico, main ni publicación.

### PT0.5.6.7 — 6.1 diagnóstico y plan de resolución aprobado (2026-12-07)

Dirección aprueba expresamente («Sí») el plan de resolución y su persistencia documental; no autoriza modificaciones técnicas ni nuevas ejecuciones. Base documental c13d7592db29e568a550fa481c37a0f8053e8a6d. Secuencia vigente: 6.1 diagnóstico inicial; 6.2 especificación y autorización del instrumento; 6.3 corrección del instrumento y reevaluación de Home original; 6.4 evaluación manual M01–M08 y clasificación normativa; 6.5 especificación, autorización y corrección de producto; 6.6 matriz completa, regresión E2E y validate; 6.7 dictamen, auditoría y cierre. Separar cambios del instrumento y producto para conservar capacidad diagnóstica. I01 estabilización del foco INC-P (6 casos); I02 recorrido Firefox INC-P (3); I03a heurística de recorte e I03b desbordamiento real bajo simulación CSS INC-P (10 casos originales compartidos, no sumar dos veces); I04 decodificación Firefox móvil INC-T (1 caso sin medición A08); HA01/HA02 INC-P, restantes HA03–HA12 pendientes. Inspección estática local: medición inmediata tras Tab con scroll suave; blur no garantiza reinicio secuencial; parada por repetición; heurística scrollHeight/clientHeight no prueba recorte; A08 sin cobertura textual completa; Promise.all de decode interrumpe medición. Candidatos de producto: contracción de identidad, selector idioma, posicionamiento Aprende, adaptación de titulares, ARIA sobre genéricos e idioma mixto. Causas raíz y clasificación normativa pendientes; revisar contenedores compartidos y recursos efectivos. Mantener inventario, criterios, comportamiento natural, evidencias originales, sin excepciones por navegador ni supresión de errores. Sin cambios Home, suites, configuración, dependencias, instalaciones, commit/push técnico, main ni publicación sin autorización correspondiente. Sincronización local segura pendiente. 6.1 cierre condicionado a relectura documental 6/6; siguiente 6.2. Aceptación técnica y accesibilidad pendientes.

Cierre formal 6.1 (2026-12-07): diagnóstico inicial y plan aprobado CERRADOS 3/3; seis maestros escritos y releídos exactamente 6/6; comparación c13d7592db29e568a550fa481c37a0f8053e8a6d..3592b6251ebfe04524a7273506dd33a29f75f473: seis commits, seis maestros exclusivamente, 24 inserciones/0 eliminaciones. Paso 6 1/7 (14,3 %); PT0.5.6.7 5/7 (71,4 %); PT0.5.6 6/8 (75 %); PT0.5 5/8 (62,5 %). Siguiente 6.2 especificación del instrumento y solicitud de autorización expresa; no implementación ni ejecución autorizadas. Causas raíz, aceptación y revisión manual pendientes.

### PT0.5.6.7 — 6.2 especificación integrada del instrumento (2026-12-07)

Estado: propuesta técnica pendiente de autorización expresa; 6.2.1–6.2.5 especificados, 6.2.6 persistencia y revisión. Base a66e1ea7f44bacdd8787d75bb81476607461b996. No autoriza cambios ni ejecuciones. Alcance exclusivo de implementación: tests/a11y/home.accessibility.spec.ts (confirmar ruta efectiva en preflight); preservar configuración, suite axe, E2E, Home, recursos, dependencias y lockfile. Orden I04→I01→I02→I03. No excepciones por navegador, supresión de hallazgos, cambios de producto, instalación, commit/push técnico, main ni publicación.

**6.2.1 I01 A05:** tras Tab real registrar geometría inicial; observar elemento activo, scrollX/Y, rectángulo y scroll de antecesores mediante requestAnimationFrame; estabilidad continua 100 ms respecto al inicio de ventana, tolerancia acumulada 0,5 CSS px, máximo 1500 ms. No scrollIntoView, foco forzado ni desactivar smooth scroll. Medir identidad, focus-visible, indicador y estilos, intersección, recorte por antecesores, obstrucción, exposición parcial/total y estabilidad. Hit testing y geometría son candidatos, no prueba perceptual ni normativa definitiva; 2.4.11 AA exige no ocultación completa por contenido del autor. Timeout FOCUS_STABILITY_TIMEOUT o cambio inesperado de foco: conservar evidencia, resultado no satisfactorio sin atribución normativa automática. A05-focus.json conserva campos previos y añade initialGeometry, settledGeometry, stabilityDurationMs, stabilitySamples, stabilityStatus, scrollDisplacement, visibilityAssessment.

**6.2.2 I02 A05:** tres estados originales por proyecto (27 contextos nuevos independientes en nueve casos), conservar opciones efectivas de cada proyecto. Cargar Home, preparar estado, verificar, inventariar antes del recorrido elementos visibles/habilitados/no inert y elegibilidad secuencial, registrar identidad estable, nombre, tipo, ubicación, orden DOM, tabIndex y foco inicial. No asumir blur reinicia ni excluir elementos omitidos por Firefox. Tab real, estabilizar, registrar secuencia, repeticiones, body/salida del documento cuando observable, inesperados, cambios de estado; no terminar por primera repetición. Límite 3N+6 pulsaciones, ciclo sin progreso comprobable o presupuesto agotado; cobertura visitados esperados únicos/N=100% requerida, además evaluar orden, inesperados y posibles trampas (cobertura sola no basta). Registrar initialFocus, expectedInventory, focusSequence, visitedExpected, missingExpected, unexpectedVisited, repeatedElements, stateTransitions, coveragePercent, terminationReason, elapsedMs. No alterar preferencias de teclado del navegador.

**6.2.3 I03a/b A07/A08:** categorías no excluyentes G01 adaptación, G02 desbordamiento horizontal, G03 exceso interno sin recorte demostrado, G04 candidato recorte efectivo, G05 pérdida de contenido/funcionalidad. A07 capturar baseline, duplicar tamaños originales de texto sin acumulación por herencia, verificar tamaño efectivo tolerancia 0,1 CSS px, estabilizar, medir, conservar controles/estados, comparar y adjuntar antes de aserciones. Simulación CSS no sustituye ampliación real manual M08; desbordamiento por sí solo no prueba 1.4.4. A08 320 CSS px, tres móviles × tres estados, seis exclusiones intactas; incorporar medición textual además de interactiva. Función compartida: clientWidth/scrollWidth, rectángulos exteriores/internos, Range.getClientRects(), antecesores de recorte/scroll, overflow/white-space/text-overflow, disponibilidad funcional; tolerancia geométrica 1 CSS px, conservar valores brutos y candidatos originales. No equiparar scrollHeight>clientHeight con recorte ni suprimir desbordamientos. Revisar impacto A06/A09. JSON: baselineGeometry, evaluatedGeometry, effectiveTextSizes, horizontalOverflow, internalOverflowCandidates, clippingCandidates, textOutsideViewport, clippingAncestors, functionalityCandidates, manualReviewRequired; capturas representativas. Mantener criterio de reflujo 1.4.10, sin excepciones nuevas.

**6.2.4 I04:** sustituir Promise.all de decode por evaluación individual concurrente acotada (allSettled o equivalente con deadline), máximo 3000 ms por imagen elegible, cero retries. Registrar src/currentSrc, complete, naturalWidth/Height, loading/decoding, geometry, decodeStatus/error original, elapsedMs, eventos load/error/requestfailed disponibles. IMG01 cargada/decodificada, IMG02 lazy no activada pendiente, IMG03 carga correcta con error decode, IMG04 fallo carga, IMG05 timeout, IMG06 cambio recurso, IMG07 indeterminado. complete no prueba éxito. Fase A preparación natural de recursos activos/visibles; fase B verificación específica de pendientes por navegación natural en contexto diagnóstico independiente si necesario; no alterar posición inicial de A05 ni estados A07/A08, no considerar pendientes verificadas. Adjuntar image-readiness.json por control/proyecto/estado antes de interrumpir, preservar parcial, decisión explícita de fiabilidad. Cinco imágenes estáticamente identificadas (WebP Why y cuatro SVG Concepts), recurso causante desconocido. Verificar alcance settle A05–A10 y si A01–A04 comparten lógica. No ocultar fallos.

**6.2.5 protocolo:** propuesta timeout específico A05 300 s en prueba, tres presupuestos internos de 85 s y reserva común 45 s; general 30 s, servidor 300 s, un worker, cero retries, serial. Presupuestos deben permitir adjuntar evidencia antes de timeout, incluidos carga y cierre; parámetros estimados, no medidos. 6.3.1 sincronización segura/preflight; 6.3.2 implementación; 6.3.3 estática/integridad/descubrimiento; 6.3.4 verificaciones controladas; 6.3.5 piloto; 6.3.6 matriz completa; 6.3.7 auditoría/comparación/clasificación. STOP ante discrepancias de integridad/cobertura/instrumento; evaluar cada gate antes de continuar. VC01 foco estable visible; VC02 scroll activo; VC03 foco totalmente obstruido; VC04 recorrido completo con repeticiones; VC05 recorrido incompleto/trampa; VC06 exceso sin recorte; VC07 recorte efectivo; VC08 desbordamiento horizontal; VC09 imagen decodificada; VC10 lazy pendiente; VC11 fallo carga/decode; VC12 agotamiento temporal. Escenarios sintéticos independientes, no páginas de producto ni casos oficiales; comprobar resultados esperados positivos y negativos, preservar evidencia. Piloto A05 Chromium desktop, A05 Firefox mobile, A07 WebKit mobile, A08 Firefox mobile; aceptar calidad/completitud del instrumento, no exigir PASS de producto. Después 90 casos/72 aplicables/18 exclusiones/9 proyectos/48 axe; reconciliar 90/90 por identidad, estado, aplicabilidad, evidencias y mecanismo. PASS→FAIL investigar regresión; FAIL→PASS no demuestra falso positivo; cambios SKIP discrepancia no autorizada. Separar dictámenes metodológico, técnico y accesibilidad.

**Criterios CE (no sustituyen CT/CA):** CE01 nueve proyectos A05; CE02 tres estados; CE03 estabilidad verificable; CE04 timeout explícito; CE05 evidencia original; CE06 ocultación parcial/total; CE07 comportamiento natural; CE08 recorrido completo; CE09 comparación; CE10 integridad Home. CE11 independencia 27 estados; CE12 inventario previo; CE13 punto inicial registrado; CE14 Tab real; CE15 no parada prematura; CE16 cobertura completa exigida; CE17 ciclos/trampas; CE18 orden; CE19 nueve casos; CE20 sin excepciones. CE21 nueve A07; CE22 tres A08; CE23 seis exclusiones; CE24 ampliación efectiva; CE25 320 CSS px; CE26 texto/interactivos; CE27 distinguir desbordamiento/recorte; CE28 conservar hallazgos reales; CE29 pérdidas funcionales trazables; CE30 Home y A09 preservados. CE31 inventario imágenes; CE32 recurso inequívoco; CE33 error original; CE34 lazy/fallo; CE35 tiempo acotado; CE36 sin supresión; CE37 carga natural; CE38 evidencia previa a interrupción; CE39 controles dependientes; CE40 integridad recursos/Home. CE41 evidencia original íntegra; CE42 alcance autorizado; CE43 VC01–12; CE44 estática PASS; CE45 descubrimiento 467/467; CE46 matriz 90/90; CE47 48 axe; CE48 comparación individual; CE49 sin regresiones metodológicas pendientes; CE50 trazabilidad y limitaciones. CE16 exige detectar cobertura incompleta, no falsear PASS si producto falla; CE32 puede quedar pendiente si recurso original no reproducible, declarar limitación, no inventar causa. Criterios 0/50 verificados empíricamente.

**Evidencias:** preservar 20 manifiestos/313 entradas, run-01 original ancla 5009aa2cfd7830fb469f5dc1f519285e562363c2043ab3cbe2a5c0a088837343; nueva evidencia en incidents/instrument-correction-*, preflight/reevaluation-*, discovery/revised-instrument-*, pilot/revised-instrument-*, run-02, final-audit; SHA256SUMS y anclaje GitHub por unidad. Preflight verificar divergencia y fast-forward documental exclusivamente, tres cambios locales autorizados y 12 huellas originales antes de intervención; después registrar nueva huella de suite modificada y preservar restantes. No sobrescribir evidencias. 6.4 manual M01–M08 y HA01–HA12 pendientes; no conformidad WCAG ni aceptación técnica final. Parámetros, escenarios sintéticos y timeout son propuestas sujetas a aprobación. Paso 6 1/7, PT0.5.6.7 5/7, PT0.5.6 6/8, PT0.5 5/8. 6.2 cierre pendiente autorización y verificación documental.

### PT0.5.6.7 — EXEC-004 autorización expresa (2026-12-07)

Dirección responde «Sí» a la solicitud formal EXEC-004 y aprueba íntegramente la especificación 6.2 consolidada en be723eb47bd79cc24b01fc4563bd65e211584603. Autoriza 6.3.1–6.3.7 condicionados a gates: sincronización documental segura y preflight, correcciones I01–I04 exclusivamente en suite complementaria (confirmar ruta efectiva), timeout específico A05 300 s en prueba (85 s por estado, reserva 45 s), general 30 s y servidor 300 s intactos, un worker, cero retries, serial; validación estática e inventario 467/467, VC01–VC12 independientes, piloto cuatro casos, matriz 90/72/18 y 48 axe tras gates satisfactorios, preservación y auditoría comparativa CE01–CE50. Preservar 20 manifiestos/313 entradas, tres cambios locales autorizados y 12 huellas originales antes de intervención; registrar nueva huella de suite y preservar restantes después. STOP ante discrepancias de integridad, cobertura o instrumento. No autoriza cambios Home/recursos, suite axe, E2E, configuración general, dependencias, instalaciones, commit/push técnico, main ni publicación. No aceptación WCAG ni cierre técnico. 6.2 cierre condicionado a verificación documental 6/6; siguiente 6.3.1, sincronización y preflight pendientes.

Cierre formal 6.2 (2026-12-07): CERRADO 6/6, especificación y autorización EXEC-004 persistidas y releídas exactamente en seis maestros. Comparación GitHub a66e1ea7f44bacdd8787d75bb81476607461b996..3a25f7a186af99c91e2354b1b92398da1635cc71: 12 commits, exclusivamente seis maestros, 132 inserciones/0 eliminaciones. CE01–CE50 especificados, verificación empírica pendiente. Paso 6 2/7 (28,6 %), PT0.5.6.7 5/7 (71,4 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 6.3.1 sincronización documental segura y preflight, sin implementación antes de PASS. No aceptación técnica final ni WCAG.

### PT0.5.6.7 — 6.3.1 preflight de implementación (2026-12-07)

Evidencia local aportada por dirección: 6.3.1.1 03:23:14 divergencia 0/42, seis maestros 251 inserciones/0 eliminaciones (comparación GitHub 95489d44021dad1d6b7212dd45bcc78705e8aed1..9ad7580e0496184117f8b752b752a8fe5d1eabaa); 6.3.1.2 03:24:19–37 fast-forward PASS F01–F10, 0/0, 12/12 huellas antes/después, tres cambios preservados; 6.3.1.3 03:25:33–55 PF01–PF12 PASS, 20 manifiestos/313 entradas verificados contra registro, 12/12 huellas dos veces, Node22.23.5 npm10.9.9 Playwright1.65.2 axe4.14.1 Vitest5.1.2, tres ejecutables disponibles (no lanzados), configuración intacta, puerto4322 libre. Suite original tests/a11y/home.accessibility.spec.ts SHA256 3d2b9ad97a9b36f08ef3f2ebbda7a2c054c5556dbcc1732942fdcfa90a8a1db0; copia sellada. Nueva unidad preflight/reevaluation-iXTMweDx, 5 entradas, SHA256SUMS 8e9bfd013e61dcb74d20d89995017b900cb6056ba465476e4b9f71fe03cad627; acumulado 21/318. Resultados locales evaluados desde salida aportada, no acceso directo al equipo. 6.3.1 ejecución PASS 3/3; cierre documental condicionado a relectura 6/6. Siguiente 6.3.2 I04→I01→I02→I03 conforme EXEC-004; antes de editar comprobar nueva divergencia exclusivamente documental y preservar huellas. No pruebas ni cambios técnicos realizados en preflight; CE empíricos pendientes.


### PT0.5.6.7 — 6.3.2.1 implementación I04 (2026-12-07)

Implementación local completada; aceptación empírica pendiente. Consolidación integral K01–K10 PASS según salida aportada por dirección: tipos semánticos PASS, seis controles preservados, código exterior a diagnosePendingImages intacto en última intervención, 11/11 huellas protegidas, puerto 4322 libre. Suite tests/a11y/home.accessibility.spec.ts SHA256 a6e659364aca2ede48acd857d3b850c2d50eb16c12159e7752eb736ebe848427. Fase B: observaciones únicas, plazo objetivo 18 s, errores de cierre y red bloqueantes, evidencia parcial antes de cierre. No garantiza cancelación interna ni reproduce todos los estados DOM; atribución de red conservadora, transición explícita en B, causa original Firefox no demostrada. Intento interrumpido previo no sellado, conservar. No pruebas empíricas nuevas ni commit técnico.

Unidades nuevas bajo incidents/ (5 entradas cada una; anclas SHA256SUMS):
- instrument-correction-I04-aquhNLBV: 35aa1c24c41c0b9a87dce0df9ecedf71ecf6f83abdabe172e9e2c221d1a5304c
- instrument-correction-I04-integration-BWtX0R0b: 0cc3774556c140f92487f7470aa7988025f95482b60404fe46639914d2ef2a84
- instrument-correction-I04-phaseB-ZoK2lro6: 353ecd53c5959f99f89fe1ec6c03197e684767db40b817477640dd88701ebd58
- instrument-correction-I04-consolidated-CX1pcHSO: 96310a3449511411e2cd113490cc646b616923c31e3e00e6efd7913d2ff31f23

Acumulado registrado 25 manifiestos/338 entradas (no reverificación integral nueva). 6.3.2.1 implementación 3/3; 6.3.2 1/5; 6.3 1/7; paso 6 2/7; PT0.5.6.7 5/7; PT0.5.6 6/8; PT0.5 5/8. Siguiente: agrupar I01–I03 e integración conforme EXEC-004 y DEC-PT0-EFFICIENCY-001; validaciones posteriores con gates automáticos. No cierre técnico ni conformidad WCAG. Base local reportada dcccb49f7f6eded3ad53c9e00e77cc6f198cb351; sincronización documental segura pendiente antes de siguiente ejecución local.


## Anexo histórico — Prescripciones sustituidas por DEC-PT0-CLOUD-003

No normativo. Conservado para trazabilidad, no ejecutar.

La acreditación inicial de Actions exige G01–G10 según Master Plan §7.7.9: distinguir PASS, FAIL y BLOCKED, verificar externamente activación y custodia, preservar fallos y no aceptar controles sin evidencia. La revisión estática no acredita ejecución. Las modalidades preflight, technical, browser y full se seleccionan por ficha; la aceptación final exige todos los controles aplicables y revisión humana, editorial y científica cuando corresponda. El cierre documental de cada avance requiere relectura remota de los documentos afectados.

## DEC-WEB-THEME-001 · Sistema temático global TGCV Web · 2026-12-15

Aprobado por Dirección. Extender claro, oscuro y automático a toda la plataforma Astro/Starlight, ES/EN, mediante una preferencia persistente única compatible con el contrato de Starlight; automático sigue el sistema operativo y sus cambios. Selector accesible y coherente, sin duplicación en Starlight; conservar elección al navegar, cambiar idioma y recargar; evitar destello de tema incorrecto. Centralizar tokens semánticos de superficies, texto, TG/CV, foco y bordes; preservar composición, copy, rutas y activos aprobados en claro. Oscuro: reutilizar monograma negativo, iconos y variantes SVG trazables; adaptar degradados Hero mediante CSS, conservar fotografías originales salvo necesidad justificada; no invertir automáticamente imágenes. Aplicar DEC-WEB-ILL-002 y criterios de contraste, teclado, foco, reflujo, accesibilidad y equivalencia bilingüe. Validar ambos temas y automático, persistencia y transición Astro/Starlight, cinco viewports, build y no regresión del claro. Extender a Experimenta, Conecta y experiencias interactivas desde su diseño; demostrador completo fuera de la estimación inicial. Correctivo transversal F1/PT2.1, sin nuevo WP ni reapertura administrativa de paquetes cerrados. Primero Home como referencia visual, después Explora, Investiga y Aprende; mantener avance editorial PT2.2/PT2.3 conforme EXEC-003 y GOV-003, sin créditos adicionales. Estimación preliminar no medida: 8–14 horas de agente. Aprobación del requisito y preparación/implementación del candidato, no aceptación visual, integración protegida, publicación ni despacho de Actions.
