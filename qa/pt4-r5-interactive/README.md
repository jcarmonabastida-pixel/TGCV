# TGCV · Candidato R5 interactivo

Expediente del lanzamiento autorizado por la [revisión 3 de R2-FID-005](https://github.com/jcarmonabastida-pixel/TGCV/blob/02ab6d44a2348cb642a866d88f1930a6cd360960/06_WEB/development/work-packages/EXEC-003/PT4.8/R2-FID-005-MANDATO-CORRECTIVO-INTERACTIVO-R5-v01.md). Base R4 `f60caa15878118b8d83ae423c2544089437bee54`. Rama `web/pt4-demostrador-integrado-r5-interactive`.

## Estado de la comprobación

La [ejecución acumulativa de R5](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50847466822) se fijó al SHA técnico `2b087510ea0113abca070fb0b7728579aaf06312`, con `web=d0308e35a2734e6db0cf72303338d45f25122e49` y `.github=a07400f59f0c3000385ee1d57fe86bfc14b98553`. Chromium y WebKit completaron la acumulativa. En Firefox, ES escritorio y EN tableta siguen sin resultado axe tras dos intentos. Dirección autorizó completar M5 y remitir el candidato a revisión humana con esta reserva. Resolver Q28 en esas dos configuraciones es requisito para la aceptación definitiva. El dictamen de accesibilidad queda parcial. [Dictamen M4](M4-VALIDACION.md) · [Acta de entrega M5](M5-ENTREGA.md)

## Alcance implementado

| Criterios | Superficie | Recorrido de comprobación |
|---|---|---|
| C01–C03 | Entrada, cabecera de caso, recorrido, editores contextuales y actualización por regiones | Abrir caso, editar y cancelar una intervención, comprobar foco, revisión y retorno a la tarea. |
| C04–C06 | Modelizar, Experimentar y Explorar | Editar un actor y una relación, contrastar referencia/variante de Diamond, navegar candidatas y transferir una secuencia. |
| C07–C09 | Evaluar, Realizar y Valorar | Comparar criterios, registrar deliberación o abstención, contrastar la traza con el plan, revisar resultados, límites y borrador A8. |
| C10 | Expediente y sesión | Consultar A1–A8 y A5, conservar borradores y recuperar copias y archivos con identidad y revisión. |
| C11–C12 | Adaptación visual, teclado, ayuda y guía | Tres composiciones, seis anchos CSS, temas e idiomas, zoom del grafo y revisión acompañada de capturas. |

## Cambios de producto y pruebas

| Fichero | Función |
|---|---|
| `web/src/components/demonstrator/IntegratedDemonstrator.astro` | Entrada de casos, anuncio de apertura y carga diferida de la interacción. |
| `web/src/lib/demonstrator/browser.mjs` | Control de editores, contexto de navegación, vigencia de vistas previas y operaciones por contrato. |
| `web/src/lib/demonstrator/presentation.mjs` | Seis instrumentos, selectores y superficies gráficas, evaluaciones, trazas, indicadores y expediente. |
| `web/src/lib/demonstrator/demonstrator.css` | Cuadrículas y reflujo, diagramas comparados, inspector, estados y foco. |
| `web/src/lib/demonstrator/context-editor.mjs` | Editor modal reutilizable con validación, confirmación y retorno de foco. |
| `web/src/lib/demonstrator/diamond-experiment.mjs` y `diamond-experiment.test.js` | Vista previa pura y referencia/variante de Diamond, con verificación de independencia. |
| `web/src/lib/demonstrator/instrument-drafts.mjs` y `instrument-drafts.test.js` | Datos disponibles como borrador revisable de plan, evaluación, traza y resultado. |
| `web/src/lib/demonstrator/value-orientation.mjs` | Enlace contextual del recorrido VALUE y actividades de los ejemplos. |
| `web/src/lib/demonstrator/workspace-dom.mjs` | Actualización localizada de regiones, controles y foco. |
| `web/src/lib/demonstrator/workspace-session.mjs` y `workspace-session.test.js` | Conservación de borradores y posición por caso, ciclo e idioma. |
| `web/tests/e2e/pt4-demonstrator.spec.ts`, `pt4-instruments.spec.ts`, `pt4-journeys.spec.ts` | Aserciones de interacción, recorridos, reflujo, edición, copias, recuperación y capturas. |
| `.github/workflows/tgcv-web-browser-validation.yml` | Validación de la rama y el SHA, tres navegadores, staging, comparación y custodia por perfil. |

## Recepción y reproducción

- [Admisión y nueve composiciones](M0-ADMISION.md), [fundación M1](M1-FUNDACION.md), [instrumentos M2](M2-INSTRUMENTOS.md), [recorridos M3](M3-RECORRIDOS.md) y [validación M4](M4-VALIDACION.md).
- [Matrices correladas](matrices/), [HV-R4 y C01–C12](delta-r5.csv), [evidencia y custodia](CUSTODIA.md).
- [Entorno WSL](WSL.md), [guía ES](GUIA-ES.md), [guide EN](GUIDE-EN.md) y [revisión humana](REVISION-HUMANA.md).

El mandato autoriza hasta 220 créditos incluida la contingencia y protege 110. El control de disponibilidad se conserva en la bitácora privada de Dirección. El registro de cambios se circunscribe a la rama candidata. PT4.11 conserva la recepción humana coordinada.
