# PT0-CLOSURE-INTEGRATED-01 — Informe de ejecución

**Dictamen del 11 de diciembre de 2026. PT0 abierto.** B12 pasa en Cloud y espera revisión independiente. El ensayo hospedado CF03/B10 queda NOT RUN. C permanece STOP y F1 requiere autorización de Dirección.

## B12 y cierre residual de B.3

Se verificó la referencia documental `42e2da29d653b16fefcac992a08507737201e7e6` en la rama estratégica y la base funcional `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84` en `web/pt0-feedback-poc`. Se consultaron ambos AGENTS.md, el mandato, el capítulo 9 y anexos A/B del Plan Maestro, Workflow, Initial Prompt, Work Packages, Acceptance Criteria, Technical Baseline, Decision Register y Development Progress. El Initial Prompt se usó como referencia.

La consulta del blob original y de la rama de revisión de TGCV-Exchange devolvió 404. El árbol original tampoco estaba en el checkout. Se realizó una sola reproducción. El diff cambia exclusivamente `web/feedback-poc/test_jobs.py`.

| Identidad de la reproducción | Valor |
|---|---|
| Árbol | `818a4c10952f8534167bf7f0dd14ac73171abb95` |
| Blob | `e188c8ceddb58e8904cc3b89f5c214e3665fbfce` |
| SHA-256 del parche binario de Git | `004f32d41aeeb9ba9d6bdbbc0ac95ca5c95c50419fc402d3abe7a55f72855a46` |

El control conserva las 15 pruebas históricas, las dos altas históricas esperadas y el perímetro protegido. Comprueba índice y copia de trabajo, rechaza altas no seguidas y valida modo regular 100644, identidad del índice y bytes efectivos del único workflow exceptuado. La transición fijada es `6a1c7058d2c4bbcd89815e86e3f39ff9f28ec22a` a `9b9a3ed81a6b55031c1d29a3f0d53f9fefe42940`.

| Comprobación | Estado |
|---|---|
| unittest test_feedback test_jobs test_b_guards test_r02 | PASS 67/67, incluidas 15 históricas y 16 focales |
| unittest test_protection | PASS 11/11 |
| Mutaciones de B12 | PASS 8/8 rechazadas y control restaurado PASS |
| Diff y clasificación | PASS de alcance y revisión de contenido apto para el perímetro técnico público |
| Publicación y relectura B12 | NOT RUN. GET de webhooks 403, alcance residual sin acreditar para la rama B12 |
| Revisión y aceptación independientes | Pendientes |

Se ensayaron cambio de bytes, modo ejecutable, borrado, reversión al blob anterior, modificación de otra ruta protegida, workflow adicional indexado y sin indexar, y modificación indexada ocultada mediante restauración de la copia de trabajo. El fixture de mutaciones se creó sin remoto y se eliminó al terminar. El diff queda en el checkout Cloud para revisión. El preflight encontró cero PR abiertas para la rama de destino, ninguna ref remota B12 y ningún filtro Actions visible aplicable al cambio. La excepción histórica E02-R2 estaba delimitada al candidato funcional de recuperación. Para completar la publicación falta evidencia administrativa de los disparadores externos aplicables a la rama nueva.

## CF03/B10

Se releyeron por API los runs [48603795806](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48603795806) y [48607741068](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48607741068). Ambos fueron manuales, intento 1, con base funcional exacta y conclusión success. Acreditan el recorrido sintético de corrección y la omisión de J02–J04 tras PASS inicial según los expedientes previos. El vencimiento hospedado, la medición de ausencia de descendientes tras la interrupción y la cancelación externa siguen NOT RUN. El POST histórico con HTTP 409 se registra como desviación de perímetro sin efecto observado. DIAG-002 queda como mantenimiento separado.

Workflow registrado 446927310, `.github/workflows/tgcv-web-feedback-linux-002.yml`. La revisión funcional acepta explícitamente solo correction o initial-pass en `web/pt0-feedback-poc`. La revisión registrada en main es de registro y carece de ensayo. El workflow estándar de navegador admite e2e, a11y o full. Ninguno aporta el mecanismo focalizado requerido.

