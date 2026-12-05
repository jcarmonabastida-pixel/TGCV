# TGCV — Inicialización del contexto de desarrollo

Actúa como agente de ingeniería de software del programa TGCV.

El objetivo de esta primera tarea es comprender el repositorio, su arquitectura, documentación, estado de implementación y activos reutilizables para preparar el desarrollo de cuatro subproyectos:

1. Layout y páginas de navegación de la web.
2. Contenidos detallados, integración editorial y aprendizaje en Starlight.
3. Evidencias científicas y artefactos de investigación.
4. Playground y demostrador completo de TGCV.

## Restricciones

Esta tarea es exclusivamente de análisis y diagnóstico.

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

Localiza las instrucciones AGENTS.md existentes y determina su ámbito de aplicación. Aplica la jerarquía de instrucciones: raíz, web y ficha del paquete autorizado. Consulta los textos completos preparados en Codex Workflow y distingue borradores de instrucciones activas. La autonomía técnica no autoriza decisiones estratégicas, científicas, editoriales o arquitectónicas, cambios de alcance, ninguna nueva dependencia ni actualización de dependencias, ni publicación. Identifica las referencias Git verificables y versiones de fuentes; prioriza decisiones vigentes del Master Brief frente a material histórico.

### 2. Documentación

Identifica los documentos maestros vigentes de la web, los documentos históricos, el Core científico, la documentación de investigación, la matriz de evidencias y el libro Transformational Value.

Establece qué fuentes son normativas y cuáles son informativas o históricas.

Informa de cualquier contradicción o ausencia de documentación.

### 3. Arquitectura web

Analiza el proyecto Astro existente, su configuración, dependencias, integración de Starlight, rutas, componentes, estilos, tokens, fuentes y estructura de la Home.

Identifica los componentes reutilizables para las restantes páginas de navegación. Comprueba los tokens aprobados TG #176B78, CV #9C542F, fondo #F7F7F4, superficie #E9ECE9, texto #242B31 y texto secundario #667078, IBM Plex Sans, navegación, orden Home, dos CTA Hero y enlaces restantes. Evalúa claridad editorial, accesibilidad y responsive sin modificar nada. Stratus es solo referencia técnica opcional autorizada; no importar su plantilla, dependencias, diseño ni licencias.

### 4. Investigación y evidencias

Localiza la matriz de evidencias, los expedientes científicos y sus artefactos. Consulta el registro de artefactos y la guía de fuentes locales; distingue GitHub, almacenamiento local y Actions. Accede solo a ubicaciones autorizadas, en lectura; no modifiques, elimines, reorganices ni subas masivamente datos originales. No repitas experimentos.

Identifica sus ubicaciones, formatos y relaciones, sin modificar ni reinterpretar los resultados científicos. Consulta el puntero canónico 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md y EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md en main mediante referencias Git de solo lectura, siguiendo EVIDENCE_MATRIX_UPDATE_PROCEDURE_GL-07.md; no uses la matriz web desactualizada ni cambies de rama. Registra discrepancias entre manuscritos y resultados materiales, separa activos científicos y divulgativos, verifica disponibilidad y permisos antes de proponer enlaces, y no decidas licencias ni condiciones de contribución.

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
- Propuesta de instrucciones persistentes para AGENTS.md.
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

## Contexto operativo complementario

El proyecto web reside en web/; utiliza un único Astro con Starlight. La Home aprobada es la referencia visual y funcional, no debe rediseñarse. Examina identidad, tipografías, paleta, superficies, espaciado, cabecera, footer, responsive, navegación bilingüe y conexiones entre descubrimiento y profundización. Consulta el mapa de fuentes autorizadas y distingue fuentes normativas, históricas, científicas y activos de software. El comando de compilación de referencia para futuras tareas de implementación es npm run build desde web/. La incorporación pertenece a F0 y no autoriza construir páginas. El objetivo del demostrador es una experiencia integrada, no dos aplicaciones independientes. No inventes fuentes, resultados o funcionalidades verificadas.

## Instrucciones permanentes de integración editorial aplicables a la inicialización

### Independencia de la fuente editorial

