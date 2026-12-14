# TGCV — Línea base técnica y visual

## Footer transversal

Por mandato complementario de PT1.3, el pie de Home en 159b177f es la referencia común de todas las páginas ES/EN. Como el Header, se mantiene en un solo componente. Footer.astro delimita las variables de Container dentro del propio pie. Ninguna página redefine sus medidas. Se preservan L1, descriptor, contenido, orden y destinos de la referencia.

| Propiedad | Estándar común |
|---|---|
| Contenedor | Máximo 77.5rem, márgenes laterales de 2.5rem y de 22px hasta 850px inclusive. Sin segundo límite de 64rem |
| Ritmo y texto | Relleno superior de 48px e inferior de 24px, IBM Plex Sans, base de 15px e interlineado 1.6. Títulos de 1rem a 500, descripción de 0.875rem hasta 43ch, listas y línea legal de 0.875rem |
| Más de 64rem | Cuatro columnas de 2.1fr 1fr 1fr 1.35fr, separación de 36px |
| Más de 40rem y hasta 64rem | Dos columnas iguales, separación de 3rem |
| Hasta 40rem | Una columna, separación de 1.5rem. Margen sobre la línea legal de 2rem frente a 3rem en tamaños mayores |

Comparar geometría relativa, contenido y capturas con fuentes cargadas para el mismo idioma y ventana. El [expediente de PT1.3](work-packages/PT1.3/README.md#footer-transversal) registra la verificación. Este estándar sustituye medidas anteriores incompatibles y no modifica AJ-01 a AJ-05.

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
