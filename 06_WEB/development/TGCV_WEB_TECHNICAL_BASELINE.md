# TGCV — Línea base técnica y visual

## Decisión operativa vigente — DEC-PT0-CLOUD-004 (2026-12-11)

[Decisión aprobada por Dirección](work-packages/PT0/DEC-PT0-CLOUD-004.md). Arquitectura B vigente: Codex Cloud ingeniería y corrección; GitHub fuente de verdad; Actions navegador y control independiente; realimentación humana. Circuito autónomo PT0-TRANS-04B/C y PT0-C-MOUNT-CONTRACT-001 congelados, no bloqueantes para F1. Esta decisión prevalece sobre dependencias históricas contradictorias. R03 abierta, C01–C04 STOP, 7/11 despachos consumidos, cuatro reservados, API 0 USD reportado. PT0 pendiente de aceptación mínima por vía B; F1 no iniciada ni autorizada. Sin nuevos despachos ni cambios técnicos. Mantener todos los requisitos de calidad y aceptación.


## 2026-12-11 · Recepción PT0-CLOUD-NATIVE-POC-001 (no equivale a aprobación de Dirección)

**Evidencia comunicada y recepción documental:** [informe P01–P07](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md), recuperado como declaración del ejecutor; logs temporales no depositados ni revisados independientemente. Codex Cloud: validaciones técnicas PASS, 8/8 unitarias; 0/3 motores Playwright con navegación efectiva y sandbox exigido. Chrome gestionado: fixture funcional/responsive/axe 6/6 PASS, sin integración CDP/Playwright acreditada y sin suite TGCV E2E ejecutada. Arquitectura A **no acreditada**; arquitectura B (Codex Cloud + GitHub Actions navegador + realimentación humana) **recomendada, pendiente de decisión expresa de Dirección**. La automatización avanzada PT0-C/R03 queda no bloqueante si se acepta B, pero R03 abierta y C01–C04 operativos en STOP. 7/11 despachos consumidos, cuatro reservados, ninguno nuevo; API 0 USD. Antes de F1 comprobar workflow navegador, disparadores, suite/a11y, procedimiento de informes y aprobación de puerta. No alterar main ni ejecutar Actions por recepción documental.


Candidato de consolidación documental integral · 2026-12-09

La línea base define las herramientas, configuración reproducible y capacidades acreditadas para desarrollar TGCV Web. El Plan Maestro establece la arquitectura y el modelo operativo; Codex Workflow regula su ejecución; Acceptance Criteria define la aceptación; Development Progress registra los resultados.

## 1. Plataforma y capacidades

![Arquitectura de capacidades técnicas](figures/capacidades-tecnicas.svg)

| Capacidad | Entorno principal | Estado |
|---|---|---|
| Desarrollo Astro y Starlight | Codex Cloud | Proyecto existente; instalación y validate parcialmente aceptados |
| Pruebas unitarias y compilación | Codex Cloud | Ejecuciones previas satisfactorias |
| Pruebas funcionales y accesibilidad | GitHub Actions | Tres motores acreditados |
| Corrección auxiliar automática | GitHub Actions / Codex CLI | Aislamiento y recorridos sintéticos hospedados acreditados; B.3 abierto; C condicionada, no ejecutada |
| Preview privada | Cloud | Pendiente de acreditar |
| Custodia e intercambio | TGCV / TGCV-Evidence / TGCV-Exchange | Autoridad canónica / custodia permanente / intercambio temporal privado |

El entorno local es respaldo excepcional autorizado, no requisito de desarrollo. PT0 permanece abierto; F1 y publicación requieren autorización expresa. La acreditación del entorno no equivale a aceptación de producto ni certificación WCAG.

Plus es la modalidad preferente de realimentación; Codex CLI en Actions con API de pago es auxiliar selectiva, acreditada y expresamente autorizada por paquete/caso. Páginas estáticas y detalle Starlight sin dependencia de API de pago; demás activos Plus por defecto. Playground y demostrador integrado son prioridades de eventual inversión, no autorización de gasto. No escalado automático a pago por fallo o cuota agotada. Retorno automático a Cloud no acreditado; distinguir intervención humana. No credenciales personales Plus en CI.

