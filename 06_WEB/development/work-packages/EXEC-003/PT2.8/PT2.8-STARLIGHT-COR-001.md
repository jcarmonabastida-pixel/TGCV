# DEC-WEB-STARLIGHT-COR-001 · Segmentación de experiencias documentales

Fecha: 2026-12-22. Dirección autoriza persistir el diagrama y tratamiento de cada espacio y preparar un correctivo sencillo, rápido, acotado, antes de la aceptación de PT2.8. No autoriza publicación ni integración automática sin revisión. Base técnica 38f3180258319b301594fc4e8bcec35776d30b35. No nuevo WP.

## Arquitectura

```mermaid
flowchart TD
  W["Web principal TGCV · identidad y navegación global ES/EN"]
  W --> B["Biblioteca de conocimiento · Fundamentos e Investigación"]
  W --> L["Valor Transformacional · experiencia de libro"]
  W --> G["Guías · navegación funcional"]
  W --> J["Área institucional · corpus legal"]
  W --> R["Lecturas · colección editorial Astro"]
  B --- S["Una sola infraestructura Starlight · buscador compartido"]
  L --- S
  G --- S
  J --- S
```

| Espacio | Tratamiento | Acceso y límites |
|---|---|---|
| Fundamentos e Investigación | Biblioteca de conocimiento, sidebar compartido de los dos grupos | Aprende/Investiga y enlaces contextuales. |
| Valor Transformacional | Sidebar exclusivo del Libro, índice, partes, capítulos, ejercicios dentro de sus capítulos, glosario y referencias; etiqueta contextual Libro | Aprende y rutas existentes, fuente editorial y generación PREVIEW_ONLY intactas. En build ordinario, únicamente portada de preview ya prevista. |
| Guías | Sidebar funcional de ecosistema de participación, contribución y demostrador, separado de los corpus conceptuales | CTAs y enlaces existentes, sin nuevo menú principal. |
| Corpus legal | Área institucional de páginas independientes en cuanto a navegación; sidebar exclusivamente legal, etiqueta Legal, acceso desde footer y enlaces contextuales | Para este correctivo se conserva el renderer Starlight y las rutas actuales, evitando migración de layout/URL. Borradores solo en desarrollo, exclusión del build ordinario y contacto inactivo intactos. Una eventual migración a layout Astro independiente es otra decisión, innecesaria para la segmentación. |
| Lecturas | Colección editorial Astro ya aceptada, independiente de Starlight | Sin cambio. |

## Contrato de implementación

Usar middleware de datos de ruta nativo de Starlight para filtrar los grupos y enlaces de la navegación lateral según el contexto de la URL ES/EN, incluidas las páginas de preview. Conservar agrupaciones, jerarquías, enlaces activos, temas, foco, navegación móvil, selector de idioma, tabla de contenidos y búsqueda global Pagefind. La paginación anterior/siguiente no debe traspasar el ámbito. No modificar artículos, contenidos científicos, contratos de sincronización, rutas, enlaces globales, dependencias ni controles de disponibilidad. Etiqueta contextual corta en herramientas documentales para diferenciar Biblioteca, Libro, Guías y Legal. No crear nuevas aplicaciones.

La configuración de generación del Libro reemplaza exactamente el grupo Libro al materializar PREVIEW_ONLY: preservar ese marcador. No levantar gates legales ni editoriales. Sin cambios en main.

## Recepción proporcional

1. Contratos unitarios de clasificación ES/EN, filtrado recursivo, paginación confinada y grupos activos; sin mutar el árbol original.
2. Una compilación de preview existente con Libro, revisión humana representativa a escritorio y móvil: Fundamentos/Investigación juntos, Libro aislado, Guías aisladas, resultados de búsqueda intercontextuales y cambio de idioma. En desarrollo, verificar cuatro enlaces legales y sidebar legal; en build ordinario comprobar que no aparecen rutas/links legales. Sin nueva matriz acumulativa.
3. Verificar diff, SHA, conformidad de Dirección y fast-forward a integración; actualizar el informe PT2.8 para referenciar el nuevo corte solo después de aceptación. Mantener PT5.1 y reservas pendientes.

