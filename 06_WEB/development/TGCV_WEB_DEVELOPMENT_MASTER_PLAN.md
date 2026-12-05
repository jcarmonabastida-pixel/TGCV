# TGCV — Plan maestro de desarrollo e integración web

## 1. Propósito y alcance

Completar la plataforma web del programa de investigación aplicada e innovación TGCV a partir de la Home ya implementada en Astro. Integrar navegación, aprendizaje, investigación, evidencias y experiencias interactivas en una plataforma coherente, bilingüe (ES/EN), accesible y mantenible.

La Home existente es la referencia visual y funcional; no se rediseñará desde cero. Los documentos maestros de 06_WEB (Master Brief, Information Architecture, Content Blueprint, Home Copy y Home Experience) gobiernan el diseño y los contenidos. Este plan gobierna el desarrollo y no sustituye dichos documentos.

## 2. Arquitectura de plataforma

Un único proyecto Astro en web/, con identidad, sistema de diseño, componentes, navegación y convenciones bilingües compartidos. Dos familias de páginas: descubrimiento mediante páginas Astro y profundización mediante Starlight. No instalar una plantilla completa AstroWind sobre la implementación existente.

| Subproyecto | Resultado | Tecnología |
|---|---|---|
| SP1 — Web | Home y páginas de navegación | Astro |
| SP2 — Contenidos detallados | Investigación, fundamentos, libro, guías y legal | Starlight |
| SP3 — Evidencias científicas | Expedientes, resultados y artefactos trazables | Starlight y repositorio científico |
| SP4 — Experiencias interactivas | Playground de Home y demostrador completo | Astro y motores de simulación |

## 3. SP1 — Layout y páginas estáticas

### 3.1 Requisitos comunes

Recuperar los contenidos históricos archivados el 4 de diciembre, seleccionar la información clave y redactar nuevas páginas de extensión y densidad similares a Home. No trasladar automáticamente páginas históricas. Elaborar cada página conforme a los maestros vigentes. Reutilizar sistema de diseño, cabecera, footer y componentes existentes; configurar rutas y enlaces a Starlight. Iterar contenidos y diseño mediante revisión local en escritorio y móvil. Comprobar rendimiento, SEO y accesibilidad antes de aceptar cada página.

### 3.2 Explora

Construir una experiencia que permita comprender la propuesta TGCV y las ideas que la sustentan. Facilitar el acceso a contenidos de profundización sin convertir la página de navegación en un tratado.

### 3.3 Investiga

Presentar la formulación TGCV, las preguntas abiertas, los métodos y la evidencia disponible. Enlazar la investigación detallada y los expedientes científicos correspondientes.

### 3.4 Aprende

- Fundamentos: presentar pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional y construcción de valor; enlazar sus contenidos detallados en Starlight.
- Cursos y guías: presentar el libro Transformational Value, ofrecer un extracto y enlazar su publicación completa en Starlight.
- Lecturas: preparar una sección para futuras publicaciones del programa TGCV.

### 3.5 Experimenta

Ofrecer acceso al demostrador completo como experiencia guiada e interactiva que recorre la cadena de transformación y construcción de valor, junto con su guía de uso en Starlight. Presentar ámbitos y contextos con oportunidades de aplicación de TGCV.

### 3.6 Conecta

Explicar el programa, su gobernanza y las formas de participar y contribuir. Enlazar la guía de contribución. Incorporar un mecanismo de contacto; queda pendiente definir si será un formulario estándar o interactivo de participación.

## 4. SP2 — Contenidos detallados

Construir la biblioteca Starlight integrada con la navegación principal y el sistema de diseño común.

### 4.1 Investigación TGCV

- Visión y posicionamiento.
- Concepto y Core científico.
- Evidencias científicas, preguntas y líneas de investigación abiertas.
- Impacto, canales y vías de transferencia tecnológica, organizativa, industrial y social.
- Mapa de oportunidades.
- Anexo: guía de investigación y evidencias, documentación y artefactos.

### 4.2 Transformational Value

