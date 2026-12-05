# TGCV — Línea base técnica y visual

## 1. Referencia de desarrollo

Repositorio jcarmonabastida-pixel/TGCV. Rama strategy/tgcv-web-master. Home implementada en ec78d8089; base remota auditada ff23f832e (docs(web): record post-relocation link verification and current hashes). Proyecto web/, WSL Ubuntu, revisión http://localhost:4321. Utilizar la raíz local del repositorio como directorio de trabajo.

## 2. Arquitectura y versiones verificadas en la base

| Tecnología | Versión |
|---|---|
| Astro | 7.4.14 |
| Starlight | 0.43.2 |
| IBM Plex Sans | 5.3.0 |
| Markdown Remark | 7.3.0 |
| Node.js requerido | >=22.23.4 |

Starlight integrado en astro.config.mjs con configuración inicial mínima. Estructura en Source Inventory. Existe web/AGENTS.md, no AGENTS.md raíz en la base.

| Comando desde web/ | Función |
|---|---|
| npm run dev | Servidor de desarrollo |
| npm run build | Compilación |
| npm run preview | Previsualización de compilación |
| npm run astro | Acceso a Astro CLI |

No existen scripts específicos de pruebas, linting o comprobación de tipos en package.json en la base auditada. Evaluar en preparación del entorno.

## 3. Procedimiento de sincronización segura

Desde la raíz local TGCV-web en WSL:

```bash
printf '\n--- Estado local ---\n'
git status -sb
printf '\n--- Rama actual ---\n'
git branch --show-current
printf '\n--- Último commit local ---\n'
git log -1 --oneline
printf '\n--- Actualizar referencias remotas ---\n'
git fetch origin
printf '\n--- Último commit remoto web ---\n'
git log -1 --oneline origin/strategy/tgcv-web-master
printf '\n--- Diferencias local/remoto ---\n'
git rev-list --left-right --count HEAD...origin/strategy/tgcv-web-master
```

Fetch actualiza referencias, no modifica archivos de trabajo ni fusiona. Comprobar rama correcta, árbol limpio, ausencia de commits locales pendientes y ausencia de divergencia antes de sincronizar. Si no se cumplen, detener y resolver.

```bash
git pull --ff-only origin strategy/tgcv-web-master
printf '\n--- Estado tras sincronización ---\n'
git status -sb
printf '\n--- Último commit local ---\n'
git log -1 --oneline
printf '\n--- Diferencias local/remoto ---\n'
git rev-list --left-right --count HEAD...origin/strategy/tgcv-web-master
printf '\n--- Documentación web vigente ---\n'
ls -la 06_WEB/
printf '\n--- Archivo del 4 de diciembre ---\n'
ls -la 06_WEB/archive/2026-12-04/
```

Resultado esperado: HEAD coincide con referencia remota, diferencias 0 0, árbol limpio, cinco maestros y archivo histórico correctamente ubicado en la base original. No crear ramas nuevas ni modificar main para esta sincronización.

## 4. Resultado de PT0.1 en el punto de control

| Comprobación | Resultado observado |
|---|---|
| Rama local | strategy/tgcv-web-master |
| Árbol inicial | Limpio |
| Commit local inicial | 34461caed |
| Commit remoto | ff23f832e |
| Commits locales/remotos pendientes | 0 / 8 |
| Divergencia | Ninguna |
| Sincronización | Fast-forward 34461caed..ff23f832e |
| Cambios incorporados | 31 archivos, 285 inserciones, 95 eliminaciones |
| Estado final | Limpio, 0 / 0 |
| Maestros y archivo | Verificados en listado local |
| Compilación local | PASS, salida 0, 23,60 s |

Referencias actualizadas durante fetch: main eb17f4049; research/c10-s-accessibility-value-prototype b0919caed; strategy/transformational-value-learning fc7e6afbe; etiqueta c10s-direct-zt-confirmatory-evidence. Son referencias observadas en la auditoría inicial, no afirmaciones sobre su estado remoto actual.

La auditoría remota no modificó GitHub. La sincronización no generó commit de fusión. PT0.1 cerrado tras la compilación local. PT0.6 requiere todavía verificar la línea base visual.

## 5. Verificación de compilación de referencia

Desde web/ en WSL, sin necesidad de detener el servidor de desarrollo ni reinstalar dependencias:

```bash
printf '\n--- Versión de Node.js ---\n'
node --version
printf '\n--- Versión de npm ---\n'
npm --version
printf '\n--- Dependencias instaladas ---\n'
npm ls --depth=0
printf '\n--- Compilación de referencia ---\n'
npm run build
BUILD_STATUS=$?
printf '\n--- Código de salida de compilación ---\n'
echo "$BUILD_STATUS"
printf '\n--- Estado final del repositorio ---\n'
git status -sb
```

Criterios: Node compatible, dependencias instaladas correctamente, compilación con código 0, ausencia de errores y repositorio limpio después de compilar. Registrar advertencias conocidas sin resolverlas prematuramente.

