# TGCV Web · Experiment Experience v0.1
**Estado:** borrador de diseño PT1.5 para revisión de Dirección · 17 diciembre 2026. No mandato de implementación, aceptación ni publicación.

## 1. Propósito y recorrido
Experimenta convierte la perspectiva TGCV en experiencias inspeccionables. Distingue exploración de posibilidades, experimentación y aplicación real. Audiencias: visitantes, estudiantes, profesionales e investigadores; no exigir registro.

Hero → Laboratorios → Aplicaciones → continuidad → Footer común. Laboratorios y Aplicaciones son las dos secciones sustantivas exigidas por IA §29.7 y Blueprint §20.5.

## 2. Composición
- Hero integrado, fotografía original generada para revisión, máscara horizontal a la derecha; texto 46%, imagen 50%, sin interferencia; móvil apilado imagen al 100%. No CTA redundante.
- Laboratorios sobre papel/mist. Demostrador Integrado TGCV protagonista: bloque de introducción y secuencia editorial Comprender → Transformar → Construir valor → Aprender, no simulación del instrumento ni sustitución de fases VALUE. Estado explícito. dos bloques secundarios, misma jerarquía; TGCV Playground remite al componente Home, no duplicarlo. TGCV Cross Domain Demo remite a la evidencia transversal. Otras líneas en un desplegable informativo inicialmente cerrado: TGCV Full Chain Demo como antecedente/activo habilitante; Value Explorer y ValueLabOS Preview como propuestas no operativas. No introducir fichas que parezcan productos independientes disponibles.
- Aplicaciones usa fondo arena, tres contextos de trabajo sintético comprobables (agentes IA, infraestructuras digitales, energía y movilidad). No sustituye taxonomías de Home ni catálogo MOI. Enlace editorial al mapa Starlight sin asignar a los ámbitos madurez de aplicación industrial.
- Cierre centrado, invitaciones Investiga, Aprende, Conecta (esta última texto sin enlace hasta existencia de ruta).
- Referencia visual: IBM Plex Sans, tokens reales claro/oscuro, contenedor 82.5rem, separadores finos a ancho completo, enlaces texto/flecha, hover/focus subrayado, jerarquía de Aprende/Investiga. Usar SiteLayout, Header, Footer y Brand de la base acumulada en implementación real; el boceto estático no los sustituye.
- Imagen original para revisión: hero-experimenta-v0.1.webp, generada con ImageGen a partir de solicitud de una fotografía editorial panorámica de intervención humana en un sistema modular de ingeniería experimental, luz natural, foco a derecha, acentos TG/CV, sin texto, símbolos ni marcas. Recurso expresivo, no imagen documental ni evidencia experimental.

## 3. Contrato de destinos
| Elemento | ES | EN | Condición |
|---|---|---|---|
| Experimenta | /experimenta/ | /en/experiment/ | Propuesta de pares públicos; activar conjuntamente en implementación |
| TGCV Playground | /#playground | /en/#playground | Localizador constatado en NewPossibilities.astro; PT4.3 aceptación pendiente, comprobar antes de publicar |
| Cross Domain Demo | /library/research/evidence/comparative-evidence/ | /en/library/research/evidence/comparative-evidence/ | Sección «Contrato común entre dominios»; enlace a evidencia, no guía |
| MOI | /library/research/opportunities/ | /en/library/research/opportunities/ | Destino existente en candidato; no replicar filtros ni catálogo |
| Investiga | /library/research/ | /en/library/research/ | Profundización Starlight |
| Aprende | /library/foundations/ | /en/library/foundations/ | Profundización Starlight |
| Demostrador | — | — | PT4.10 montaje y PT4.11 guía/acta; no activar antes de aceptación |
| Conecta | — | — | PT1.6 pendiente |
| Guía de uso de cada laboratorio | — | — | IA exige guías Starlight; especificar rutas y contenido tras verificar activos; no habilitar enlaces inexistentes |

## 4. Estado y dependencias
PT1.5 puede diseñarse independientemente de realización F4. Track sigue Pendiente; PT4.7/PT4.9/PT4.10 autorizados, lanzamiento diferido; PT4.3 pendiente de aceptación. No convertir autorización en disponibilidad; revisar antes de candidato. El nombre propuesto TGCV Integrated Demonstrator es provisional EN. El laboratorio unificado preserva el diseño aceptado con reservas, no las levanta.

## 5. Comprobaciones de diseño y aceptación futura
- Revisión ES/EN de literalidad Copy y equivalencia; encabezados narrativos; verificación de fuentes y estados.
- Render 1440×900, 1152×900, 900×1152, 390×844, 360×800, ambos temas e idiomas; ningún desbordamiento, contraste, foco visible, teclado y títulos asociados.
- Sin prometer guía o herramienta disponible donde falte; verificar todos los destinos reales, estado activo y cambio ES/EN.
- En implementación: congelar base técnica acumulada aceptada posteriormente, comprobar que contiene todas las correcciones vigentes (incluido MOI solo cuando aceptado), limitar diff, activar rutas y CTA transversales hacia Experimenta, comprobar Home/Explora/Investiga/Aprende/Starlight y Playground. Astro check, pruebas dirigidas, build y GH Actions de QA hospedada. Sin main, publicación ni créditos adicionales.
- El HTML es autónomo y explorable en ambos idiomas y temas, con navegación interna de revisión. No simula backend ni app; los CTA hacia rutas del sitio son muestras visuales sin navegación externa, rutas documentadas arriba.

## 6. Referencias fijadas
- Documentación: 9178aa5cf990e64fc670f828a6ee616d153e5399 (IA §29.7, BP §20.5, Master Brief procedimiento común, TRACK, PT4.8, MOI).
- Referencia visual técnica inspeccionada: 96a270a817156c8bd2ce9ddaf16f54d50cbb8ec2 (web/moi-prototype-001; candidato NO aceptado; no se adopta aún como base de integración). Páginas Aprende/Investiga, Brand, Header, Footer y tokens. 
- Boceto estático: TGCV-Experimenta-boceto-v0.1.html; contiene Hero optimizada e identidad L1 exacta del candidato inspeccionado.