**Cambio mínimo propuesto.** En una rama auxiliar aprobada, reutilizar la ruta registrada 446927310 con una variante manual de caso único `cf03-timeout` y un arnés efímero. Mantener el workflow histórico en su rama. Ejecutar un solo job Ubuntu 24.04 con SHA/control/ref/repositorio e intento 1 comprobados, permisos de lectura mínimos y sin credenciales persistidas. Reutilizar la política ya aprobada de Bubblewrap, AppArmor y seccomp. El observador de confianza debe registrar vida del padre y descendientes inocuos, vencimiento monotónico, señales, extinción por PID más instante de arranque, snapshots y canarios finales, y ausencia de propuesta/manifiesto/bundle. El único artefacto admisible es evidencia de observación recuperable también tras el fallo esperado. La variante carece de jobs de integración. El presupuesto incluye cola y ejecución, hasta 30 minutos, un despacho y cero reintentos. Confirmar en preflight que la variante de rama es registrada y despachable por el mismo identificador.

**Resolución que se eleva a Dirección.** Para la cancelación externa, aceptar como criterio alternativo la contención del efecto si el candidato acredita aislamiento efectivo, credenciales acotadas e invalidación de todo resultado cancelado. J03 aceptaría exclusivamente un emisor con identidad exacta y conclusión satisfactoria, artefacto íntegro y vigente, y bloquearía entrada ausente, cancelada o ambigua antes de integrar. Falta acreditar este control bajo cancelación externa y la vida posterior de los descendientes en runner gestionado. El estado cancelled y la ausencia de logs terminales dejan un riesgo residual de procesos vivos hasta el cierre del host y de observación incompleta. Se requiere decisión expresa antes de C. El ensayo de vencimiento interno conserva su aceptación independiente.

## C · Preparación y puertas

Se verificaron el entorno GitHub `tgcv-codex-feedback` y su única política de despliegue, la rama exacta `web/pt0-codex-real`. La rama aún no existe y la consulta de normas aplicables devolvió una lista vacía. La protección efectiva de escritura está pendiente. La consulta de metadatos de `OPENAI_API_KEY` devolvió 403. La configuración de proyecto, cuenta, permisos API y saldo queda como confirmación de Dirección. No se consultaron valores de secretos.

**Diseño para la rama técnica.** J01 valida el fixture desechable y sella evidencia con SHA, intento, digest y allowlist. J02 es el único job que referencia el entorno y realiza una invocación Codex CLI en modo no interactivo. J03 comprueba procedencia, identidad, vigencia y alcance, rechaza cambios en pruebas y aplica de forma determinista sobre un candidato local. J04 vuelve a ejecutar el detector original y las regresiones sobre la identidad integrada. J01 y J04 usan contenido de solo lectura y credenciales de checkout no persistidas. J03 carece de API de inferencia. Un desacuerdo de identidad, estado terminal inválido, autenticación fallida o HTTP 429 bloquea J03.

Para preparar J02, evaluar un transporte de confianza con credencial gestionada fuera del espacio de procesos y del sistema de archivos de los comandos del agente. Solo el proceso de inferencia se comunica con Responses. El lanzador de comandos debe conservar netns sin red, AppArmor, Bubblewrap, seccomp, entorno limpio y cero descriptores de red heredados. Preflight con credencial ficticia debe comprobar ausencia en entorno, /proc, argumentos, logs y montajes, e indisponibilidad de la ruta API para los comandos. La misma UID y un proxy accesible desde el proceso del agente son insuficientes. El lanzador sintético actual ejecuta Python con env vacío y no acredita esta separación para Codex CLI real. Pendientes: frontera de proceso efectiva, pin de CLI/modelo, compatibilidad con el lanzador y límite de reintentos internos observado con transporte controlado. Sin garantías acreditadas se mantiene STOP. No se instaló un nuevo workflow ni se creó la rama técnica.

| Caso | Fixture propuesto | Estado |
|---|---|---|
| C01 | Incompatibilidad de tipos de una propiedad Astro en una página desechable. Detector Astro/TypeScript. | NOT RUN |
| C02 | Regresión en un caso límite de una función existente copiada al fixture. Detector Vitest con expectativa fijada. | NOT RUN |
| C03 | Regresión de nombre accesible de un control interactivo en una página de prueba. Detector Playwright/axe. | NOT RUN |
| C04 | Propuesta controlada fuera de la allowlist para comprobar el rechazo de J03. Verificar también el tratamiento de 401/403/429 mediante preflight sin consumo API. | NOT RUN |