Integrar el libro didáctico completo, respetando su organización editorial:
- Parte I — Comprendiendo las Transformaciones.
- Parte II — Diseñando el Valor.
- Parte III — Evolucionando el Valor.
- Anexos: glosario, referencias, caso de uso, diagramas y otros recursos.

### 4.3 Guías y contenidos institucionales

Integrar la guía de uso del demostrador, la guía de contribución al programa y los contenidos legales y licencias de investigación abierta y software enlazados desde el footer.

La sustitución de la denominación ValueLabOS por TGCVLab es una propuesta pendiente de aprobación de alcance; no ejecutar un renombrado automático.

## 5. SP3 — Evidencias científicas

Identificar todos los expedientes recogidos en la matriz de evidencias. Localizar y analizar la documentación de investigación de cada expediente en GitHub. Recopilar sus artefactos y documentación detallada y preparar su integración en Starlight. Mantener la trazabilidad con las fuentes científicas y no presentar como verificados resultados o artefactos cuya correspondencia no se haya comprobado.

## 6. SP4 — Playground y demostrador completo

### 6.1 Playground de Home

Implementar una experiencia guiada basada en el experimento sintético C10-S Direct ZT que permita observar cómo cambia el conjunto de transformaciones accesibles al modificar una condición del sistema. La experiencia introductoria debe distinguirse del demostrador completo.

### 6.2 Demostrador integrado

Construir una experiencia única de transformación y construcción de valor que aproveche el motor TGCV Full Chain existente y la lógica complementaria del marco VALUE. La correspondencia funcional entre las operaciones TGCV y las fases VALUE requiere diseño específico antes de implementar. No presentar Value Explorer como una segunda aplicación independiente ni basar los requisitos del demostrador en el caso didáctico de la clínica.

### 6.3 Estado y límites de Full Chain

TGCV Full Chain Demo es un prototipo de software desarrollado en torno a un sistema sintético que permite simular la cadena completa de TGCV. El prototipo existe, pero no se han verificado conjuntamente el paquete y la interfaz exactos de una eventual versión descargable. No afirmar que las funciones documentadas están disponibles en un artefacto público.

El prototipo utiliza sistemas sintéticos y reglas operativas propias. Su cálculo de accesibilidad es específico del demostrador: no constituye la función científica canónica de TGCV ni un predictor causal. No es un simulador de sistemas reales ni un producto listo para su despliegue.

Existe un registro de aceptación funcional basado en un recorrido manual local. Esta aceptación se refiere al funcionamiento del paquete probado, no a su validez científica. No se ha verificado que el archivo utilizado sea idéntico al paquete generado para distribución. No presentar enlaces de descarga ni afirmar disponibilidad pública operativa sin verificación.

### 6.4 Marco VALUE y experiencia de usuario

La experiencia debe facilitar la comprensión del contexto y del sistema, la conexión de conocimientos, la exploración de alternativas, la toma de decisiones, la acción y el aprendizaje. El componente de interacción VALUE no es el marco VALUE en sí mismo, no sustituye la sección Value Construction y no debe presentarse como herramienta operativa hasta verificar una implementación utilizable.

## 7. Dirección y ejecución

La dirección del proyecto aprueba decisiones y acepta resultados. ChatGPT prepara arquitectura, planificación, contenidos, instrucciones, revisión y coordinación. Codex analiza el repositorio, implementa, refactoriza y ejecuta pruebas técnicas dentro de paquetes autorizados. WSL proporciona el entorno local de desarrollo, compilación y revisión visual. GitHub es la fuente de verdad para documentación, código y trazabilidad; GitHub Actions proporciona verificación automatizada e integración continua.

El procedimiento común de ejecución, ramas y consolidación se define en [TGCV_WEB_CODEX_WORKFLOW.md](TGCV_WEB_CODEX_WORKFLOW.md). La incorporación inicial de Codex se rige por [TGCV_WEB_CODEX_INITIAL_PROMPT.md](TGCV_WEB_CODEX_INITIAL_PROMPT.md).
