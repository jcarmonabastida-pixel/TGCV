# TGCV — Procedimiento de desarrollo con Codex

## 1. Entorno y responsabilidades

Trabajar con Codex CLI desde la copia local del repositorio GitHub TGCV en WSL. El proyecto Astro reside en web/ y la revisión local se realiza en http://localhost:4321.

La dirección del proyecto decide alcance, arquitectura, ciencia, contenidos, diseño y aceptación. ChatGPT prepara especificaciones, instrucciones y revisiones. Codex dispone de autonomía técnica dentro del paquete autorizado, pero no puede alterar por iniciativa propia decisiones conceptuales, científicas, editoriales o arquitectónicas aprobadas. GitHub conserva el estado consolidado; GitHub Actions verifica automáticamente cuando corresponda.

## 2. Instrucciones y fuentes

| Nivel | Persistencia | Función |
| --- | --- | --- |
| AGENTS.md raíz | Permanente | Principios generales TGCV y reglas del repositorio |
| web/AGENTS.md | Permanente | Arquitectura web, diseño y desarrollo Astro |
| Prompt de cada paquete | Temporal | Objetivo, alcance y criterios de aceptación |

No concentrar todo el conocimiento en un único prompt. Utilizar el mapa de fuentes autorizadas para recuperar documentación necesaria por tarea. Las instrucciones generales deben exigir GitHub como fuente de verdad, prohibir trabajo directo sobre main, respetar documentación científica y decisiones aprobadas, identificar fuentes vigentes, no usar históricos como especificaciones normativas y no modificar archivos fuera del alcance autorizado.


Versionar las instrucciones permanentes en AGENTS.md en la raíz del repositorio. Codex debe leerlas junto con las instrucciones específicas de web/, los documentos maestros, el código existente y la especificación del paquete antes de actuar. El prompt inicial establece el contexto y solicita el análisis del repositorio. Las instrucciones particulares de cada paquete delimitan el trabajo autorizado.

### 2.1 Requisitos de AGENTS.md raíz

- GitHub es la fuente de la verdad.
- No trabajar directamente sobre main.
- Respetar la documentación científica y las decisiones aprobadas.
- Identificar las fuentes vigentes antes de modificar contenidos.
- No utilizar documentos históricos como especificaciones normativas.
- No modificar archivos fuera del alcance autorizado.
- No presentar como validadas funcionalidades o conclusiones no verificadas.
- No realizar commits, push, fusiones ni publicaciones sin autorización.
- Informar de discrepancias, bloqueos y decisiones pendientes.
- Mantener la trazabilidad de los cambios.

### 2.2 Requisitos de web/AGENTS.md

| Área | Instrucción |
|---|---|
| Arquitectura | Un único proyecto Astro con Starlight |
| Diseño | Reutilizar tokens, estilos y componentes |
| Tipografía | IBM Plex Sans |
| Identidad TG | #176B78 |
| Identidad CV | #9C542F |
| Fondo | #F7F7F4 |
| Superficies | #E9ECE9 |
| Texto | #242B31 |
| Referencia visual | Home aprobada |
| Idiomas | Español e inglés |
| Redacción | Clara, breve y no innecesariamente académica |
| Accesibilidad | Semántica, teclado, contraste y responsive |
| Compilación | Obligatoria antes de cerrar tareas de implementación |
| Documentación | Actualizar maestros cuando cambie una decisión aprobada |

Revisar el web/AGENTS.md existente antes de sustituirlo e integrar sus instrucciones válidas. Preparar ambos archivos en PT0.4. El diagnóstico inicial debe ser contrastable mediante rutas exactas y resultados comprobables; no basta con pedir a Codex que lea el repositorio.

### 2.3 Lectura transversal de fuentes

Consultar las fuentes por rama, commit, ruta y vigencia conforme al mapa autorizado. La matriz científica debe consultarse mediante su puntero canónico en main, en lectura, aunque el desarrollo se realice sobre una rama derivada de strategy/tgcv-web-master. No utilizar la matriz desactualizada de web como autoridad ni fusionar ramas completas para recuperar información. No reabrir el experimento causal sintético cerrado ni modificar sus conclusiones.

### 2.4 Datos y artefactos científicos

- Acceso de solo lectura a los datos experimentales originales.
- No modificar, eliminar ni reorganizar artefactos históricos.
- No incorporar masivamente datos locales al repositorio Git.
- No ejecutar nuevamente experimentos sin autorización.
- No inventar resultados, hashes, referencias ni enlaces de descarga.
- No publicar datos o artefactos sin verificar sus permisos.
- Registrar las discrepancias entre manuscritos y resultados materiales.
- Mantener separados los activos científicos y los activos divulgativos.

