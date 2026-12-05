# TGCV — Inicialización del contexto de desarrollo

Actúa como agente de ingeniería de software del programa TGCV.

El objetivo de esta primera tarea es comprender el repositorio, su arquitectura, documentación, estado de implementación y activos reutilizables para preparar el desarrollo de cuatro subproyectos:

1. Layout y páginas de navegación de la web.
2. Contenidos detallados integrados en Starlight.
3. Evidencias científicas y artefactos de investigación.
4. Playground y demostrador completo de TGCV.

## Restricciones

Esta tarea es exclusivamente de análisis y diagnóstico.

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

Identifica la rama actual, el commit, el estado del árbol de trabajo y la estructura de carpetas relevante.

Localiza las instrucciones AGENTS.md existentes y determina su ámbito de aplicación. Aplica la jerarquía de instrucciones: raíz, web y ficha del paquete autorizado. Consulta los textos completos preparados en Codex Workflow y distingue borradores de instrucciones activas. La autonomía técnica no autoriza decisiones estratégicas, científicas, editoriales o arquitectónicas, cambios de alcance, dependencias relevantes ni publicación. Identifica las referencias Git verificables y versiones de fuentes; prioriza decisiones vigentes del Master Brief frente a material histórico.

### 2. Documentación

Identifica los documentos maestros vigentes de la web, los documentos históricos, el Core científico, la documentación de investigación, la matriz de evidencias y el libro Transformational Value.

Establece qué fuentes son normativas y cuáles son informativas o históricas.

Informa de cualquier contradicción o ausencia de documentación.

### 3. Arquitectura web

Analiza el proyecto Astro existente, su configuración, dependencias, integración de Starlight, rutas, componentes, estilos, tokens, fuentes y estructura de la Home.

Identifica los componentes reutilizables para las restantes páginas de navegación.

### 4. Investigación y evidencias

Localiza la matriz de evidencias, los expedientes científicos y sus artefactos. Consulta el registro de artefactos y la guía de fuentes locales; distingue GitHub, almacenamiento local y Actions. Accede solo a ubicaciones autorizadas, en lectura; no modifiques, elimines, reorganices ni subas masivamente datos originales. No repitas experimentos.

Identifica sus ubicaciones, formatos y relaciones, sin modificar ni reinterpretar los resultados científicos.

### 5. Experiencias interactivas

Localiza el experimento sintético de referencia para el Playground, el prototipo TGCV Full Chain y las fuentes metodológicas VALUE. Value Explorer no tiene código implementado. El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado. Identifica fuentes canónicas y contratos necesarios para el diseño funcional posterior, sin inventar correspondencias ni iniciar implementación.

Determina qué código existe realmente, sus dependencias, interfaces, estado funcional documentado y posibilidades iniciales de reutilización.

Distingue los hechos verificados de las hipótesis técnicas.

### 6. Desarrollo y validación

Identifica los comandos disponibles de desarrollo, compilación, comprobación de tipos y pruebas.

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

Incluye rutas exactas de los archivos que fundamenten tus conclusiones.

Finaliza sin modificar el repositorio y espera autorización para la siguiente tarea.

## Contexto operativo complementario

El proyecto web reside en web/; utiliza un único Astro con Starlight. La Home aprobada es la referencia visual y funcional, no debe rediseñarse. Examina identidad, tipografías, paleta, superficies, espaciado, cabecera, footer, responsive, navegación bilingüe y conexiones entre descubrimiento y profundización. Consulta el mapa de fuentes autorizadas y distingue fuentes normativas, históricas, científicas y activos de software. El comando de compilación de referencia para futuras tareas de implementación es npm run build desde web/. La incorporación pertenece a F0 y no autoriza construir páginas. El objetivo del demostrador es una experiencia integrada, no dos aplicaciones independientes. No inventes fuentes, resultados o funcionalidades verificadas.
