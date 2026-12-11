# TGCV — Línea base técnica y visual

La línea base define las herramientas, configuración reproducible y capacidades acreditadas para desarrollar TGCV Web. El Plan Maestro establece la arquitectura y el modelo operativo; Codex Workflow regula su ejecución; Acceptance Criteria define la aceptación; Development Progress registra los resultados.

## 1. Plataforma y capacidades

![Arquitectura de capacidades técnicas](figures/capacidades-tecnicas.svg)

| Capacidad | Entorno principal | Estado |
|---|---|---|
| Desarrollo Astro y Starlight | Codex Cloud | Proyecto existente; instalación y validate parcialmente aceptados |
| Pruebas unitarias y compilación | Codex Cloud | Ejecuciones previas satisfactorias |
| Pruebas funcionales y accesibilidad | GitHub Actions | Tres motores acreditados |
| Realimentación | Revisión humana y Codex Cloud | Modelo operativo aprobado |
| Preview privada | Cloud | Pendiente de acreditar |
| Custodia e intercambio | TGCV / TGCV-Evidence / TGCV-Exchange | Autoridad canónica / custodia permanente / intercambio temporal privado |

El entorno local es un respaldo excepcional autorizado. La acreditación del entorno no equivale a aceptación de producto ni certificación WCAG. La ejecución directa de Playwright en Cloud no está acreditada; los navegadores se validan en Actions. El circuito autónomo permanece congelado y no forma parte de los requisitos de desarrollo.

## 2. Herramientas y versiones

Versiones declaradas en [web/package.json](../../web/package.json) de la referencia auditada. No confundir declaración con instalación efectiva.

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

Node 22.23.5/npm 10.9.9 son referencias históricas; Cloud comunicó Node 24.22.3/npm 11.19.1 con instalación y validate satisfactorios. Verificar versiones efectivas en cada paquete. No actualizar dependencias ni lockfile sin autorización.

## 3. Inicio seguro y ejecución

Repositorio jcarmonabastida-pixel/TGCV; rama de integración strategy/tgcv-web-master; proyecto web/. Verificar repositorio, rama, SHA, upstream, estado y divergencia antes de instalar o ejecutar. Preservar cambios existentes; detenerse ante discrepancias. No reset, clean, stash, merge ni worktree sin autorización. Verificar relectura remota tras consolidar.

Entorno Solo yo, red restringida, dominios de paquetes según necesidad autorizada, SSH deshabilitado, sin secretos expuestos ni puertos públicos. El repositorio TGCV es público. Mantener mínimo privilegio y separar material restringido en destino autorizado. No equiparar instrucciones con controles efectivos.

Setup mínimo y startup skill guardados según Dirección y sincronizados en cloud/setup.sh y cloud/startup-skill.md. La instalación se difiere hasta verificar rama, SHA y autorización. No se acredita ejecución automática del setup. Consultar Plan Maestro capítulos 7–9 y Codex Workflow.

## 4. Comandos de desarrollo

Ejecutar desde web/ únicamente dentro del paquete autorizado. Instalación reproducible mediante `npm ci --engine-strict --strict-peer-deps --include=optional`. Mantener lockfile y no instalar dependencias nuevas sin autorización.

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

validate reúne comprobación de tipos, lint, formato, unitarias y build; no incluye E2E ni accesibilidad. Ejecutar estas últimas mediante la modalidad acreditada. No confundir format (modifica archivos) con format:check.

## 5. Validación de navegadores

El workflow manual permite elegir e2e, a11y o full. Se ejecuta en Ubuntu 24.04, con Chromium, Firefox y WebKit y tres dimensiones por motor. Mantener aislamiento de Chromium y protecciones de los demás motores.

La ejecución full aceptada el 8 de diciembre obtuvo 330 pruebas funcionales y 51 de accesibilidad superadas, ninguna fallida y 42 exclusiones justificadas. Los metadatos y logs fueron verificados; los ZIP no se inspeccionaron. Véase Work Packages anexo A.1 y Development Progress. No repetir evidencia válida sin necesidad.

## 6. Realimentación humana

