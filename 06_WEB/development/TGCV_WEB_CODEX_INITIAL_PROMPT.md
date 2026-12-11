# TGCV — Inicialización del contexto de desarrollo

## Índice

- [1. Activación y alcance](#1-activación-y-alcance)
- [2. Restricciones](#2-restricciones)
- [3. Trabajo solicitado](#3-trabajo-solicitado)
- [4. Entregable](#4-entregable)
- [Referencias](#referencias)

Instrucción ejecutable de diagnóstico inicial de solo lectura, una vez autorizado el inicio de F1.

![Función del Codex Initial Prompt](figures/funcion-initial-prompt.svg)

## 1. Activación y alcance

<a id="activación-y-alcance"></a>

Este diagnóstico inicial se ejecuta en Codex Cloud únicamente después del cierre de PT0 y de la autorización expresa de F1, como paquete de auditoría de solo lectura. El Plan Maestro define la arquitectura híbrida Cloud-first con realimentación humana (DEC-PT0-CLOUD-004) y el ciclo de siete pasos; Codex Workflow establece su procedimiento y Acceptance Criteria sus controles. La configuración de Cloud durante PT0 no autoriza este diagnóstico.

Actúa como agente de ingeniería de software del programa TGCV.

El objetivo de esta primera tarea es comprender el repositorio, su arquitectura, documentación, estado de implementación y activos reutilizables para preparar el desarrollo de cuatro subproyectos:

1. Layout y páginas de navegación de la web.
2. Contenidos detallados, integración editorial y aprendizaje en Starlight.
3. Evidencias científicas y artefactos de investigación.
4. Experiencias interactivas: Playground de Home, Demostrador Integrado TGCV en Experimenta y exploradores conceptuales de Learning.

## 2. Restricciones

<a id="restricciones"></a>

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

Aplica las instrucciones permanentes de AGENTS.md raíz y web/AGENTS.md y la ficha autorizada. Verifica su disponibilidad y coherencia antes de iniciar. Comprueba el aislamiento efectivo de auditoría, la referencia Git autorizada, el checkout de Cloud, la visibilidad Solo yo, la red restringida y la ausencia de exposición de credenciales. No amplíes permisos ni cambies a capacidades de desarrollo. Si no puedes acreditar los controles, detente e informa. El repositorio es público: una rama pública no constituye preview privada. No accedas a fuentes externas no autorizadas ni a directorios personales. Las operaciones Git de escritura, integración y publicación requieren autorizaciones independientes.

- No modifiques archivos.
- No instales dependencias.
- No crees ramas ni commits.
- No ejecutes push ni fusiones.
- No inicies experimentos científicos.
- No publiques ningún contenido.
- No asumas que los documentos históricos están vigentes.
- No asumas que un prototipo documentado dispone de una implementación funcional verificada.

## 3. Trabajo solicitado

<a id="trabajo-solicitado"></a>

### 3.1 Estado del repositorio

Identifica la rama actual, el commit, el estado del árbol de trabajo y la estructura de carpetas relevante. Comprueba que el checkout de la tarea Cloud corresponde al repositorio y referencia autorizados, con metadatos Git accesibles dentro del entorno aislado. Reutiliza el checkout existente; no crees worktrees salvo petición expresa. Si falla la comprobación, detente sin ampliar permisos.

Localiza las instrucciones AGENTS.md existentes y determina su ámbito de aplicación. Aplica la jerarquía de instrucciones: raíz, web y ficha del paquete autorizado. Consulta los textos canónicos vigentes de AGENTS.md raíz y web/AGENTS.md directamente en el checkout autorizado y contrástalos con Codex Workflow; no utilices copias históricas como instrucciones vigentes. Inspecciona en solo lectura el [Plan Maestro, capítulo 9 y anexo A](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) y [Codex Workflow, capítulo 6](TGCV_WEB_CODEX_WORKFLOW.md). Distingue tres modalidades de trabajo (directa, auxiliar de navegador y con circuito J01–J04) y dos modalidades de realimentación. Plus es la modalidad preferente de realimentación; Codex CLI en Actions con API de pago es auxiliar selectiva, acreditada y expresamente autorizada por paquete/caso. Páginas estáticas y detalle Starlight sin dependencia de API de pago; demás activos Plus por defecto. Playground y demostrador integrado son prioridades de eventual inversión, no autorización de gasto. No escalado automático a pago por fallo o cuota agotada. Retorno automático a Cloud no acreditado; distinguir intervención humana. No credenciales personales Plus en CI. Contrasta las capacidades efectivamente acreditadas con Technical Baseline, Development Progress y Evidence Artifact Register. Identifica el estado de las etapas A, B y C y sus autorizaciones; no presupongas que el circuito automático está operativo. No actives Actions, ejecutes pruebas, invoques API auxiliar, crees credenciales ni lances correcciones. No reactives procedimientos históricos sustituidos. La autonomía técnica no autoriza decisiones estratégicas, científicas, editoriales o arquitectónicas, cambios de alcance, ninguna nueva dependencia ni actualización de dependencias, ni publicación. Identifica las referencias Git verificables y versiones de fuentes; prioriza decisiones vigentes del Master Brief frente a material histórico.

### 3.2 Documentación

Identifica los documentos maestros vigentes de la web, los documentos históricos, el Core científico, la documentación de investigación, la matriz de evidencias y el libro Transformational Value.

Establece qué fuentes son normativas y cuáles son informativas o históricas.

Informa de cualquier contradicción o ausencia de documentación.

Para SP2, examina la independencia del proyecto editorial TRANSFORMATIONAL VALUE y su fuente canónica en strategy/transformational-value-learning. Aplica las disposiciones vigentes de integración editorial de web/AGENTS.md y el principio Editorial source independence del AGENTS raíz. Identifica capítulos, traducciones, figuras, glosarios, referencias y recursos didácticos, su aprobación y procedencia. Audita la PoC de Learning y sus mecanismos de preparación y sincronización; determina capacidades y carencias para la integración reproducible, versionada y unidireccional, las transformaciones técnicas, navegación, índices, referencias cruzadas y controles de fidelidad. Analiza las necesidades de aprendizaje definidas en las instrucciones vigentes y los cinco paquetes SP2-IE, sin implementar el mecanismo ni modificar contenidos. Distingue correcciones en origen, integración técnica y autorización de publicación.

### 3.3 Arquitectura web

Analiza el proyecto Astro existente, su configuración, dependencias, integración de Starlight, rutas, componentes, estilos, tokens, fuentes y estructura de la Home.

Identifica los componentes reutilizables para las restantes páginas de navegación. Comprueba los tokens aprobados TG #176B78, CV #9C542F, fondo #F7F7F4, superficie #E9ECE9, texto #242B31 y texto secundario #59636B, IBM Plex Sans, navegación, orden Home, dos CTA Hero y enlaces restantes. Examina también superficies, espaciado, cabecera, footer, navegación bilingüe y conexiones entre descubrimiento y profundización. La Home aprobada es la referencia visual y funcional; no la rediseñes. Evalúa claridad editorial, accesibilidad y requisitos responsive de escritorio, tableta y móvil mediante inspección documental y estática; distingue comprobaciones pendientes de navegador sin modificar nada. Distingue Home ES probada históricamente de Home EN pendiente de implementación y validación; identifica carencias para PT1.1.1–PT1.1.3 y la puerta de aceptación bilingüe antes de Explora, conforme a DEC-SP1-BILINGUAL-001, sin ejecutar esos paquetes. Stratus es solo referencia técnica opcional autorizada; no importar su plantilla, dependencias, diseño ni licencias.

### 3.4 Investigación y evidencias

Localiza la matriz de evidencias, los expedientes científicos y sus artefactos. Consulta el registro de artefactos y la guía de configuración de fuentes; distingue GitHub público, custodia privada autorizada TGCV-Evidence, almacenamiento auxiliar y Actions. No accedas a la custodia privada sin autorización específica; registra las referencias disponibles y las limitaciones. Accede solo a referencias remotas autorizadas, en lectura; registra las fuentes auxiliares no disponibles; no modifiques, elimines, reorganices ni subas masivamente datos originales. No repitas experimentos.

Identifica sus ubicaciones, formatos y relaciones, sin modificar ni reinterpretar los resultados científicos. Consulta el puntero canónico 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md y EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md en main mediante referencias Git de solo lectura, siguiendo EVIDENCE_MATRIX_UPDATE_PROCEDURE_GL-07.md; no uses la matriz web desactualizada ni cambies de rama. Registra discrepancias entre manuscritos y resultados materiales, separa activos científicos y divulgativos, verifica disponibilidad y permisos antes de proponer enlaces, aplica DEC-SP3-ARTIFACT-PUBLICATION-001 distinguiendo almacenamiento original y destino público: identifica enlaces públicos versionados existentes, propone destinos para copias seleccionadas de artefactos exclusivamente locales (repositorios científicos preferidos para grandes datasets y paquetes), identifica comprobaciones de correspondencia, integridad y permisos pendientes y limitaciones de acceso. No copies ni subas artefactos, no expongas rutas locales en contenido público ni presupongas permanencia de enlaces Actions; la subida pública requiere autorización independiente del despliegue. No decidas licencias ni condiciones de contribución.

**DEC-CLOUD-EXCHANGE-002.** TGCV-Exchange es el canal privado auxiliar de intercambio temporal bidireccional Codex Cloud–ChatGPT, acreditado para texto inocuo en T04; preferir entrega nativa cuando se acredite. TGCV-Evidence se reserva exclusivamente a custodia permanente autorizada; TGCV conserva autoridad canónica. La ficha delimita archivos, dirección, destino y límites; no concede acceso general ni ejecución. Confirmar privacidad, acceso mínimo y Actions deshabilitado (confirmación administrativa si API indisponible); detener ante falta de confirmación o integridad. Usar rutas únicas, registrar origen, tamaño, SHA-256, manifiesto cuando proceda y commit; recuperar por commit y verificar bytes y rutas seguras. Sin secretos, sobrescritura, publicación, ejecución no autorizada ni ampliación de permisos. Clasificar al cierre: temporal, canónico o evidencia permanente; no eliminar automáticamente ni asumir borrado del historial Git. No usar Base64 manual como canal ordinario. Políticas: [intercambio](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/f17cae82a5f9a71daf6ea2845d6d2ec8b7f9dda1/EXCHANGE_POLICY.md) y [custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md). Este diagnóstico inicial es de solo lectura y no autoriza transferencias.

### 3.5 Experiencias interactivas

Organiza el diagnóstico en las tres líneas de SP4 definidas en el capítulo 6 del Plan Maestro.

**Playground y Demostrador Integrado TGCV.**

Localiza el experimento sintético de referencia para el Playground, el prototipo TGCV Full Chain y las fuentes metodológicas VALUE. Value Explorer no tiene código implementado, según confirmación expresa de Dirección. No busques ni audites una implementación de Value Explorer: recupera exclusivamente las fuentes conceptuales y metodológicas VALUE necesarias para diseñar las futuras capacidades de interacción. El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado. Identifica fuentes canónicas y contratos necesarios para el diseño funcional posterior, sin inventar correspondencias ni iniciar implementación.

**Exploradores conceptuales de Learning.** Consulta la fuente ya localizada y verifica sus objetivos didácticos, capítulos asociados y estado editorial. Fuente canónica editorial: [TV_INTERACTIVE_RESOURCES_SPECIFICATION.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), rama strategy/transformational-value-learning, directorio 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/. Versión 1.0: TV-CE-001, TV-CE-002 y TV-CE-003 identificados y especificados; catálogo global y aprobación integral pendientes, sin código ejecutable recuperado ni implementación acreditada. Fijar revisión autorizada por paquete; SP2 autoridad editorial, SP4 implementación técnica. Identifica activos y código reutilizables, dependencias de SP2, integración prevista en Astro/Starlight y requisitos ES/EN, accesibilidad y responsive. Distingue recursos especificados, implementados y verificados; si no encuentras el catálogo, registra la carencia sin inventarlo. Contrasta PT2.4 y SP2-IE con la propuesta SP4-LR.1–LR.4 de Work Packages. Los identificadores LR son provisionales y no amplían el catálogo aprobado de 46 paquetes. Identifica dependencias, criterios de aceptación didáctica y técnica y carencias de especificación. No desarrolles recursos ni modifiques el libro.

Para Playground, Full Chain y los exploradores de Learning, identifica los activos existentes y, cuando exista código, sus dependencias, interfaces, estado funcional documentado y posibilidades de reutilización. Value Explorer queda excluido de la auditoría de código: sus capacidades se desarrollarán dentro del demostrador integrado.

Distingue los hechos verificados de las hipótesis técnicas.

### 3.6 Desarrollo y validación

Contrasta estáticamente el workflow de navegador autorizado, informes, cobertura E2E/axe y procedimiento de relevo humano. El circuito autónomo está congelado y no bloquea F1. No activar API ni J02–J04. Chrome gestionado no sustituye Playwright.

Identifica los comandos disponibles de desarrollo, compilación, comprobación de tipos y pruebas. Comprueba la rama de integración strategy/tgcv-web-master y el procedimiento de siete pasos de Codex Workflow. La compilación npm run build desde web/ será obligatoria en futuras tareas de implementación; no equivale a aceptación. Identifica carencias sin ejecutar cambios. Contrasta el orden de fases, las dependencias y las puertas de avance de Work Packages con el Plan Maestro y Acceptance Criteria. Distingue aceptación de paquete, subproyecto y versión integrada F5, así como acreditación del entorno y autorización separada de publicación. Comprueba que la guía PT2.7 depende de la aceptación del demostrador; no conviertas auditorías anticipadas en autorizaciones de implementación.

No ejecutes instalaciones, compilaciones, pruebas, workflows ni tareas que modifiquen el repositorio. La revisión de la configuración y los resultados existentes es exclusivamente estática y documental.

### Arquitectura de publicación selectiva

Audita en solo lectura el Plan Maestro §2.1 y DEC-PUB-ORG-001: distingue fuentes canónicas científicas y editoriales de distribución organizativa; identifica necesidades de fichas por ID estable e idioma, reutilización de rutas, manifiesto, enlaces y configuración de destinos públicos. Contrasta SP2, SP3 y F5, registra dependencias de cuenta personal y decisiones pendientes de organización, dominio y alojamiento. No implementes, transfieras repositorios, configures servicios, copies activos ni publiques. Incluye carencias y bloqueos en el diagnóstico; no presupongas infraestructura organizativa disponible.

## 4. Entregable

<a id="entregable"></a>

Presenta un informe estructurado que incluya:

- Estado inicial del repositorio.
- Mapa de fuentes documentales.
- Arquitectura actual de Astro y Starlight.
- Inventario de componentes reutilizables.
- Inventario preliminar de activos científicos y de las tres líneas de SP4, con fuentes, estado y dependencias editoriales de los exploradores.
- Matriz de modalidades de trabajo y realimentación, restricciones económicas y capacidades acreditadas frente a arquitectura objetivo, con referencias y bloqueos.
- Identidad Git y controles de solo lectura comprobados; distinguir PASS, FAIL, BLOCKED y NOT RUN sin simular resultados.
- Dependencias entre los cuatro subproyectos.
- Discrepancias, riesgos y bloqueos.
- Evaluación de las instrucciones persistentes activas de AGENTS.md y propuestas justificadas de mejora, si procede, sin sustituir ni modificar reglas aprobadas.
- Recomendaciones para organizar los paquetes de trabajo.

Para SP2, incluye adicionalmente:

- Mapa de autoridad y fuentes editoriales.
- Inventario de capítulos y recursos con su estado de aprobación.
- Evaluación de las posibilidades de reutilización de la PoC de Learning.
- Análisis de dependencias y necesidades de SP2-IE.1 a SP2-IE.5.
- Propuesta de contrato de integración y controles de fidelidad editorial.
- Riesgos, discrepancias y decisiones pendientes de integración editorial.

Presenta primero una visión comprensible para Dirección: conclusiones, capacidades acreditadas, carencias, dependencias y siguiente paquete propuesto. Utiliza diagramas cuando aclaren relaciones. Conserva rutas exactas, SHA, controles y evidencias en tablas o anexos técnicos del informe, según Plan Maestro B.5. Distingue hechos comprobados de propuestas y no declares aceptaciones ni ejecuciones por inferencia.

Finaliza sin modificar el repositorio y espera autorización para la siguiente tarea. No cierres PT0, no autorices F1 ni PT1.1 por inferencia. Entrega el informe en la sesión; su persistencia y consolidación corresponden a una actuación separada autorizada.

## Referencias

[Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) · [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md) · [Work Packages](TGCV_WEB_WORK_PACKAGES.md) · [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md) · [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md) · [Development Progress](TGCV_WEB_DEVELOPMENT_PROGRESS.md).

[Versión histórica íntegra](archive/2026-12-09/development/TGCV_WEB_CODEX_INITIAL_PROMPT.md). Candidato documental pendiente de aceptación integral; no constituye autorización de lanzamiento.
