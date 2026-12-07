# TGCV — Inicialización del contexto de desarrollo

## Reconciliación operativa cloud-first — 2026-12-07

DEC-PT0-CLOUD-001 — reconciliación operativa aprobada por dirección el 2026-12-07. Esta sección prevalece sobre prescripciones anteriores de ejecución local obligatoria; los resultados históricos y criterios de aceptación permanecen intactos. Cloud-first es arquitectura objetivo, no aceptación técnica. PT0 permite únicamente preparación del entorno Codex Cloud bajo autorización específica; la ejecución del Initial Prompt y desarrollo F1 siguen reservados a Fase 1 autorizada. No amplía EXEC-004 ni autoriza publicación, cambios de producto o commits técnicos.

No ejecutar durante PT0. Tras cierre PT0 y autorización F1, iniciar en Codex Cloud sobre referencia consolidada autorizada, verificar identidad de rama, checkout, instrucciones y permisos efectivos de auditoría antes de analizar. No exigir lanzamiento CLI, TOML, NVM local ni clon WSL; sus controles históricos se sustituyen por equivalentes remotos demostrados. Mantener diagnóstico exclusivamente de lectura, sin instalación, escritura, ramas, commits, push, experimentos o publicación. Si no puede garantizarse aislamiento, detenerse. Repositorio público verificado mediante metadatos GitHub: cualquier push puede exponer contenido. Mantener visibilidad existente; entorno Solo yo, red pública general deshabilitada, dominios de paquetes habilitados únicamente según necesidad autorizada, SSH deshabilitado, sin secretos ni puertos públicos. No equiparar instrucciones con controles efectivos. Sustituir perfiles CLI por capacidades remotas verificadas: auditoría de solo lectura y desarrollo limitado al paquete, aislamiento, mínimo privilegio, credenciales gestionadas sin exposición, operaciones Git supervisadas. No ampliar permisos automáticamente. Preview HTTP privada pendiente de verificar antes de uso. Material restringido requiere destino remoto autorizado separado; no crear repositorio ni cambiar visibilidad sin aprobación.


Actúa como agente de ingeniería de software del programa TGCV.

El objetivo de esta primera tarea es comprender el repositorio, su arquitectura, documentación, estado de implementación y activos reutilizables para preparar el desarrollo de cuatro subproyectos:

1. Layout y páginas de navegación de la web.
2. Contenidos detallados, integración editorial y aprendizaje en Starlight.
3. Evidencias científicas y artefactos de investigación.
4. Playground y demostrador completo de TGCV.

## Restricciones

Esta tarea pertenece a F0 y es exclusivamente de análisis y diagnóstico. No autoriza construir páginas. Aplica las instrucciones permanentes completas de AGENTS.md raíz y web/AGENTS.md una vez reconciliadas y activadas; no ejecutes este prompt antes de dicha activación en CD1.4 y verificación en CD1.5, del cierre documental de CD1 y de la autorización expresa de ejecución. La activación no constituye autorización de ejecución. No inventes fuentes, resultados ni funcionalidades verificadas.

Antes de iniciar, el operador debe comprobar el aislamiento efectivo y lanzar Codex desde la raíz TGCV-web con `codex --strict-config --profile tgcv-audit`, tras verificar el inicio interactivo; ambos perfiles ya han superado pruebas reales no interactivas mediante codex exec. No cambiar política de aprobación ni activar revisión automática para eludir restricciones. Si no se ha completado la validación del perfil, informa del bloqueo y espera autorización. No cambies al perfil tgcv-dev ni amplíes permisos. El perfil de auditoría usa approval_policy never, lectura del proyecto, lectura mínima y NVM, red de comandos y web_search deshabilitados y acceso denegado a SSH y configuración gh. Los TOML locales permanecen fuera de Git con permisos 600; consulta Technical Baseline 7.3. Las fuentes externas no están habilitadas inicialmente: consulta únicamente ubicaciones efectivamente autorizadas en lectura; informa de las inaccesibles sin intentar eludir restricciones. No utilices danger-full-access, --add-dir para fuentes históricas ni aprobación automática. Las operaciones Git remotas se realizan separadamente bajo supervisión. Desarrollo local, subida al repositorio público y despliegue requieren autorizaciones independientes. Una rama pública no es una vista previa privada.

- No modifiques archivos.
- No instales dependencias.
- No crees ramas ni commits.
- No ejecutes push ni fusiones.
- No inicies experimentos científicos.
- No publiques ningún contenido.
- No asumas que los documentos históricos están vigentes.
- No asumas que un prototipo documentado dispone de una implementación funcional verificada.

## Trabajo solicitado

### 1. Estado del repositorio

Identifica la rama actual, el commit, el estado del árbol de trabajo y la estructura de carpetas relevante. Comprueba que TGCV-web es un clon independiente completo con metadatos Git propios mediante git rev-parse --absolute-git-dir y git rev-parse --git-common-dir. Si los metadatos están fuera del espacio autorizado o git status falla, informa del bloqueo y detente; no amplíes permisos ni migres el repositorio durante la auditoría. La migración supervisada y la validación de ambos perfiles son condiciones previas.