B: recorridos hospedados 48603795806 y 48607741068 acreditados; B.3 abierto, B12 y CF03/B10 pendientes de aceptación. C: preparación autorizada, ejecución STOP hasta aceptación B12, evidencia hospedada CF03/B10, resolución expresa de cancelación externa y preflight de seguridad. Integración local/artefacto; escritura remota automática no autorizada. Mandato PT0-CLOSURE-INTEGRATED-01: cinco despachos máximos, 30 min, un intento y una invocación correctora por caso, cero reintentos del circuito, presupuesto objetivo 10 USD; no gasto posterior ni F1.

La consulta GitHub confirmó el entorno y su única política de rama exacta. La rama técnica aún no existe y la consulta de normas aplicables devolvió una lista vacía. La consulta de metadatos del secreto devolvió HTTP 403. Protección efectiva, CLI/modelo, transporte API y aislamiento de comandos pendientes de acreditar. [Informe de ejecución](work-packages/PT0/PT0-CLOSURE-INTEGRATED-01-REPORT.md).

Configuración API reportada por Dirección: proyecto TGCV-Web, cuenta tgcv-web-codex, entorno tgcv-codex-feedback limitado a web/pt0-codex-real, secreto OPENAI_API_KEY. Solo J02; preflight acredita protección de rama, credencial y red, compatibilidad CLI/modelo y permisos mínimos. No registrar valor secreto; límite económico no garantiza techo instantáneo.

Preflight de C parcial. Codex CLI local 0.172.0-alpha.2 hizo una única petición a un proveedor loopback desechable y terminó con error ante cada 401, 403 y 429 con ambos reintentos configurados a cero. La protección de la rama técnica, aislamiento de la credencial y compatibilidad del binario definitivo siguen pendientes. [Continuación DEC-PT0-CLOSURE-RESIDUAL-01](work-packages/PT0/PT0-CLOSURE-RESIDUAL-01-REPORT.md).

CF03/B10 PASS hospedado en el vencimiento interno del run 48685796796, intento 1, 44 s, evidencia 16474576545 verificada. Contención ante cancelación externa acreditada parcialmente. C01–C04 NOT RUN y C sigue STOP. [Ejecución hospedada CF03/B10](work-packages/PT0/PT0-CLOSURE-CF03-48685796796.md).

Preflight hospedado sin API completado en el run 48688579260, intento 1, 63 s. H02 PASS en binario/configuración ensayados; H05 PASS de entrega e integración provisional, H06 PASS Playwright/axe en Chromium tablet y móvil. H01, H03 y H04 parciales. C01–C04 con API real siguen STOP. Despachos consumidos 2/6. [Resultado del preflight hospedado](work-packages/PT0/PT0-C-PREFLIGHT-HOSTED-001-REPORT.md).

Ensayo hospedado de frontera C PASS con credencial ficticia, run 48692932227, intento 1, 48 s. Recorrido conjunto CLI–mediador–MCP–LINUX-002–worker verificado y tres negativos rechazados. El PASS se limita a la arquitectura ensayada. C01–C04 API real siguen STOP por puertas administrativas, transporte productivo y conexión terminal. Tres de siete despachos consumidos, cuatro reservados a C. [Resultado del ensayo conjunto CLI–LINUX-002](work-packages/PT0/PT0-C-BOUNDARY-HOSTED-001-REPORT.md).

[PT0-C-TRUST-CLOSURE-001](work-packages/PT0/PT0-C-TRUST-CLOSURE-001/README.md) conserva el registro manual 446927310 como vía propuesta para un consumidor separado hospedado, con entorno J04 sin credenciales y caché offline. La preparación local no acredita el entorno hospedado operativo.