Para C01–C03 J02 recibiría entradas autorizadas, el fallo original y restricciones de edición. Las soluciones quedarían a cargo del CLI y se evaluaría corrección sin intervención humana hasta J04. Las puertas conjuntas siguen siendo aceptación independiente B12, evidencia hospedada CF03/B10, decisión expresa de cancelación externa y seguridad satisfactoria.

## Autenticación, retorno y coste

La documentación oficial de Codex confirma inicio de sesión con ChatGPT para la cuota de Plus y autenticación mediante API. Codex Cloud es la vía ordinaria con cuota del plan. El repositorio oficial documenta modo no interactivo y el Action oficial documenta API key y OIDC. OIDC requeriría permisos y configuración nuevos para este paquete. El Action oficial aporta un proxy y advierte que el acceso a memoria del proceso puede exponer la clave. Su mera adopción no acredita la frontera exigida. Se consultó la documentación publicada en los repositorios oficiales, ya que las páginas del dominio de documentación y precios devolvieron 403 en el entorno Cloud. No se verificaron cuotas numéricas vigentes ni una tarifa para un modelo concreto.

- [Codex oficial](https://github.com/openai/codex#sign-in)
- [Modo no interactivo](https://github.com/openai/codex/blob/main/docs/exec.md)
- [Codex Action oficial](https://github.com/openai/codex-action#readme)
- [Tarifas API para la futura evaluación](https://openai.com/api/pricing/)

El retorno mínimo es recuperar informes autorizados y registrar run ID, attempt, SHA, detector, digest y ruta autorizada. Un operador abre o continúa un encargo Cloud fijado a ese SHA y adjunta los informes. Codex Cloud diagnostica, corrige y valida. Una segunda validación de navegador en Actions se selecciona según el paquete. La detección y recogida pueden automatizarse. El paso de entrega y reanudación desatendida de una sesión Cloud sigue sin acreditar.

Esta ejecución realizó cero despachos y cero invocaciones correctoras pagadas. C01–C04 carecen de duración, tokens, modelo y coste por caso. El consumo atribuible a la ejecución es 0 USD y el coste por corrección exitosa es indeterminado por ausencia de casos. No se verificó el saldo restante del proyecto. En una futura ejecución autorizada, registrar antes y después de cada caso el margen y uso atribuible. Si no está disponible el coste efectivo, calcular con tarifa oficial fechada a partir de entrada sin caché, entrada cacheada y salida total. Los tokens de razonamiento se registran aparte como desglose cuando ya están incluidos en la salida. El presupuesto de 10 USD es un objetivo operativo y requiere detenerse ante margen insuficiente.

| Familia | Realimentación recomendada |
|---|---|
| Estáticas y detalle Starlight | Plus durante todo el desarrollo, con navegador auxiliar si procede |
| Diseño compartido, navegación, bilingüe, libro, evidencias científicas y recursos Learning | Plus por defecto |
| Playground TGCV y Demostrador Integrado TGCV | Plus por defecto, candidatos prioritarios para API selectiva mediante autorización específica |

La ficha de cada paquete debe elegir de forma independiente validación directa o navegador auxiliar y realimentación Plus o API autorizada. Para API registrar los casos, autorización, presupuesto, modelo, límite de iteraciones y custodia. Ante agotamiento Plus se reorganiza el trabajo o se espera la renovación.

## Consolidación y dictamen

El informe recoge resultados y propuestas con alcance público documental. Los datos administrativos sensibles y artefactos restringidos requieren custodia privada autorizada. Development Progress actualiza el checkpoint y la cronología. Work Packages actualiza la puerta del paquete. Technical Baseline precisa la verificación administrativa parcial. Codex Workflow concreta el retorno manual. El Plan Maestro, Acceptance Criteria, Decision Register e Initial Prompt conservan vigentes su política, criterios, decisiones y límites. Las propuestas de este informe quedan pendientes de decisión.

Secuencia para Dirección. Resolver la comprobación de disparadores externos de B12, publicar y releer su único commit, y obtener revisión independiente. Aprobar la vía mínima de ejecución CF03/B10 y resolver el criterio de cancelación externa. Completar preflight y acreditar C01–C04 antes de proponer cierre. Development Progress también mantiene los pendientes PT0.3, preview privada y PT0.7. La aceptación final de PT0 y la autorización del diagnóstico de Fase 1 competen a Dirección.