Localiza las instrucciones AGENTS.md existentes y determina su ámbito de aplicación. Aplica la jerarquía de instrucciones: raíz, web y ficha del paquete autorizado. Consulta los textos completos de AGENTS.md raíz y web/AGENTS.md incorporados en CD1.4 y contrástalos con sus referencias en Codex Workflow; verifica su disponibilidad efectiva en el clon autorizado. La autonomía técnica no autoriza decisiones estratégicas, científicas, editoriales o arquitectónicas, cambios de alcance, ninguna nueva dependencia ni actualización de dependencias, ni publicación. Identifica las referencias Git verificables y versiones de fuentes; prioriza decisiones vigentes del Master Brief frente a material histórico.

### 2. Documentación

Identifica los documentos maestros vigentes de la web, los documentos históricos, el Core científico, la documentación de investigación, la matriz de evidencias y el libro Transformational Value.

Establece qué fuentes son normativas y cuáles son informativas o históricas.

Informa de cualquier contradicción o ausencia de documentación.

Para SP2, examina la independencia del proyecto editorial TRANSFORMATIONAL VALUE y su fuente canónica en strategy/transformational-value-learning. Aplica íntegramente el apartado 8.1–8.6 de web/AGENTS.md y el principio Editorial source independence del AGENTS raíz. Identifica capítulos, traducciones, figuras, glosarios, referencias y recursos didácticos, su aprobación y procedencia. Audita la PoC de Learning y sus mecanismos de preparación y sincronización; determina capacidades y carencias para la integración reproducible, versionada y unidireccional, las transformaciones técnicas, navegación, índices, referencias cruzadas y controles de fidelidad. Analiza las necesidades de aprendizaje de la sección 8.5 y los cinco paquetes SP2-IE, sin implementar el mecanismo ni modificar contenidos. Distingue correcciones en origen, integración técnica y autorización de publicación.

### 3. Arquitectura web

Analiza el proyecto Astro existente, su configuración, dependencias, integración de Starlight, rutas, componentes, estilos, tokens, fuentes y estructura de la Home.

Identifica los componentes reutilizables para las restantes páginas de navegación. Comprueba los tokens aprobados TG #176B78, CV #9C542F, fondo #F7F7F4, superficie #E9ECE9, texto #242B31 y texto secundario #59636B, IBM Plex Sans, navegación, orden Home, dos CTA Hero y enlaces restantes. Examina también superficies, espaciado, cabecera, footer, navegación bilingüe y conexiones entre descubrimiento y profundización. La Home aprobada es la referencia visual y funcional; no la rediseñes. Evalúa claridad editorial, accesibilidad y requisitos responsive de escritorio, tableta y móvil mediante inspección documental y estática; distingue comprobaciones pendientes de navegador sin modificar nada. Distingue Home ES probada históricamente de Home EN pendiente de implementación y validación; identifica carencias para PT1.1.1–PT1.1.3 y la puerta de aceptación bilingüe antes de Explora, conforme a DEC-SP1-BILINGUAL-001, sin ejecutar esos paquetes. Stratus es solo referencia técnica opcional autorizada; no importar su plantilla, dependencias, diseño ni licencias.

### 4. Investigación y evidencias

Localiza la matriz de evidencias, los expedientes científicos y sus artefactos. Consulta el registro de artefactos y la guía de fuentes locales; distingue GitHub, almacenamiento local y Actions. Accede solo a ubicaciones autorizadas, en lectura; no modifiques, elimines, reorganices ni subas masivamente datos originales. No repitas experimentos.

Identifica sus ubicaciones, formatos y relaciones, sin modificar ni reinterpretar los resultados científicos. Consulta el puntero canónico 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md y EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md en main mediante referencias Git de solo lectura, siguiendo EVIDENCE_MATRIX_UPDATE_PROCEDURE_GL-07.md; no uses la matriz web desactualizada ni cambies de rama. Registra discrepancias entre manuscritos y resultados materiales, separa activos científicos y divulgativos, verifica disponibilidad y permisos antes de proponer enlaces, aplica DEC-SP3-ARTIFACT-PUBLICATION-001 distinguiendo almacenamiento original y destino público: identifica enlaces públicos versionados existentes, propone destinos para copias seleccionadas de artefactos exclusivamente locales (repositorios científicos preferidos para grandes datasets y paquetes), identifica comprobaciones de correspondencia, integridad y permisos pendientes y limitaciones de acceso. No copies ni subas artefactos, no expongas rutas locales en contenido público ni presupongas permanencia de enlaces Actions; la subida pública requiere autorización independiente del despliegue. No decidas licencias ni condiciones de contribución.

### 5. Experiencias interactivas

Localiza el experimento sintético de referencia para el Playground, el prototipo TGCV Full Chain y las fuentes metodológicas VALUE. Value Explorer no tiene código implementado. El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado. Identifica fuentes canónicas y contratos necesarios para el diseño funcional posterior, sin inventar correspondencias ni iniciar implementación.

Determina qué código existe realmente, sus dependencias, interfaces, estado funcional documentado y posibilidades iniciales de reutilización.

Distingue los hechos verificados de las hipótesis técnicas.

### 6. Desarrollo y validación

Identifica los comandos disponibles de desarrollo, compilación, comprobación de tipos y pruebas. Comprueba la rama de integración strategy/tgcv-web-master y el procedimiento de nueve pasos de Codex Workflow. La compilación npm run build desde web/ será obligatoria en futuras tareas de implementación; no equivale a aceptación. Identifica carencias sin ejecutar cambios.

No ejecutes instalaciones ni tareas que modifiquen el repositorio.

## Entregable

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