Arquitectura B (DEC-PT0-CLOUD-004): Codex Cloud realiza ingeniería y corrección; GitHub es fuente de verdad; GitHub Actions ejecuta las pruebas de navegador autorizadas; la realimentación es humana. Chrome gestionado es apoyo opcional, no sustituye Playwright. Sin API correctiva ni circuito autónomo activo. PT0 pendiente de aceptación; F1 requiere autorización expresa.

PoC del 11-12: validación técnica PASS y 8/8 unitarias; 0/3 motores Playwright navegables con controles exigidos; Chrome gestionado 6/6 fixture funcional/responsive/axe, sin integración runner acreditada. Logs temporales no custodiados independientemente. [Informe](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md). Acreditación histórica Actions: 330 E2E, 51 axe, 0 fallos, 42 exclusiones justificadas; no equivale a cobertura actual.

1. Fijar paquete, SHA candidato, workflow y alcance autorizados.
2. Codex Cloud ejecuta validación técnica y prepara pruebas; registrar resultados.
3. Dirección autoriza ejecución Actions aplicable; verificar permisos, disparadores y coste.
4. Recuperar run, intento, SHA, informes y artefactos; verificar identidad, integridad, cobertura y exclusiones.
5. Trasladar fallos a Codex Cloud mediante relevo humano; corregir dentro del alcance y solicitar revalidación autorizada.
6. Revisar resultados, aceptar y consolidar en GitHub con relectura remota. No confundir aceptación con publicación.