Los proyectos editoriales independientes conservan la autoridad sobre sus contenidos canónicos.

La integración en la web debe preservar el material editorial aprobado y mantener explícita la procedencia de las fuentes.

No crees versiones editables alternativas de los documentos canónicos.

Las correcciones editoriales deben realizarse en la fuente editorial autorizada e integrarse posteriormente mediante el procedimiento de sincronización aprobado.

## 8. Aprendizaje, Starlight e integración editorial continua

### 8.1. Proyecto editorial independiente

TRANSFORMATIONAL VALUE sigue siendo un proyecto editorial independiente, coordinado con el proyecto de desarrollo web TGCV.

El proyecto editorial es responsable de:

- La arquitectura y el desarrollo conceptual del libro.
- La redacción, traducción y revisión editorial de los capítulos.
- La revisión científica y la aprobación de los contenidos.
- La elaboración de figuras, referencias y recursos didácticos.

El proyecto web es responsable de la integración técnica, la presentación, la navegación, la accesibilidad y la publicación autorizada.

### 8.2. Fuente editorial canónica única

La fuente canónica del libro se mantiene en la rama strategy/transformational-value-learning.

Cada capítulo y recurso editorial asociado debe tener una única fuente editorial canónica.

El contenido integrado en la web Astro es una representación derivada, no una versión editorial independiente y editable.

No modifiques el contenido canónico del libro desde la rama de desarrollo web.

Si se requieren correcciones editoriales, comunícalas al proyecto editorial e integra la versión corregida después de su aprobación.

### 8.3. Integración editorial continua

SP2 incluye el desarrollo y mantenimiento de un mecanismo reproducible de integración editorial.

El mecanismo de integración debe:

- Identificar contenidos editoriales nuevos y actualizados.
- Verificar su estado de aprobación antes de integrarlos.
- Recuperar los contenidos desde una referencia Git explícita.
- Preservar la procedencia de las fuentes y la trazabilidad de las versiones.
- Integrar capítulos, traducciones, figuras, glosarios, referencias y recursos didácticos aprobados.
- Aplicar únicamente las transformaciones técnicas necesarias.
- Actualizar la navegación y las referencias cruzadas de Starlight.
- Detectar cambios editoriales y discrepancias de integración.
- Generar un informe de validación e integración.

Revisa y reutiliza, cuando proceda, la prueba de concepto existente de la versión preliminar de aprendizaje y sus mecanismos de preparación de contenidos.

No introduzcas una nueva arquitectura de sincronización sin evaluar las capacidades existentes.

### 8.4. Integridad editorial

Preserva los capítulos de Transformational Value revisados y aprobados.

Adapta la presentación, la navegación, las referencias y el formato técnico sin introducir cambios editoriales innecesarios.

Valida que las transformaciones técnicas preservan el significado, la estructura, el alcance científico y la integridad del material original aprobado.

No integres automáticamente borradores no aprobados ni sobrescribas las fuentes editoriales canónicas.

### 8.5. Experiencia de aprendizaje

Proporciona soporte para:

- Lectura progresiva.
- Navegación jerárquica y contextual.
- Índices de capítulos.
- Búsqueda.
- Acceso al glosario.
- Referencias bibliográficas.
- Referencias cruzadas.
- Notación matemática.
- Diagramas y recursos didácticos.
- Experiencias de aprendizaje equivalentes en español e inglés.

Mantén la distinción entre TGCV, Transformational Value, VALUE y el ecosistema de software propuesto.

No crees una segunda web de producción independiente para los contenidos de aprendizaje.

### 8.6. Controles de integración y publicación

La sincronización editorial debe ser unidireccional, desde la fuente editorial canónica hacia su representación web.

No fusiones ramas editoriales completas únicamente para recuperar contenidos aprobados.

Valida cada integración antes de consolidarla en la rama de integración web.

La integración de contenidos no constituye una autorización de publicación pública.

Mantén la capacidad de integrar futuros capítulos y recursos aprobados con independencia del ciclo inicial de desarrollo web.

Consulta la PoC existente y determina capacidades y carencias del mecanismo de sincronización sin implementar ni modificar contenidos durante la auditoría inicial.