| Comprobación | Resultado | Estado |
|---|---|---|
| Node.js | v22.23.5 | PASS |
| npm | 10.9.9 | PASS |
| Astro | 7.4.14 | PASS |
| Starlight | 0.43.2 | PASS |
| IBM Plex Sans | 5.3.0 | PASS |
| Compilación | 23,60 segundos | PASS |
| Código de salida | 0 | PASS |
| Generación estática | /404.html y /index.html | PASS |
| Pagefind | Índice generado, 2 HTML | PASS |
| Git | Limpio y sincronizado | PASS |

Dependencias observadas mediante npm ls --depth=0:

```text
@astrojs/markdown-remark@7.3.0
@astrojs/starlight@0.43.2
@emnapi/core@1.11.3 extraneous
@emnapi/runtime@1.11.3 extraneous
@emnapi/wasi-threads@1.2.3 extraneous
@fontsource/ibm-plex-sans@5.3.0
@img/sharp-wasm32@0.35.6 extraneous
@napi-rs/wasm-runtime@1.2.7 extraneous
@tybys/wasm-util@0.10.5 extraneous
astro@7.4.14
tslib@2.9.1 extraneous
```

Build estático en web/dist/, sincronización de contenidos y tipos completadas; 17,83 s de preparación, 5,16 s de construcción, índice Pagefind en 254 ms. Advertencias observadas:

| Advertencia o pendiente | Tratamiento |
|---|---|
| starlight-docs-loader: no hay archivos Markdown/MDX en src/content/docs | F2 — Contenidos Starlight |
| Colección docs vacía o inexistente | F2 |
| Colección i18n vacía o inexistente | F1/F2 — Arquitectura bilingüe |
| Sitemap omitido por ausencia de site en astro.config | F5 — SEO y preparación para publicación |
| Siete dependencias extraneous | PT0.5 — Entorno y reproducibilidad |
| Ausencia de scripts específicos de validación | PT0.5 — Controles técnicos |

Ninguna advertencia bloquea el desarrollo. No eliminar dependencias adicionales ni modificar configuración Astro antes de analizar procedencia y establecer reproducibilidad a partir de package-lock.json.

Línea base documental: cinco maestros, 26 documentos históricos más README según el recuento declarado en la auditoría; los 31 archivos afectados por la sincronización pertenecen a documentación web, sin cambios en implementación Astro. PT0.1: 8/8, cerrado, referencia ff23f832e.

## 6. Requisitos técnicos de integración editorial

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro antes de elegir tecnología. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar.

Validar preservación de significado, estructura, alcance científico y contenido aprobado; incluir capítulos, traducciones, figuras, glosarios, referencias y recursos didácticos. Mantener navegación contextual, índices, búsqueda, notación matemática y diagramas, experiencias ES/EN equivalentes.

## 7. PT0.5 — Entorno de ejecución

Windows: navegador y revisión visual. WSL2 Ubuntu 24.04: Codex CLI, Git y GitHub, Node.js y npm, Astro y Starlight, pruebas automatizadas y validación en navegador. TGCV-web/ es entorno activo; fuentes locales de lectura selectiva y GitHub como fuentes canónicas y consolidación. Mantener entorno existente; en este punto no se prevé trasladar repositorio ni reconstruir Astro.

| Identificador | Actividad |
|---|---|
| PT0.5.1 | Verificación del entorno local |
| PT0.5.2 | Instalación y configuración de Codex CLI |
| PT0.5.3 | Permisos y restricciones de acceso |
| PT0.5.4 | Dependencias y comandos de desarrollo |
| PT0.5.5 | Pruebas automatizadas y calidad del código |
| PT0.5.6 | Validación visual y accesibilidad |
| PT0.5.7 | Controles de integración editorial |
| PT0.5.8 | Flujo Git y consolidación |

| Elemento | Estado de partida |
|---|---|
| WSL2 | Ubuntu 24.04 operativo |
| Node.js | v22.23.5 |
| npm | 10.9.9 |
| Astro | 7.4.14 |
| Starlight | 0.43.2 |
| Compilación Astro | Correcta |
| Repositorio local | Sincronizado en última comprobación |
| Codex CLI | Pendiente de comprobar |
| GitHub CLI | Pendiente de comprobar |
| Herramientas de pruebas | Pendientes de evaluar |

### Perfiles previstos

| Perfil | Uso |
|---|---|
| Auditoría | Inspección de fuentes sin modificaciones |
| Desarrollo | Escritura controlada en TGCV-web/ |
| Recuperación de activos | Lectura selectiva de fuentes experimentales locales |
| Consolidación | Operaciones Git expresamente autorizadas |

No utilizar acceso ilimitado. Separar lectura, escritura y permisos de red; comprobar aislamiento y aprobación efectivos en la instalación. AGENTS.md establece comportamiento, no restricciones técnicas de acceso al sistema de archivos. Los perfiles son conceptuales hasta verificar configuración efectiva.