Corrección R01–R03 preparada para revisión independiente. Recibo económico firmado y verificado por el mediador, vínculo de caso y nonce con el workflow y consumo terminal, lanzador J04 con namespaces y testigos de egress. Pruebas focales PASS local; quedan fijación de la clave pública de Dirección, acreditación positiva del J04 aislado, R04 y R05. C01–C04 operativos siguen STOP. [Candidato corregido y pruebas](work-packages/PT0/PT0-C-OPERATIONAL-CORRECTION-001-REPORT.md).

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

## 6. Realimentación automática

El circuito auxiliar J01–J04 utiliza Linux. La etapa A acreditó el aislamiento sintético de Codex CLI con Bubblewrap y perfil AppArmor específico, sin relajar la restricción global. H.1–H.3 cerrados; H.4 cerrado APTO (2026-12-09). B debe acreditar transferencia y corrección distribuida sin API; C debe acreditar inferencia real, protección de credenciales y escritura remota restringida. No activar por defecto ni extrapolar resultados sintéticos. Aplicar Plan Maestro capítulo 9/anexo A, Acceptance Criteria A.2 y web/AGENTS.md. DIAG-003 suspendido; conservar antecedentes y candidato, custodia pendiente.

### 6.1 Riesgo de compatibilidad Git shallow en el circuito auxiliar (observación técnica)

**PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001 · revisión independiente del bloqueo W-001/002/003 (2026-12-11):** [Diagnóstico sistémico](work-packages/PT0/PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001.md). W-003 [run 48796482215](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48796482215) FAIL `WITNESS_FIXTURE/SUBPROCESS/128` antes de J04. En el log de Actions el checkout real empleó `--depth=1`; `fixtures.py` importa ese checkout shallow mediante `git fetch <local> <SHA>` sin profundidad explícita. Experimento independiente con Git 2.47.3 reprodujo fetch con advertencia de raíz shallow rechazada y checkout `FETCH_HEAD` rc128; `git fetch --depth=1`, `--update-shallow` o fuente completa dieron PASS. **Causa histórica probable de W-003, no demostrada sin stderr del Git hospedado**; posible antecedente W-002. Riesgo transversal a W/J01/J02/C04 y terminal. Exigir **una sola corrección integrada y validación de contrato Git shallow/full**, preflight de fixture antes de npm/Chromium, prueba sintética completa de capas, diagnóstico seguro por subcomando y evidencia FAIL separada de prueba positiva J04, sin relajar aislamiento. **No se autoriza otro despacho, código ni publicación**: 6/10 consumidos, 4 productores reservados; C01–C04 y publicación operativa STOP, R03 pendiente, PT0 abierto, Fase 1 no iniciada.

**Base experimental:** Git local 2.47.3, no prueba de ejecución en el runner Git 2.56.1; preservar esta distinción en Acceptance Criteria y en cualquier dictamen de R03. La corrección integrada deberá mantener SHA/ref exactos y confinamiento, y demostrar compatibilidad del fixture con shallow checkout y full checkout sin red adicional ni excepciones permisivas.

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

### A.3 Agente auxiliar

Ubuntu 24.04, Codex CLI 0.175.0, Bubblewrap 0.9.0-1ubuntu0.3, perfil de distribución bwrap-userns-restrict; AppArmor global intacto. Referencia de acreditación R04: [run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416), 18/18 controles PASS. Consultar expediente y manifiesto en Evidence Artifact Register. J01/J04 sin API ni escritura Git; J02 sin sudo ni credenciales Git de escritura; J03 integración determinista sin agente ni API. Verificar identidad, allowlist, integridad, límites, deduplicación, red, protección de pruebas y parada. Mantener autorizaciones independientes de etapas y consumo API. No reactivar macOS ni Landlock.

### A.4 Referencia y conservación histórica

