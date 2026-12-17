# MOI-PROTO-08-PREFLIGHT-002 · Vigencia de fuentes y modalidad focalizada

Fecha: 2026-12-18 CET. Dirección: «Hay que asegurar que las pruebas se realizan sobre las páginas últimas con todos los correctivos aplicados. Dicho esto, autorizo». Autoriza modalidad `moi` del workflow existente en rama candidata aislada; no publicación ni main ni créditos adicionales Codex.

## 1. Referencia técnica y vigencia

Candidato aplicativo COR-002: `125b58335c14b41d2be82bb9042cda9c5b7eb090`. Candidato de ejecución (solo cambia el workflow): `f81c125c1268813c1bddc37675ff15a5fb209042`. Rama `web/moi-prototype-001`. Árbol Git íntegro `web/`: `153c94647a244b281339738edfa9b68818d83c0f` idéntico entre ambos commits; incluye las páginas ES/EN, estilos, configuración, dependencias, pruebas, catálogo y correctivos MOI. Comparación de cambios entre ambos: exclusivamente `.github/workflows/tgcv-web-browser-validation.yml`.

Comparación por ascendencia GitHub con los heads de referencia recuperados el 18/12/2026, contra COR-002; todos los siguientes son antecesores exactos (behind = 0).

| Rama de referencia | SHA | Commits pendientes de incorporar por ascendencia |
|---|---|---:|
| web/starlight-003-visual-corrective | `33298f5fb3429af48699f4ab27467a8cac171de4` | 0 |
| web/pt2-4-f2-f3-integrated | `1cd4f6991a4ffb4a08beac62b10b116ff4b9e592` | 0 |
| web/pt3-6-integration | `11dc2104de137a3dfe1b372f34c4f799add5b995` | 0 |
| web/pt2-4-book | `87a54e3652ecdef4aceb24a80c3e72edf83162cb` | 0 |
| web/pt1-3-investiga | `87b2344cd91603eb011cb85e8181f5ad68eb703a` | 0 |
| web/pt1-4-aprende | `6e1415bf8b15c0d2350535919d4540b1593486d3` | 0 |
| integration/home-pt4-3-001 | `412b1810be43c91d1d34dab1d7b900c5414b9862` | 0 |
| web/responsive-001 | `64f932dfd83bcc77f3e29baa7bb9088f0f3a4469` | 0 |
| web/theme-001 | `cf7b69b042217b769de3c5749df952591246ac80` | 0 |
| qa/pt2-3-final-001 | `ab067acd9296dd6c5996efa9dba2e39d35b77164` | 0 |
| qa/pt2-3-references-001 | `48a428bbaacacca9c635706823c25e08113796c6` | 0 |
| qa/pt2-3-search-001 | `e9457120b3104929e868af037a7da83af1b8ed8d` | 0 |
| web/typography-001 | `accae751cb364b0d2c511054516da76ba09c2469` | 0 |
| web/pt2-2-cor-008 | `c23bdea423d8045439df37242de631ab2f09cf0b` | 0 |
| integration/pt2-2-close-001 | `42293a00bb89e0652242d5ea16298ebd542c1c37` | 0 |

La decisión [DEC-WEB-STARLIGHT-003](../DEC-WEB-STARLIGHT-003.md) fija como última enmienda visual y editorial `33298f5fb3429af48699f4ab27467a8cac171de4` (CTA Hero Investiga). COR-002 es descendiente directo con 28 commits adicionales. El diff de esa base solo contiene 32 archivos de alcance MOI, correctivo aprobado del Playground, scripts y pruebas; no cambia páginas de Explora, Investiga, Aprende ni corpus ajeno al integrador MOI. Se preserva la integración F1/F2/F3 y las decisiones MOI posteriores. Experimentos futuros no implementados quedan fuera.

