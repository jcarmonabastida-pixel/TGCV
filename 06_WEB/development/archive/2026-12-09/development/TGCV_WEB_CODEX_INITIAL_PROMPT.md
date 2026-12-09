# TGCV — Inicialización del contexto de desarrollo

## Índice

- [1. Activación y alcance](#1-activación-y-alcance)
- [2. Restricciones](#2-restricciones)
- [3. Trabajo solicitado](#3-trabajo-solicitado)
- [4. Entregable](#4-entregable)

Instrucción ejecutable de diagnóstico inicial de solo lectura, una vez autorizado el inicio de F1.

## 1. Activación y alcance

<a id="activación-y-alcance"></a>

Este diagnóstico inicial se ejecuta en Codex Cloud únicamente después del cierre de PT0 y de la autorización expresa de F1, como paquete de auditoría de solo lectura. El Plan Maestro define la arquitectura híbrida Cloud-first (DEC-PT0-CLOUD-003) y el ciclo de siete pasos; Codex Workflow establece su procedimiento y Acceptance Criteria sus controles. La configuración de Cloud durante PT0 no autoriza este diagnóstico.

Actúa como agente de ingeniería de software del programa TGCV.

El objetivo de esta primera tarea es comprender el repositorio, su arquitectura, documentación, estado de implementación y activos reutilizables para preparar el desarrollo de cuatro subproyectos:

1. Layout y páginas de navegación de la web.
2. Contenidos detallados, integración editorial y aprendizaje en Starlight.
3. Evidencias científicas y artefactos de investigación.
4. Playground y demostrador completo de TGCV.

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

Localiza las instrucciones AGENTS.md existentes y determina su ámbito de aplicación. Aplica la jerarquía de instrucciones: raíz, web y ficha del paquete autorizado. Consulta los textos canónicos vigentes de AGENTS.md raíz y web/AGENTS.md directamente en el checkout autorizado y contrástalos con Codex Workflow; no utilices copias históricas como instrucciones vigentes. Inspecciona en solo lectura el contrato del workflow auxiliar de navegador del Plan Maestro §7.7, su implementación acreditada o pendiente según Development Progress y las referencias de evidencias; no actives Actions ni ejecutes pruebas por esta ficha de diagnóstico. Distingue controles técnicos ejecutables en Codex Cloud y pruebas Playwright/axe-core auxiliares en Actions cuando sean aplicables; no recuperar PC04, CI-004 ni el contrato histórico G01–G10. La autonomía técnica no autoriza decisiones estratégicas, científicas, editoriales o arquitectónicas, cambios de alcance, ninguna nueva dependencia ni actualización de dependencias, ni publicación. Identifica las referencias Git verificables y versiones de fuentes; prioriza decisiones vigentes del Master Brief frente a material histórico.

### 3.2 Documentación

Identifica los documentos maestros vigentes de la web, los documentos históricos, el Core científico, la documentación de investigación, la matriz de evidencias y el libro Transformational Value.

Establece qué fuentes son normativas y cuáles son informativas o históricas.

Informa de cualquier contradicción o ausencia de documentación.

Para SP2, examina la independencia del proyecto editorial TRANSFORMATIONAL VALUE y su fuente canónica en strategy/transformational-value-learning. Aplica íntegramente el apartado 8.1–8.6 de web/AGENTS.md y el principio Editorial source independence del AGENTS raíz. Identifica capítulos, traducciones, figuras, glosarios, referencias y recursos didácticos, su aprobación y procedencia. Audita la PoC de Learning y sus mecanismos de preparación y sincronización; determina capacidades y carencias para la integración reproducible, versionada y unidireccional, las transformaciones técnicas, navegación, índices, referencias cruzadas y controles de fidelidad. Analiza las necesidades de aprendizaje de la sección 8.5 y los cinco paquetes SP2-IE, sin implementar el mecanismo ni modificar contenidos. Distingue correcciones en origen, integración técnica y autorización de publicación.

### 3.3 Arquitectura web

Analiza el proyecto Astro existente, su configuración, dependencias, integración de Starlight, rutas, componentes, estilos, tokens, fuentes y estructura de la Home.

Identifica los componentes reutilizables para las restantes páginas de navegación. Comprueba los tokens aprobados TG #176B78, CV #9C542F, fondo #F7F7F4, superficie #E9ECE9, texto #242B31 y texto secundario #59636B, IBM Plex Sans, navegación, orden Home, dos CTA Hero y enlaces restantes. Examina también superficies, espaciado, cabecera, footer, navegación bilingüe y conexiones entre descubrimiento y profundización. La Home aprobada es la referencia visual y funcional; no la rediseñes. Evalúa claridad editorial, accesibilidad y requisitos responsive de escritorio, tableta y móvil mediante inspección documental y estática; distingue comprobaciones pendientes de navegador sin modificar nada. Distingue Home ES probada históricamente de Home EN pendiente de implementación y validación; identifica carencias para PT1.1.1–PT1.1.3 y la puerta de aceptación bilingüe antes de Explora, conforme a DEC-SP1-BILINGUAL-001, sin ejecutar esos paquetes. Stratus es solo referencia técnica opcional autorizada; no importar su plantilla, dependencias, diseño ni licencias.

### 3.4 Investigación y evidencias

Localiza la matriz de evidencias, los expedientes científicos y sus artefactos. Consulta el registro de artefactos y la guía de configuración de fuentes; distingue GitHub, almacenamiento auxiliar y Actions. Accede solo a referencias remotas autorizadas, en lectura; registra las fuentes auxiliares no disponibles; no modifiques, elimines, reorganices ni subas masivamente datos originales. No repitas experimentos.

Identifica sus ubicaciones, formatos y relaciones, sin modificar ni reinterpretar los resultados científicos. Consulta el puntero canónico 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md y EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md en main mediante referencias Git de solo lectura, siguiendo EVIDENCE_MATRIX_UPDATE_PROCEDURE_GL-07.md; no uses la matriz web desactualizada ni cambies de rama. Registra discrepancias entre manuscritos y resultados materiales, separa activos científicos y divulgativos, verifica disponibilidad y permisos antes de proponer enlaces, aplica DEC-SP3-ARTIFACT-PUBLICATION-001 distinguiendo almacenamiento original y destino público: identifica enlaces públicos versionados existentes, propone destinos para copias seleccionadas de artefactos exclusivamente locales (repositorios científicos preferidos para grandes datasets y paquetes), identifica comprobaciones de correspondencia, integridad y permisos pendientes y limitaciones de acceso. No copies ni subas artefactos, no expongas rutas locales en contenido público ni presupongas permanencia de enlaces Actions; la subida pública requiere autorización independiente del despliegue. No decidas licencias ni condiciones de contribución.

### 3.5 Experiencias interactivas

Localiza el experimento sintético de referencia para el Playground, el prototipo TGCV Full Chain y las fuentes metodológicas VALUE. Value Explorer no tiene código implementado. El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado. Identifica fuentes canónicas y contratos necesarios para el diseño funcional posterior, sin inventar correspondencias ni iniciar implementación.

Determina qué código existe realmente, sus dependencias, interfaces, estado funcional documentado y posibilidades iniciales de reutilización.

Distingue los hechos verificados de las hipótesis técnicas.

### 3.6 Desarrollo y validación

Identifica los comandos disponibles de desarrollo, compilación, comprobación de tipos y pruebas. Comprueba la rama de integración strategy/tgcv-web-master y el procedimiento de siete pasos de Codex Workflow. La compilación npm run build desde web/ será obligatoria en futuras tareas de implementación; no equivale a aceptación. Identifica carencias sin ejecutar cambios.

No ejecutes instalaciones ni tareas que modifiquen el repositorio.

## 4. Entregable

<a id="entregable"></a>

Presenta un informe estructurado que incluya:

- Estado inicial del repositorio.
- Mapa de fuentes documentales.
- Arquitectura actual de Astro y Starlight.
- Inventario de componentes reutilizables.
- Inventario preliminar de activos científicos y demostradores.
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

Incluye rutas exactas de los archivos que fundamenten tus conclusiones.

Finaliza sin modificar el repositorio y espera autorización para la siguiente tarea.
