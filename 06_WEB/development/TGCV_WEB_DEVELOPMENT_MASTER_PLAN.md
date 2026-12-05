# Plan maestro de desarrollo web TGCV
Estado: línea base intermedia CD1, 2026-12-05. Aprobada la arquitectura general; detalle de paquetes sujeto a reconciliación.
## Objetivo y límites
Un proyecto Astro con Starlight, diseño compartido, ES/EN, responsive y accesible. GitHub es fuente de verdad. No despliegue público autorizado. No trabajar en main. No reabrir experimentos cerrados.
## F0 Preparación
PT0.1 sincronización y auditoría; PT0.2 inventario; PT0.3 mapa autorizado; PT0.4 AGENTS; PT0.5 entorno y herramientas; PT0.6 validación línea base; PT0.7 cierre definitivo. CD1 intermedio tras PT0.5.4, antes de PT0.5.5.
## F1 / SP1 Web estática
Layout compartido, identidad, navegación, Home existente, páginas Explora, Investiga, Aprende (Fundamentos, Cursos y guías, Lecturas), Experimenta y Conecta; rutas bilingües, responsive y validación. Respetar orden y copy de Home maestros. No rediseñar sin aprobación.
## F2 / SP2 Contenidos detallados
Starlight: fundamentos, investigación, libro Transformational Value, guías, recursos y textos legales. Integración editorial continua aprobada: IE.1 contrato; IE.2 sincronización reproducible desde ref explícita; IE.3 capítulos y recursos aprobados; IE.4 fidelidad y revisión visual; IE.5 mantenimiento. Rama editorial independiente strategy/transformational-value-learning; representación web derivada, no segunda fuente editable. Correcciones upstream. Reutilizar PoC tras auditoría.
## F3 / SP3 Evidencias
Matriz vigente, selección de claims, trazabilidad, inventario de protocolos y resultados, recuperación selectiva de artefactos, verificación de integridad, dosieres Starlight y revisión científica/editorial. No reruns ni publicación automática de datos.
## F4 / SP4 Playground y demostrador
4.1 auditoría funcional; 4.2 migración y equivalencia Full Chain (auditar JS existente y Python); 4.3 adaptación Full Chain; 4.4 Value Explorer nuevo desde caso documentado, sin código existente según aclaración del responsable; 4.5 experiencia integrada; 4.6 playground Home sintético; 4.7 validación. Preservar original; separar equivalencia técnica de extensión funcional y evidencia científica. Renombrado ValueLabOS no aprobado.
## F5 Validación integrada
Build, rutas, enlaces, fidelidad editorial, accesibilidad, pruebas funcionales, SEO, revisión privada y decisión de publicación separada.
## Gestión
Ramas por paquete/fase derivadas de strategy/tgcv-web-master, integración supervisada, commits verificables. Persistencia incremental tras decisiones y cierres. El desglose fino y criterios por paquete se completarán antes de ejecución; no se declara cerrado el plan detallado.

## Reconstrucción secuencial — bloque B01, páginas 1–4
Estado: requisitos originales recuperados; reconciliación con decisiones posteriores pendiente de revisión secuencial. El plan coordina cuatro líneas sobre un único proyecto Astro, no cuatro sitios independientes. Dos familias: descubrimiento Astro y profundización Starlight. No instalar una plantilla AstroWind completa sobre la implementación existente. Home es referencia visual y funcional, no objeto de rediseño desde cero. Identidad, componentes, navegación y ES/EN compartidos.
### SP1 — Layout y páginas estáticas
Recuperar selectivamente los archivos históricos archivados el 4 de diciembre; generar una primera versión más breve, clara y centrada en información clave, con tamaño y densidad similares a Home. Respetar Master Brief, Information Architecture, Content Blueprint y Experience; reutilizar diseño, cabecera, footer y componentes. Configurar rutas y enlaces a Starlight; iterar diseño y contenido; probar rendimiento, SEO y accesibilidad.
- Explora: experiencia de comprensión de propuesta TGCV e ideas que la sustentan.
- Investiga: formulación, preguntas abiertas, métodos y evidencia disponible.
- Aprende: Fundamentos (resumen y enlaces a pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional y construcción de valor); Cursos y guías (presentación y extracto del libro Transformational Value y enlace a publicación completa); Lecturas (sección preparada para blog TGCV).
- Experimenta: demostrador integrado guiado e interactivo de la cadena completa de transformación y construcción de valor; enlace a guía Starlight; ámbitos y contextos de oportunidad de aplicación.
- Conecta: programa, gobernanza, participación, contribución y enlace a guía; formulario estándar de contacto o interactivo de participación todavía por definir.
### SP2 — Contenidos detallados
Investigación TGCV: visión y posicionamiento; concepto y Core científico; evidencias, preguntas y líneas abiertas; impacto, canales y vías de transferencia tecnológica, organizativa, industrial y social; mapa de oportunidades; anexo guía de investigación y evidencias (documentación y artefactos). Libro Transformational Value: Parte I Comprendiendo las Transformaciones; Parte II Diseñando el Valor; Parte III Evolucionando el Valor; anexos (glosario, referencias, caso de uso, diagramas, etc.). Guía de uso del demostrador, guía de contribución, información legal y licencias de investigación abierta y software enlazadas desde footer. La integración editorial continua se mantiene como ampliación posterior ya registrada, a contrastar en su bloque.
### SP3 — Evidencias científicas
Identificar todos los expedientes de la matriz; analizar repositorio científico; recopilar documentación detallada y artefactos por expediente e integrar en Starlight. No equiparar existencia de carpeta con evidencia aceptada.
### SP4 — Playground y demostrador completo
Playground Home: experiencia guiada basada en experimento sintético de accesibilidad y valor (identificador interno C10-S Direct ZT), observar cambio del conjunto de transformaciones accesibles al modificar una condición del sistema. Demostrador completo: adaptar Full Chain e integrar implementación de Value Explorer en experiencia guiada TGCV y marco complementario.
Full Chain: prototipo existente sobre sistema sintético, reglas operativas propias. Su accesibilidad no es función científica canónica ni predictor causal; no simula sistemas reales ni es producto listo para despliegue. Existe aceptación funcional de recorrido manual local, no validación científica; archivo probado no verificado idéntico al paquete generado para distribución. Paquete e interfaz exactos no verificados conjuntamente; no afirmar funciones descargables ni disponibilidad pública operativa, ni ofrecer enlace de descarga no verificado.
Value Explorer: introducción al razonamiento aplicado organizado por VALUE: comprender contexto y sistema, conectar conocimientos, explorar alternativas, decidir, actuar y aprender. No es VALUE, no sustituye Value Construction, no presentar como herramienta operativa sin implementación utilizable verificada. La aclaración posterior de ausencia de código se mantiene pendiente de contraste en su bloque. TGCVLab como sustitución de ValueLabOS es propuesta de nomenclatura, no cambio aprobado.
### Responsabilidades
Responsable: dirección, decisiones y aceptación. ChatGPT: planificación, arquitectura, contenidos, instrucciones, revisión y coordinación. Codex: análisis, implementación, refactorización y pruebas técnicas. WSL local: desarrollo, compilación y revisión visual. GitHub: fuente de verdad, documentación, código y trazabilidad. Actions: verificación automatizada e integración continua. Autonomía técnica dentro de paquete autorizado, no cambio autónomo de decisiones conceptuales, científicas, editoriales o arquitectónicas.