### Divergencias y resolución de referencia
- `web/ill-003-transversal` `1f9e7e659ba183664b3fbf1d65ffdb3b14557430` es un antecesor editorial paralelo, no un ancestro Git. Comparación de los 13 archivos de ese delta: la bibliografía académica de Visión fue refinada en el candidato definitivo; los enlaces directos a expedientes internos de cinco pares de capítulos se excluyeron deliberadamente por DEC-WEB-SCI-001, según [PT2.3-RECON-FINAL-001](../development/work-packages/EXEC-003/PT2.3-RECON-FINAL-001.md) y [COPY v0.21](../development/work-packages/EXEC-003/PT2.3-COPY-v0.21.md). No reintroducirlos. La legibilidad de celdas está incorporada en `starlight.css` (text-align:left, hyphens:none); el correctivo de índice se retiró por decisión de Dirección (87f72ce820c13250579e1ffb3c4acbaa9920f1ed, antecesor de la base aprobada). No se certifica renderizado de tablas de todos los corpus por esta inspección.
- [PT2.3-CLOSE-001](../development/work-packages/EXEC-003/PT2.3-CLOSE-001.md) fija `48a428bbaacacca9c635706823c25e08113796c6` como candidato definitivo (906/906, 7/7 revisión humana); incluido por ascendencia. La versión anterior con enlaces internos no es la referencia apropiada.
- Las ramas `qa/pt3-5-next2-final-002` y `qa/pt3-5-lot-04-qa-004` son pilotos/QA históricos divergentes. No sustituir el corpus F3 integrado posterior; [PT3.6-INTEGRATION-001 v0.2](../development/work-packages/EXEC-002/PT3.6-INTEGRATION-001-v0.2.md) fija transferencia selectiva de corpus final en base F2, no fusión de ramas de QA. La rama `web/pt3-6-integration` está incluida por ascendencia. Se conservan las reservas aceptadas F3.
- TRACK registra F1.1–1.4, F2.1–2.3, PT3.5–3.7 aceptados; PT2.4 y PT4.3 con puertas pendientes. No se altera TRACK ni se declara aceptación nueva. El control de ascendencia e identidad no certifica por sí solo todos los requisitos o el renderizado de cada página. Los 99 fallos no MOI del run completo anterior quedan abiertos para reconciliar expectativas de pruebas con fuentes vigentes en la validación global; no se ha probado que todos sean preexistentes.

## 2. Modalidad autorizada
Workflow registrado activo 445678261, blob `9ee1e15525abc9a7cd685e108f10775b654f59f5` en `f81c125c1268813c1bddc37675ff15a5fb209042`. `moi` habilita exclusivamente:
- E2E: `tests/e2e/moi.spec.ts`, `tests/e2e/moi-qa.spec.ts` (90 casos previstos).
- axe: `tests/a11y/moi.spec.ts` (36 casos previstos).
- Tres navegadores × tres perfiles (1440×900, 768×1024, 390×844); idiomas y temas conforme a casos existentes. Playwright build+preview del mismo checkout.
- Verificación de rama, SHA exacto y para moi también igualdad SHA workflow/candidato; árbol web registrado en resumen de job. Mismos permisos contents:read, dispatch manual, binarios/versiones, sandbox, cuota temporal, conservación y limpieza. Full/e2e/a11y/foundations mantienen sus comandos previos.
- Preflight estático PASS: YAML parseable, bash -n, comprobación de pasos no afectados e invariantes; evaluación mock de comandos de las cinco modalidades en los tres motores; no ejecuta navegadores. Verificación remota del commit, blob y árbol web PASS. No se observan disparos automáticos en rama después del push.

## 3. Despacho
Pendiente de ejecución manual por Dirección dentro de la autorización específica. Desde CLI autenticada:
```bash
gh workflow run tgcv-web-browser-validation.yml \
  --repo jcarmonabastida-pixel/TGCV \
  --ref web/moi-prototype-001 \
  -f candidate_branch=web/moi-prototype-001 \
  -f candidate_sha=f81c125c1268813c1bddc37675ff15a5fb209042 \
  -f mode=moi
```
No reintentar un run sobre SHA antiguo. Recuperar run, resultados, logs, capturas e informes; contrastar árbol web registrado con `153c94647a244b281339738edfa9b68818d83c0f`. Si rama o revisión cambian, STOP y comprobar vigencia nuevamente antes del despacho. PROTO-08 abierto hasta dictamen. QA focalizada no subsana ni oculta FAIL de full.