Los antecedentes técnicos se conservan en el [registro histórico](https://github.com/jcarmonabastida-pixel/TGCV/tree/56d15f0b5dfc1e9f45e2e304b8d72a65c272d7d2/06_WEB/development).

## 7. Integración editorial

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro antes de elegir tecnología. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar.

Validar preservación de significado, estructura, alcance científico y contenido aprobado; incluir capítulos, traducciones, figuras, glosarios, referencias y recursos didácticos. Mantener navegación contextual, índices, búsqueda, notación matemática y diagramas, experiencias ES/EN equivalentes.


Los exploradores Learning se implementarán en SP4 a partir de especificaciones y objetivos aprobados por SP2. Fuente canónica editorial: [TV_INTERACTIVE_RESOURCES_SPECIFICATION.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), rama strategy/transformational-value-learning, directorio 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/. Versión 1.0: TV-CE-001, TV-CE-002 y TV-CE-003 identificados y especificados; catálogo global y aprobación integral pendientes, sin código ejecutable recuperado ni implementación acreditada. Fijar revisión autorizada por paquete; SP2 autoridad editorial, SP4 implementación técnica. Value Explorer no tiene código implementado; recuperar fuentes metodológicas VALUE, no auditar una implementación inexistente.

### Distribución organizativa objetivo

Plan Maestro §2.1: mantener destinos públicos configurables, rutas de evidencia estables por ID e idioma y manifiesto verificable. Organización, dominio, alojamiento y mecanismo de exportación no están acreditados ni seleccionados; no introducir dependencias o servicios sin autorización. Validar enlaces y ausencia de dependencia obligatoria de cuenta personal en F5 antes de publicación.

### Distribución organizativa objetivo

Plan Maestro §2.1: mantener destinos públicos configurables, rutas de evidencia estables por ID e idioma y manifiesto verificable. Organización, dominio, alojamiento y mecanismo de exportación no están acreditados ni seleccionados; no introducir dependencias o servicios sin autorización. Validar enlaces y ausencia de dependencia obligatoria de cuenta personal en F5 antes de publicación.

## Anexo A. Configuración técnica y referencias

### A.1 Navegadores y seguridad

Workflow manual `.github/workflows/tgcv-web-browser-validation.yml` (blob 29a1e220082fc8131916c68f241b215b72f16c30) obtiene candidato, instala lockfile y navegadores con `--with-deps --no-shell chromium firefox webkit`, prepara Chromium mediante `.github/scripts/tgcv-chromium-sandbox.sh` del candidato y ejecuta suites con `setpriv --no-new-privs`. El script selecciona primera cadena protegida de /opt, /usr/local/lib, /var/lib; rechaza permisos inseguros, verifica ZIP y ELF fijados, instala perfil AppArmor temporal de ruta exacta y retira perfil y staging incluso ante fallo gestionado. Chromium 159.0.8154.6/revisión 1255; actualizar hashes y revisar al cambiar Playwright. No usar fallback sin sandbox. C03.4 observó /opt 0777 y /usr/local/lib protegido. La sonda `.github/scripts/tgcv-chromium-probe.mjs` acredita aislamiento efectivo cuando se requiera recalificación; full no repite la sonda.

Matriz aprobada: escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px. Separar tests/e2e y tests/a11y de Vitest. Mantener ejecución serial inicial, cero reintentos, servidor loopback 4322 independiente, informes y artefactos fuera de Git. No usar fallback sin sandbox. Verificar limpieza y ausencia de procesos residuales. Objetivo WCAG 2.2 AA sin certificación integral.

Configuración publicada en la referencia auditada (consultar archivos efectivos antes de ejecutar):

```ts
import { defineConfig } from '@playwright/test';

const browsers = ['chromium', 'firefox', 'webkit'] as const;

const viewports = [
  { name: 'desktop', width: 1440, height: 900 },
  { name: 'tablet', width: 768, height: 1024 },
  { name: 'mobile', width: 390, height: 844 },
];

export default defineConfig({
  testDir: './tests',
  testMatch: ['e2e/**/*.spec.ts', 'a11y/**/*.spec.ts'],
  fullyParallel: false,
  workers: 1,
  retries: 0,
  timeout: 30_000,
  forbidOnly: true,

  reporter: [['list'], ['html', { open: 'never' }]],

  outputDir: 'test-results',

  use: {
    baseURL: 'http://127.0.0.1:4322',
    headless: true,
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
  },

  projects: browsers.flatMap((browserName) =>
    viewports.map(({ name, width, height }) => ({
      name: `${browserName}-${name}`,
      use: {
        browserName,
        viewport: { width, height },
      },
    })),
  ),

  webServer: {
    command: 'npm run build && npm run preview -- --host 127.0.0.1 --port 4322',
    url: 'http://127.0.0.1:4322',
    reuseExistingServer: false,
    timeout: 120_000,
  },
});
```

Vitest:

```ts
import { configDefaults, defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    environment: 'node',
    exclude: [...configDefaults.exclude, 'tests/e2e/**', 'tests/a11y/**'],
    include: [
      'src/**/*.test.{js,ts}',
      'src/**/*.spec.{js,ts}',
      'tests/**/*.test.{js,ts}',
      'tests/**/*.spec.{js,ts}',
    ],
  },
});
```

### A.2 Entorno Cloud y límites

Informes Cloud comunicados por dirección el 2026-12-08: npm ci y validate acreditados en pruebas anteriores con Node 24.22.3/npm 11.19.1; descarga de los tres motores acreditada, navegación segura 0/3. Chromium sin sandbox utilizable, Firefox falla por uid_map de solo lectura y WebKit carece de seis bibliotecas. Setup v4–v6 no acreditado. No continuar investigación del entorno actual. Paso 2 cerrado documentalmente: setup mínimo y startup skill híbrida guardados en interfaz según confirmación de dirección y sincronizados en cloud/setup.sh (b0b834f8) y cloud/startup-skill.md (bb6b95a8), con relectura remota exacta. La instalación del proyecto se difiere hasta verificar rama, SHA y autorización en la tarea. No se acredita ejecución automática del setup. Mantener red restringida y selección explícita de rama/SHA antes de instalar.

Acreditar preview privada antes de uso. No continuar investigación del entorno de navegadores Cloud actual sin autorización. Los resultados locales no acreditan equivalencia remota.

### A.4 Referencia y conservación histórica

Referencia auditada de este candidato: `95db09b4b6a9c8b859ee2757063e2282f8ed1a7e`. Las versiones declaradas y configuraciones anteriores se recuperaron de esa referencia; no se ejecutaron pruebas nuevas. La [instantánea histórica íntegra](archive/2026-12-09/development/TGCV_WEB_TECHNICAL_BASELINE.md) conserva los procedimientos PT0.1–PT0.5.6.7, configuraciones locales, resultados, controles y regresiones. No ejecutar prescripciones históricas ni ampliar EXEC-004. Los requisitos todavía aplicables deben verificarse en la auditoría exhaustiva de cobertura antes de aceptar la consolidación.

La aceptación de PT0 se registra por separado.

