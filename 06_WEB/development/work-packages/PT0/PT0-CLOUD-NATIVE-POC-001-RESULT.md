# PT0-CLOUD-NATIVE-POC-001 · resultado y recomendación de continuidad

**Fecha:** 2026-12-11. **Origen:** informe de ejecución comunicado por Codex Cloud a Dirección en conversación; esta transcripción no constituye descarga ni validación independiente de logs temporales. **Mandato:** [PT0-CLOUD-NATIVE-POC-001](PT0-CLOUD-NATIVE-POC-001.md), referencia `2a1ece89b2d6b4bebacf4f174a5d89840117d525`.

## Dictamen
**A (ingeniería integral en Codex Cloud): NO ACREDITADA en el entorno ensayado.** 0/3 motores Playwright con navegación efectiva y restricciones de seguridad vigentes. **B (Codex Cloud + GitHub Actions + realimentación humana): RECOMENDADA para retomar desarrollo web**, sujeta a decisión de Dirección y aceptación de las puertas mínimas PT0. El circuito C (corrector autónomo/API/J04) es mejora futura no bloqueante; **R03 sigue abierta, C01–C04 operativos siguen en STOP**. No reinterpretar el FAIL de C como aprobación de C ni cerrar R03. En el ensayo no hubo cambios versionados, API adicional, contrataciones ni despachos Actions. Cuota Actions: 7/11 consumidos, cuatro reservados (no autorizados por este informe).

## Matriz comunicada por ejecutor
| Prueba | Resultado | Evidencia comunicada y límites |
|---|---|---|
| P01 Setup | BLOCKED automático; PASS fase agente | Historial de entorno not_found, cero registros. setup.sh ejecutado en agente con exit 0; ejecución automática previa no acreditada. |
| P02 Caracterización | PASS | Debian 13.7 x86-64, kernel 6.18.64, UID1000, CapEff y bounding cero, NoNewPrivs 1, Seccomp 2 (dos filtros), uid_map EROFS; Node 24.22.3/npm 11.19.1, Playwright 1.65.2, axe-core 4.14.1; imagen digest no verificado. |
| P03 Chromium | FAIL | Sistema 156.0.8078.79 aborta SIGABRT por helper SUID de nobody; Playwright 159.0.8154.6/rev1255 aborta SIGTRAP, No usable sandbox. chromiumSandbox:true, sin --no-sandbox. |
| P04 Firefox | FAIL | Firefox 159.0 rev1572; TMPDIR/XDG corrige primer fallo de perfil; Juggler arranca, pero uid_map EROFS y crash de contenido impiden browser.newPage. |
| P05 WebKit | BLOCKED | WebKit 27.2 rev2388 descargado; faltan libgtk-4, libgraphene, libharfbuzz-icu, libmanette, libhyphen y libGLESv2. Dependencias/apt no disponibles en el alcance; navegación NOT RUN. |
| P06 Funcional/responsive/axe | PASS fixture en Chrome gestionado; BLOCKED cobertura integral | 6/6 casos en 1440x900, 768x1024, 390x844, interacción contador, reflujo, no overflow, control axe positivo cero infracciones y negativo button-name detectado. Suite E2E TGCV NOT RUN. Unitarias 8/8 y validación técnica PASS. |
| P07 Navegador remoto | PASS control gestionado; BLOCKED integración runner | Cloud Desktop/CUA controló Chrome gestionado sobre loopback, pero endpoint CDP/Playwright y aislamiento efectivo de esa sesión no acreditados; no Firefox/WebKit equivalente. |

## Separación de hechos y límites
La PoC demuestra que la ingeniería sin navegador sigue operativa y que Chrome gestionado aporta cobertura parcial de interacción, responsive y axe. **No equivale a una ejecución Playwright de la suite TGCV ni acredita los tres motores.** No declara imposibilidad universal en cualquier configuración futura. Se comunicaron scripts y logs bajo `/workspace/scratch/pt0` en la sesión; no fueron transferidos a GitHub y su custodia/independencia quedan pendientes. Diagnóstico de incompatibilidad estructural del sandbox en ejecutor observado, sin afirmar causa oficial confirmada para todos los entornos.

## Arquitectura operativa B propuesta (pendiente de aceptación formal)
Codex Cloud: diseño técnico, implementación, pruebas unitarias, integración y validaciones sin navegador, diagnóstico/corrección. GitHub: fuente única de código, decisiones, evidencias y aprobaciones. GitHub Actions: E2E en Chromium/Firefox/WebKit y axe-core mediante flujo de validación **ya acreditado**, con revisión humana de resultados. Persona: trasladar logs/artefactos a Codex, decidir correcciones y revalidar. Chrome gestionado opcional para inspección rápida, no sustituto de gates Actions. Sin automatización correctiva productiva ni API adicional.

**Criterios mínimos antes de F1:** confirmar workflow navegador acreditado y su disparador/permisos, identificar procedimiento de informes y ciclo humano, verificar suites E2E/a11y realmente existentes y su cobertura (se reportaron cinco specs E2E, sin web/tests/a11y), registrar las carencias y un plan de cobertura, preservar accesibilidad/responsive/ES-EN, control de coste y disparadores, aceptar expresamente vía B y puerta de inicio F1. No despachar ni modificar main por esta recepción. No se requiere resolver R03 del circuito autónomo como condición de F1 si Dirección aprueba desasociar esa dependencia y criterios objetivos de validación quedan satisfechos.

## Decisión pendiente
Dirección puede confirmar la arquitectura B, congelar las actuaciones PT0-C-MOUNT-CONTRACT-001 y PT0-TRANS-04B/C como no bloqueantes, y autorizar preparación de F1 **sin iniciar automáticamente nuevas ejecuciones**. Este informe es recepción documental del resultado, no aprobación implícita de Dirección.