Estado: diseño autorizado, candidato por preparar y validar. Sin aceptación del resultado técnico todavía.

## Retorno técnico inicial

Candidato [862830e9b881dc13767c33edb1509bf907423f94](https://github.com/jcarmonabastida-pixel/TGCV/commit/862830e9b881dc13767c33edb1509bf907423f94), rama `web/pt2-starlight-context-001`, descendiente directo del SHA consolidado sin divergencia. Cinco archivos: registro de middleware en configuración, middleware de ruta, función de clasificación/filtrado, etiqueta contextual de cabecera y pruebas unitarias. El marcador de preview del Libro, gates, dependencias, rutas y contenidos permanecen intactos. Seis pruebas unitarias ejecutadas localmente sobre los archivos exactos preparados (Node 24.24.0): 6 PASS, 0 FAIL; validación sintáctica de configuración PASS. Identidad remota de rama verificada. Compilación y revisión de navegador aún pendientes; no se atribuye PASS de integración. No se toca la rama acumulativa. Una compilación local con preview del Libro y comprobaciones manuales de navegación antes de decidir integración; no ciclo amplio de QA.

## Recepción local y comprobación humana · 2026-12-22

Sobre el SHA 862830e9b881dc13767c33edb1509bf907423f94, Dirección aporta log WSL Node 22.23.5: seis contratos PASS, generación aislada del Libro PREVIEW_ONLY, 108 páginas estáticas generadas y Pagefind construido (108 HTML), MOI proyección y activos PASS. Primer intento de script falló por instalación tardía de dependencias (unified y JSON vacío derivado); corregido el orden sin cambiar el candidato. Avisos preexistentes de deprecación Markdown, colección i18n, entrada 404 y sitemap; npm informa 4 vulnerabilidades bajas y 6 moderadas, pendientes de evaluación en PT5.1. No ejecutar actualizaciones forzadas. Dirección confirma «La navegación ha funcionado» en preview 4382 y «comprobado» para el espacio legal en desarrollo 4383 (enlaces, páginas legales, navegación exclusiva y selector de idioma según guion facilitado). El log de compilación no genera rutas legales; se conserva el gate. No se afirma una nueva auditoría de accesibilidad ni matriz exhaustiva de dispositivos. Dictamen favorable, pendiente de aceptación expresa e integración definitiva; PT2.8 todavía no cerrado. No nuevas pruebas ni cambios técnicos.


## DEC-WEB-STARLIGHT-COR-001-CLOSE · PT2.8-CLOSE-001 · 2026-12-22

Dirección confirma la navegación y el espacio legal en desarrollo y responde «Autorizado» a la aceptación del correctivo, integración definitiva, aceptación/cierre PT2.8 y F2 y sincronización TRACK. Candidata [862830e9](https://github.com/jcarmonabastida-pixel/TGCV/commit/862830e9b881dc13767c33edb1509bf907423f94) integrada en web/integration-current-001 por fast-forward verificado (1 commit, 5 archivos, 0 divergencias, 0/0 posterior). Seis contratos PASS, compilación local 108 páginas con Pagefind y MOI PASS; recepción humana favorable. Biblioteca, Libro, Guías y área Legal tienen navegación exclusiva según contexto (Fundamentos/Investigación juntos); Lecturas intacta. Se preservan rutas, búsqueda global, PREVIEW_ONLY y aislamiento legal. No se vuelve a ejecutar QA. F2/SP2 aceptado y cerrado con reservas; PT5.1 queda pendiente. Sin publicación ni main. [Acta de cierre](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT2.8/PT2.8-CLOSE-001.md).
