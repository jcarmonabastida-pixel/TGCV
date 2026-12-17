# MOI-PROTO-08-QA-001 · QA integrada — preflight

Fecha: 2026-12-17. Dirección autoriza expresamente PROTO-08 y ejecución de GitHub Actions, sin créditos adicionales Codex («Sí» a la propuesta explícita). Una ejecución autorizada; reintentos según contrato. Sin main, publicación, ciencia ni TRACK.

## Identidad y admisión
- Base funcional comprobada: `fee92bc637d95d59d90ff78dfb130ba0d87ae865` (PROTO-07, cinco comprobaciones humanas confirmadas).
- Candidato QA: `497e94cd3a955779a79e0b3f94f143bb42c9b9a6`, rama `web/moi-prototype-001`. [Diff exacto](https://github.com/jcarmonabastida-pixel/TGCV/compare/fee92bc637d95d59d90ff78dfb130ba0d87ae865...497e94cd3a955779a79e0b3f94f143bb42c9b9a6): dos archivos de pruebas nuevos, cero archivos de aplicación o workflows modificados. Los once correctivos Home y el contrato funcional PROTO-07 permanecen intactos.
- Workflow activo: ID 445678261, `tgcv-web-browser-validation.yml`, referencia a ejecutar `web/moi-prototype-001`, blob `dfcd00febf5dd22a91b7c7c57257f9bb425e8a9d` (diferente del blob histórico en main, incluye modo foundations adicional; se usa full). Checkout del candidato con SHA obligatorio, permisos contents: read, npm ci con lock, Node 22.23.5/npm 10.9.9, tres motores y tres viewports. Sin nueva configuración ni reducción del sandbox. Los scripts de sandbox y sonda conservan sus blobs `8f8e443048db008cd23f3f713d5598bd865b119c` y `034e47aa115237ab3eb31c104209bb08d44ab9cf`.
- Preflight de disparadores: no se modifican workflows, rutas científicas ni ramas con push automático. Verificación post-push: 0 runs por push observados.

## Cobertura
| Suite | Cobertura prevista (no ejecutada aún) |
|---|---|
| `web/tests/e2e/moi.spec.ts` (PROTO-07, preservada) | 4 pruebas por proyecto; navegación bilingüe, historial, acceso directo, inválidos |
| `web/tests/e2e/moi-qa.spec.ts` | 6 pruebas por proyecto; 30 combinaciones por idioma en Home y Starlight, filtros parciales, reset, no contadores Home, selección, geometría central y exclusión SVG, ausencia de solapamiento/overflow, claro/oscuro, capturas, foco y errores JS |
| `web/tests/a11y/moi.spec.ts` | 4 pruebas por proyecto; axe WCAG 2.2 AA en estados inicial, seleccionado, contextual y ficha directa, idioma/tema, nombres, aria-live y teclado |
| Regresiones existentes | E2E y axe del candidato fijado, sin modificación ni reapertura de versiones aceptadas en otras ramas |

Matriz: Chromium, Firefox, WebKit × escritorio, tableta y móvil. 14 pruebas MOI por proyecto (126 ejecuciones previstas, no resultado). Capturas y JSON axe se adjuntan a los informes. La geometría programática no reemplaza revisión visual de capturas; axe no es certificación WCAG.

## Evidencia y estado inicial
| Comprobación | Resultado |
|---|---|
| Recuperación remota de nuevo commit, dos blobs, diff y head | PASS |
| Sintaxis de las dos nuevas suites `node --check` | PASS (no sustituye tipado ni Playwright) |
| `npm run moi:check` | PASS |
| `npm run test:moi` | PASS 121/121 en Node 24.24.0 auxiliar, lógica de aplicación idéntica a PROTO-07 |
| Astro check, Vitest completo, build y auditoría postbuild real | NOT RUN por el agente; entorno auxiliar sin checkout completo ni dependencias. El workflow browser ejecuta build; check/Vitest requieren evidencia separada. |
| Lint y formato del candidato | NOT RUN; registrar la salida y separar deuda preexistente de regresiones MOI, sin modificaciones ajenas. |
| Browser E2E/axe | FAIL. Ejecución finalizada; diagnóstico a continuación. |

El conector GitHub permite consulta y escritura de archivos, pero no workflow dispatch. CLI del agente sin sesión y GitHub HTTPS no accesible por certificado en la ejecución auxiliar; navegador cloud muestra GitHub sin iniciar sesión. No se relajan controles. Dirección dispone de su CLI autenticada; se solicita únicamente disparar el workflow aprobado y devolver el ID.

```bash
gh workflow run tgcv-web-browser-validation.yml \
  --repo jcarmonabastida-pixel/TGCV \
  --ref web/moi-prototype-001 \
  -f candidate_branch=web/moi-prototype-001 \
  -f candidate_sha=497e94cd3a955779a79e0b3f94f143bb42c9b9a6 \
  -f mode=full
```

## Despacho verificado

Dirección ejecutó el comando autorizado mediante CLI. GitHub devuelve [run 50175208254, número 37, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50175208254), evento workflow_dispatch, rama `web/moi-prototype-001`, SHA `497e94cd3a955779a79e0b3f94f143bb42c9b9a6`. Inicio 2026-12-17 22:40:16 UTC (23:40:16 CET).

Primera consulta: `in_progress`. Los tres jobs han superado validación de entradas, checkout, verificación SHA y npm ci en el runner; instalación Playwright en curso.

- [browser (firefox) — 154733429062](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50175208254/job/154733429062): verificación SHA e instalación lockfile PASS; E2E/axe pendientes.
- [browser (chromium) — 154733429588](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50175208254/job/154733429588): verificación SHA e instalación lockfile PASS; E2E/axe pendientes.
- [browser (webkit) — 154733429741](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50175208254/job/154733429741): verificación SHA e instalación lockfile PASS; E2E/axe pendientes.

El directorio local desde el cual Dirección invocó el CLI no altera el repositorio ni la rama seleccionada; el workflow recibió los parámetros y verificó SHA. No procede un segundo despacho. 

Antes de cerrar: recuperar run/attempt, referencia exacta, jobs, logs y artefactos; verificar resultados por motor y dispositivo, incidencias y exclusiones; obtener check/test/build reales; revisión de capturas, contraste y límites, enlaces públicos y reservas editoriales. Cualquier fallo ajeno al MOI se informa con su base, sin corregir páginas desarrolladas en otras ramas. No se afirma aceptación ni integración final. Sin ejecución autónoma del circuito de corrección, ni gasto adicional Codex.

## Resultado final del intento 1

Run 50175208254 finalizado `failure` el 2026-12-17 22:44:28 UTC. Validación de entrada, checkout, SHA, dependencias, sandbox y custodia de artefactos: PASS en los tres motores. El servidor de producción se inició para las pruebas axe (el comando de webServer encadena build, incluido postbuild, con preview mediante &&; evidencia indirecta de éxito del build del candidato original, no transcript explícito de auditoría).

| Motor | E2E | Accesibilidad |
|---|---|---|
| Chromium | FAIL de descubrimiento; 0 pruebas ejecutadas | 35 PASS, 18 FAIL, 1 SKIP |
| Firefox | FAIL de descubrimiento; 0 pruebas ejecutadas | 35 PASS, 18 FAIL, 1 SKIP |
| WebKit | FAIL de descubrimiento; 0 pruebas ejecutadas | 35 PASS, 18 FAIL, 1 SKIP |

Accesibilidad: 105 PASS, 54 FAIL, 3 SKIP (A04 menú compacto en escritorio). Los 12 casos MOI por motor fallaron por `aria-prohibited-attr` serio/incomplete en los ocho contadores de familia Starlight. WebKit añadió seis infracciones de contraste en botón Limpiar selección en modo oscuro (blanco sobre #c0c0c0, ratio 1.81:1). Los otros seis fallos por motor son pruebas Playground con selector ambiguo `.pg summary` (dos desplegables aprobados). No se atribuye ese fallo a la lógica científica ni se cambia el Playground.

Los tres informes E2E, descargados y examinados, muestran dos errores idénticos de importación ESM JSON (`needs an import attribute of "type: json"`); `stats.total=0`. La marca interna `stats.ok=true` no supone PASS de ningún test. Huellas ZIP recuperadas:

| Artefacto | ID | SHA-256 |
|---|---|---|
| E2E Chromium | 17172117413 | e0812ef0d0b0900146bc6b7372c6f368b155474df0079dd125df8390f21c705e |
| E2E Firefox | 17170584275 | 6cb96dcd86704a98cbf40b150f44e3dcc923e79e69bc50b8b7bf90c943afab5a |
| E2E WebKit | 17170584314 | 18efc6e7f83a810685118b67f9d563540267bb334d3e7edef5fe97e3c28decf0 |

Artefactos axe disponibles en GitHub (retención 7 días; diagnóstico revisado mediante logs completos, ZIP no descargado): playwright-a11y-firefox-50175208254-1 · 17173220793; playwright-a11y-chromium-50175208254-1 · 17172442301; playwright-a11y-webkit-50175208254-1 · 17170144960. No se declaran custodia permanente o revisión exhaustiva de capturas. No se modifican ni ocultan los resultados del intento 1.

Correctivo ordinario: [MOI-PROTO-08-COR-001](MOI-PROTO-08-COR-001.md), candidato `96a270a817156c8bd2ce9ddaf16f54d50cbb8ec2`, pendiente nueva autorización de despacho. 
