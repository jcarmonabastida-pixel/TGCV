# TGCV — Línea base técnica y visual

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

**Referencia técnica acumulativa vigente (2026-12-19):** [e7c7c3337795b68ace61e879ecf942b4b6499bc7](https://github.com/jcarmonabastida-pixel/TGCV/commit/e7c7c3337795b68ace61e879ecf942b4b6499bc7) en `web/integration-current-001` ([PT1.6-CLOSE-001](work-packages/EXEC-002/PT1.6-CLOSE-001.md)). Incorpora por fast-forward Conecta ES/EN, navegación compartida y pruebas focalizadas; 606 PASS acumulados, 0 fallos pendientes, 21 omisiones previstas ([50374253147](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50374253147), [50412233496](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50412233496)). El primer run FALLÓ por una aserción corregida y el segundo superó los 18 casos afectados; no se confunden con regresión integral. Contacto deshabilitado, guía PT2.5 y condiciones PT2.6 pendientes. No promover Libro, main ni publicar.

**Referencia acumulativa anterior (2026-12-18, CTA):** [1b1b848eaf6f4e06351708eec7837afca5ce30df](https://github.com/jcarmonabastida-pixel/TGCV/commit/1b1b848eaf6f4e06351708eec7837afca5ce30df) de `web/integration-current-001`. [Correctivo CTA aceptado](work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md) · [run focalizado PASS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50363986805) (243 PASS, 0 FAIL, 0 omisiones). Integra por fast-forward el correctivo sobre `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5`, base del [acta de integración](work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md) y del run [50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546) (1.512 PASS, 0 FAIL, 48 omisiones previstas). La batería integral no se ha repetido en el SHA actual; para regresión integral utilizar `mode=book` y para CTA, `mode=cta`, ambos sobre preview del Libro ES/EN. Esta referencia prevalece sobre referencias técnicas anteriores para continuidad web, no sobre especificaciones de diseño y autoridad editorial. Base MOI `b34891fcf06b29f32d3cc5ca3718ad8fdde203bc` verificada como antecesor. El Libro se genera desde la fuente editorial `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f` mediante staging determinista y preview aislada, **sin promoción**; el build ordinario sin esta generación no representa la experiencia del Libro validada. Mantener `mode=book` para regresión integral, anclas y rutas exactas; SHA, árbol y fuente editorial fijados. Starlight móvil: selector de idioma mínimo 26 × 26 CSS px; tablas con overflow accesibles por teclado; buscadores del glosario y referencias actúan sobre entradas reales y conservan el contenido y anclas originales. No modifica lockfile, diseño histórico, ni autoriza publicación.

## Referencia vigente · 2026-12-14

[159b177f](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#aj-01-a-aj-05) en web/design-ref-001 fija la referencia técnica y visual ES/EN. Conservar Brand, los criterios de reflujo, la tipografía y los componentes compartidos. Las variantes locales se aplican solo a sus secciones.

## DEC-WEB-DESIGN-REF-001 · 2026-12-14

P1–P5 siguen vigentes. La regla general de cinco elementos conserva 3+2 en escritorio. La excepción de ancho útil se limita a las dos agrupaciones de [Home Experience 3.71](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md#dec-web-design-ref-001-cor-001). El cierre de Explora y la alineación móvil de Práctica son decisiones locales.

## DEC-WEB-TYPOGRAPHY-001

Fuente canónica de composición · revisión 1 · 2026-12-14. Rige Home, Explora, Investiga, Aprende, Experimenta, Conecta, futuras experiencias y Starlight.

1. **Adaptación.** Rigen los cortes, retículas y alineaciones de RESPONSIVE-001 descritos a continuación. Mantener el texto lateral a la izquierda y centrar solo las presentaciones apiladas. Con ampliación, adaptar la fila al espacio efectivo antes de que colisionen sus elementos.
2. **Composición natural.** Sin justificación, guionado automático ni cortes arbitrarios. Heredar `hyphens: none`, conservar guiones editoriales y el idioma. Usar `balance` en títulos breves y `pretty` en prosa cuando resulte útil. Admitir salto de emergencia solo si un término indivisible, URL o identificador excede por sí solo el espacio, especialmente con ampliación. Las fórmulas, código y tablas pueden requerir desplazamiento local.
3. **Ancho útil.** Un solo margen de composición por lado. Medir el interior tras descontar rellenos y separaciones. Títulos, introducciones y experiencias acceden al ancho de su grupo. Conservar reservas de imagen lateral y límites de diagramas. Al apilar, levantar topes heredados del diseño lateral.
4. **Lectura.** Limitar selectivamente la medida de prosa larga. Preservar jerarquía, contraste, blancos, cuerpo y espaciado. Starlight mantiene columna de lectura, navegación, índice y tratamiento técnico propio. Comprobar ES/EN, zoom, ampliación de texto y foco.
5. **Preservación.** No editar copia, recursos, destinos, Brand ni comportamiento para ajustar líneas. Conservar VIS-01 a VIS-05. Las variantes aprobadas se documentan en la experiencia de cada página. Las instrucciones históricas de ancho, guionado o alineación incompatibles quedan sustituidas por estas reglas. Las decisiones de identidad y de retículas permanecen vigentes.

## DEC-WEB-RESPONSIVE-001 · 2026-12-14

### Sistema de diseño compartido

En escritorio, cuatro elementos forman una fila y cinco forman dos filas centradas de tres y dos, con igual anchura y peso. Entre 40rem (excluido) y 64rem (incluido) se usan dos columnas, con el quinto elemento centrado. Hasta 40rem inclusive se usa una. El pie mantiene cuatro columnas de proporción propia en escritorio, dos y una en los mismos cortes. Brand conserva L1, separador y descriptor localizado en ambos extremos.

Mantener el hero lateral mientras quepa. Al apilar, centrar título, introducción, acciones e imagen íntegra. Home apila a 850px y Explora a 768px. Conservar lectura izquierda en desarrollos largos, fichas e interfaces. Aplicar las retículas solo a grupos equivalentes. En Starlight mantener ancho de lectura, índice, navegación y foco, limitar el desplazamiento horizontal local a contenidos intrínsecamente anchos y respetar las variantes propias de diagramas y tablas.

## 1. Plataforma

La web es un proyecto Astro con Starlight integrado. Los componentes, los estilos y las rutas ES/EN pertenecen a la misma aplicación. El diseño parte de la Home implementada y de los maestros aprobados; no se incorpora una segunda plantilla completa.

![Capacidades técnicas](figures/capacidades-tecnicas.svg)

| Capacidad | Situación |
|---|---|
| Desarrollo, unitarias, compilación | Operativos en Codex Cloud en los ensayos realizados |
| Navegación Playwright en Codex Cloud | No acreditada: 0/3 motores navegables en la PoC |
| Navegación en Chrome gestionado | Fixture sintético verificado; no reemplaza Playwright |
| Navegadores en GitHub Actions | Infraestructura acreditada históricamente en tres motores |
| Relevo de informes y correcciones | Modelo humano aprobado; procedimiento por paquete |
| Corrección autónoma en Actions | Congelada; no forma parte del desarrollo ordinario |

La instalación de dependencias y el build no acreditan por sí solos el funcionamiento de una página, su accesibilidad ni la aceptación de un subproyecto.

## 2. Versiones del proyecto

La siguiente tabla procede de la configuración declarada en `web/package.json` de la base auditada. Cada paquete comprueba las versiones instaladas y las diferencias con el lockfile antes de ejecutar.

| Herramienta | Versión declarada |
|---|---|
| Node.js | >=22.23.4 |
| @astrojs/markdown-remark | 7.3.0 |
| @astrojs/starlight | 0.43.2 |
| @fontsource/ibm-plex-sans | 5.3.0 |
| astro | 7.4.14 |
| @astrojs/check | 0.9.12 |
| @axe-core/playwright | 4.14.1 |
| @eslint/js | 10.0.1 |
| @playwright/test | 1.65.2 |
| eslint | 10.16.0 |
| eslint-plugin-astro | 3.2.3 |
| prettier | 3.10.2 |
| prettier-plugin-astro | 1.1.2 |
| typescript | 6.0.3 |
| typescript-eslint | 8.74.0 |
| vitest | 5.1.2 |

Como referencia histórica, la máquina local utilizó Node 22.23.5 y npm 10.9.9. La PoC Cloud comunicó Node 24.22.3 y npm 11.19.1 con instalación y validación satisfactorias. No se actualizan dependencias ni lockfile sin autorización.

## 3. Comandos de desarrollo

Ejecutar desde `web/` y dentro del paquete autorizado. Para instalaciones reproducibles se utiliza `npm ci`, manteniendo el lockfile. El formato de escritura modifica archivos; la comprobación de formato no.

| Comando | Script declarado |
|---|---|
| npm run dev | `astro dev` |
| npm run build | `astro build` |
| npm run preview | `astro preview` |
| npm run astro | `astro` |
| npm run check | `astro check` |
| npm run lint | `eslint .` |
| npm run format:check | `prettier --check "**/*.{astro,js,mjs,cjs,ts,tsx,jsx,css,scss,json}"` |
| npm run format | `prettier --write "**/*.{astro,js,mjs,cjs,ts,tsx,jsx,css,scss,json}"` |
| npm run test | `vitest run` |
| npm run test:watch | `vitest` |
| npm run test:e2e | `playwright test tests/e2e/` |
| npm run test:a11y | `playwright test tests/a11y/` |
| npm run validate | `npm run check && npm run lint && npm run format:check && npm run test && npm run build` |

`validate` incluye tipos, lint, formato, unitarias y build. **No incluye E2E ni accesibilidad**, que se validan por separado.

## 4. Pruebas de navegador

Las suites utilizan Chromium, Firefox y WebKit en escritorio, tableta y móvil. La [ejecución 48833531571, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1), sobre el candidato `8f7ced8950c7d56b567f3ddc253e2acece273ddc`, superó 330 pruebas E2E y 51 de accesibilidad sin fallos, con 42 exclusiones justificadas. La preparación y retirada del sandbox temporal también finalizaron correctamente. Los ZIP originales se recuperaron, se contrastaron mediante SHA-256 y se inspeccionaron.

Axe registró cero violaciones confirmadas, pero una comprobación `incomplete / serious` sobre `aria-label` en dos elementos del selector de idioma. Está pendiente su valoración técnica. La ejecución no valida productos futuros ni sustituye revisiones manuales. El [informe de revisión](work-packages/PT0/PT0-TRANS-05-INDEPENDENT-REVIEW.md) acredita el resultado técnico y la [recepción de custodia](work-packages/PT0/PT0-TRANS-05-CUSTODY-RECEIPT.md) enlaza los originales permanentes. La aceptación final de PT0 requiere decisión de Dirección. El [contrato técnico](technical/TGCV_WEB_BROWSER_VALIDATION_CONTRACT.md) conserva los requisitos de sandbox, cobertura, informes y autorización.

## 5. Inicio seguro y fuentes

Antes de operar se comprueba referencia Git, estado de archivos y permisos. Se utiliza un entorno Cloud de acceso limitado, red restringida y credenciales gestionadas. Las rutas locales inventariadas son solo referencias auxiliares y no conceden acceso remoto.

El aprovisionamiento automático mediante `setup.sh` no quedó acreditado en la PoC: el script sí terminó correctamente en fase agente. Debe distinguirse entre configuración declarada y ejecución observada.

El repositorio TGCV es público. Los artefactos restringidos se custodian en destinos privados autorizados; no se copian al árbol público por conveniencia.

## 6. Diseño reutilizable

La referencia visual se encuentra en los componentes y estilos Astro ya implementados. Los tokens principales son TG `#176B78`, CV `#9C542F`, fondo `#F7F7F4`, superficie `#E9ECE9` y tipografía IBM Plex Sans. Se reutilizan cabecera, footer, contenedores, navegación y componentes de Home antes de añadir otros nuevos.

Los contenidos editoriales y sus recursos mantienen una sola fuente canónica. Los exploradores de Learning usarán la misma plataforma, pero lógica separada de idioma y presentación. El motor Full Chain se audita y adapta antes de reutilizarlo; no se declara implementado un Value Explorer autónomo.

## 7. Referencias y límites

Las ejecuciones de navegador, los resultados de la PoC y las carencias pendientes figuran en el [registro de evidencias](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md). Las autorizaciones técnicas, versiones antiguas de scripts y configuraciones de corrección automática se conservan en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development); no se consideran una segunda línea base vigente.

PT0 y F0 están cerrados; F1 requiere autorización específica y aplicar la validación vigente. El cierre y la publicación necesitan autorización expresa.