Referencia auditada de este candidato: `95db09b4b6a9c8b859ee2757063e2282f8ed1a7e`. Las versiones declaradas y configuraciones anteriores se recuperaron de esa referencia; no se ejecutaron pruebas nuevas. La [instantánea histórica íntegra](archive/2026-12-09/development/TGCV_WEB_TECHNICAL_BASELINE.md) conserva los procedimientos PT0.1–PT0.5.6.7, configuraciones locales, resultados, controles y regresiones. No ejecutar prescripciones históricas ni ampliar EXEC-004. Los requisitos todavía aplicables deben verificarse en la auditoría exhaustiva de cobertura antes de aceptar la consolidación.

Candidato pendiente de auditoría exhaustiva y aceptación integral.

**PT0-C · Resolución integrada para revisión independiente.** Reproducción del defecto shallow con Git real, corrección en el fixture compartido y verificación del árbol antes de aprovisionar. Diagnóstico seguro por subfase, STOP diferenciado y pruebas locales PASS. R03 hospedada pendiente. C01–C04 STOP, cero nuevos despachos y cero API, 6/10 consumidos y cuatro productores reservados. [Paquete único](work-packages/PT0/PT0-C-INTEGRATED-RESOLUTION-001/README.md).

**PT0-C-TRUST-W-003 · Ensayo hospedado FAIL antes de J04.** Run 48796482215, intento 1, aprovisionamiento exterior y limpieza PASS. Diagnóstico `WITNESS_FIXTURE / SUBPROCESS / 128`; sin evidencia positiva de J04 o Chromium confinado, cero artefactos, reintentos y API. 6/10 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003-HOSTED-001.md).

**PT0-C-TRUST-W-003 · Candidato documental para revisión.** Reproducción Git local, diagnóstico de fases sin salida cruda y controles de evidencia J04 reforzados. La causa hospedada exacta de W-002 permanece indeterminada y R03 sigue sin acreditación positiva. Cero nuevos despachos o API. C01–C04 y publicación operativa STOP, 5/9 despachos, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003/README.md).

**PT0-C-TRUST-W-002 · Corrección npm PASS; acreditación J04 pendiente.** El único nuevo W (48789461959, intento 1) superó el aprovisionamiento y falló posteriormente con `CalledProcessError` sin fase interna identificada. Sin artefactos, reintentos ni API. 5/9 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP; Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-002.md).

**PT0-C-TRUST-W-001 · W ejecutado, J04 no ejecutado.** Aplicadas DEC-PT0-C-TRUST-W-RESIDUAL-001 y DEC-DEV-ADMIN-CONTINUITY-001. Rama auxiliar y árbol verificados, sin actividad inesperada visible antes del despacho. Run 48786842075, intento 1, FAIL antes de J04 por doble carga de `/dev/null` en la configuración npm. Cero artefactos, cero API y cero reintentos. 4/8 consumidos y cuatro productores reservados. C01–C04 STOP, publicación operativa STOP, Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Dictamen W](work-packages/PT0/PT0-C-TRUST-W-001.md).

**PT0-C-INTEGRATED-HOSTED-001 · Acreditación hospedada FAIL en montajes.** Run 48810972658, intento 1. Gate, fixture/TAR exterior y preparación PASS; worker detuvo en `WORKER_MOUNTS / REJECTED / NA`. Artefacto STOP verificado y vinculado a la admisión. Sin prueba positiva J04, sin reintentos ni API. 7/11 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, R03 abierta, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe y evaluación de viabilidad](work-packages/PT0/PT0-C-INTEGRATED-HOSTED-001.md).

**PT0-C · Cautelas de aceptación verificadas localmente.** Candidato único con TAR Git acotado y verificación exterior sin extracción, y STOP ligado al registro y digest de admisión con evidencia positiva J04 explícitamente falsa. 28 pruebas Python y cuatro comprobaciones JavaScript PASS; R03 hospedada pendiente. C01–C04 y publicación operativa STOP, 6/10 despachos consumidos, cuatro productores reservados, cero API, Plus preferente y USD 10. [Paquete consolidado](work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-001/README.md).