Consultar registro de artefactos y mapa autorizado. No confundir autoridad científica con ubicación física. La disponibilidad de Actions depende de retención y preservación. Codex no decide licencias ni condiciones de contribución unilateralmente.

### 2.5 Acceso local controlado

| Ubicación relativa al perfil local | Destino | Acceso |
|---|---|---|
| TGCV-web/ | Todos los SP; único entorno activo web | Escritura controlada |
| Downloads/ | SP3 y SP4; datasets, artefactos, distribuciones | Búsqueda selectiva, solo lectura |
| TGCV/ | SP2, SP3 y SP4; repositorio histórico e investigación | Solo lectura |
| RUST/dataset/ | SP3; datasets Rust | Solo lectura |
| SWIM/ | SP3; simulación y código fuente | Solo lectura |
| TGCV-CANVAS-EVAL/ | SP3 y SP4; evaluación candidata | Solo lectura |
| TGCV-FullChain-demo-20261019/ | SP4; copia histórica Full Chain | Solo lectura |
| TGCV-learning-preview-20261201/ | SP2; publicación didáctica | Solo lectura |
| stratus-tgcv-trial/ | SP1 y PT0.5; prueba tecnológica Astro | Consulta opcional, solo lectura |

Consultar activos concretos, no sincronizar indiscriminadamente repositorios. Resto del perfil fuera de alcance; rutas personales no versionadas. PT0.3 identifica ubicaciones y SP3 verifica materialmente. Stratus contiene estructura Astro completa, pruebas, herramientas de validación, configuración editorial y documentación. Puede servir como referencia técnica opcional para PT0.5, especialmente Vitest, ESLint y controles de calidad. No sustituir el Astro existente, no incorporar automáticamente dependencias ni sistema de diseño y no confundir sus LICENSE y CONTRIBUTING.md con las licencias y normas TGCV. No es fuente normativa.

### 2.6 Diseño integrado SP4

El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado.

## 3. Ramas

La rama de integración web es strategy/tgcv-web-master. No trabajar sobre main ni integrarla sin decisión expresa.

Líneas de trabajo propuestas:
- web/sp1-navigation
- web/sp2-starlight-content
- web/sp3-scientific-evidence
- web/sp4-interactive-experiences

Cuando el alcance sea grande, crear ramas de paquete de menor duración; por ejemplo web/sp1-shared-layout, web/sp1-explora, web/sp1-investiga, web/sp1-aprende, web/sp1-experimenta y web/sp1-conecta. No crear todas anticipadamente. Cada rama debe partir del último estado consolidado al iniciar el paquete. Evitar ramas divergentes prolongadas y cambios masivos que mezclen trabajos independientes.

## 4. Ciclo obligatorio de cada paquete

1. **Sincronización.** Comprobar la rama y el estado local, recuperar el estado vigente de GitHub y actualizar la base sin perder cambios locales.
2. **Especificación.** Definir objetivo, alcance, fuentes, entregables y criterios de aceptación. Resolver discrepancias y obtener autorización antes de implementar.
3. **Rama de trabajo.** Crear una rama limpia desde la base consolidada.
4. **Implementación.** Lanzar Codex dentro del repositorio local. Leer las instrucciones y fuentes aplicables; reutilizar el código y componentes existentes. Limitar los cambios al alcance autorizado.
5. **Validación técnica.** Ejecutar desde web/ `npm run build` y las comprobaciones y pruebas aplicables. Examinar los cambios y resolver errores antes de cerrar.
6. **Validación visual.** Ejecutar el servidor de desarrollo y revisar localhost:4321 en escritorio y móvil. Comprobar contenido, navegación, diseño, comportamiento y accesibilidad.
7. **Iteración.** Corregir los resultados y repetir las validaciones afectadas hasta obtener aceptación.
8. **Consolidación.** Tras aceptación y autorización, crear commits de alcance coherente, subir la rama a GitHub y revisar su integración en strategy/tgcv-web-master. No confundir consolidación con autorización de publicación.
9. **Cierre.** Actualizar los documentos maestros cuando se aprueben cambios que les afecten, registrar el estado real del paquete y verificar que GitHub contiene el código y documentación aceptados.

Este ciclo es común a los cuatro subproyectos. No declarar un paquete cerrado por el mero hecho de que compile: requiere los criterios técnicos, funcionales, editoriales y visuales aplicables y la aceptación correspondiente.
