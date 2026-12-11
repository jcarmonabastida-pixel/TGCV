# TGCV — Registro de decisiones de desarrollo

> **Documento operativo integrado · 2026-12-09.** La sección 1 fija las decisiones vigentes; las secciones 2–5 establecen cómo interpretarlas y aplicarlas. El expediente histórico íntegro se conserva en la sección 6 para justificar cada transición, incluida la versión anterior completa (blob 7000ac218d88126cbb0c2606947fea9fc80ad069, commit 52e7b8acd8145ac35f8b642aa8118d0a8d5db2cc). Los identificadores DEC-OP-PACKAGE-001, DEC-DEV-PERSIST-001, DEC-WEB-VALIDATION-001, DEC-FEEDBACK-ARCH-001 y DEC-EVIDENCE-001 son etiquetas editoriales de agrupación de decisiones existentes, no nuevas autorizaciones. Una autorización histórica, incluso aprobada, no equivale a permiso de ejecución renovado.

## 1. Decisiones vigentes y estado de aplicación

| ID | Decisión aprobada y fundamento | Estado de aplicación | Sustituye o limita |
|---|---|---|---|
| DEC-DEV-ADMIN-CONTINUITY-001 | **DEC-DEV-ADMIN-CONTINUITY-001 — Continuidad operativa ante limitaciones de visibilidad administrativa (aprobada por Dirección, 2026-12-11).** Para TGCV Web, Dirección acepta permanentemente el riesgo residual de falta de visibilidad administrativa de webhooks y Apps externos en pushes expresamente autorizados a ramas de trabajo y auxiliares delimitadas de TGCV. Un HTTP 403/404 atribuible a lectura administrativa no constituye por sí solo STOP ni prueba de ausencia de integraciones. Reutilizar confirmaciones registradas mientras repositorio, configuración, alcance y política permanezcan sin cambios. Antes de cada push comprobar rama, base, candidato/diff, clasificación pública del contenido, disparadores internos y controles aplicables de permisos, seguridad y coste; registrar comprobaciones inaccesibles y autorización. Tras el push, verificar inmediatamente identidad remota y eventos/runs disponibles; anomalía, cambio efectivo, política contradictoria, fallo de seguridad, imposibilidad de vigilancia compensatoria o ampliación de alcance = STOP y escalado antes de continuar. No reintentar ni eludir escrituras denegadas. No exime aislamiento efectivo, protección de secretos, aplicación de rulesets ni otras puertas sustantivas. No concede por sí misma autorización de commits/pushes, despachos, gasto, API, main, despliegues o cambios administrativos. No extender a otros repositorios ni experimentos científicos; TGCV-Exchange conserva su regla específica. | Aprobada; aplicación permanente dentro del alcance autorizado. | Complementa la excepción específica W sin ampliar permisos de ejecución. |
| DEC-PT0-C-TRUST-W-RESIDUAL-001 | **DEC-PT0-C-TRUST-W-RESIDUAL-001 — Dirección, 2026-12-11.** Aceptación expresa del riesgo residual de disparadores externos no inventariados exclusivamente para un único push de creación de `web/pt0-c-trust-witness`, candidato W árbol `bb9d1ef30fe4d533c28eb6a3145e3d9fad5c09b1`. No acredita ausencia de webhooks/Apps. Mantener todos los demás controles de preflight, verificar inmediatamente eventos/runs tras push; anomalía = STOP antes del despacho. Un único W sin API, intento 1, cero reintentos, máximo 30 minutos, coste verificado. Sin main, rama operativa, productores C, consumidores, cambios de permisos/secretos/rulesets. 3/8 consumidos, W pendiente. Dirección plantea una regla permanente AGENTS para evitar recurrencia; su alcance general queda pendiente de aprobación expresa. | Aprobada; resto de preflight y ejecución pendientes. | Limita excepción al push W. |
| DEC-PT0-C-TRUST-W-001 | **DEC-PT0-C-TRUST-W-001 — Dirección, 2026-12-11.** Custodia Ed25519 privada y cifrada aceptada, sujeta a implantación y cotejo independiente de huella; relevo humano supervisado aceptado excepcionalmente solo para PT0, sin equivalencia con automatización end-to-end. Autorizada exclusivamente publicación auxiliar delimitada del candidato W en `web/pt0-c-trust-witness` y un único despacho `witness` sin API, intento 1, cero reintentos, ventana máxima 30 minutos, condicionados a preflight de seguridad, identidad, disparadores, registro e inputs del workflow y coste de runner. Conservar ancla inerte, sin entorno de pago ni secreto real. Cuatro consumidores adicionales NO autorizados. C01–C04 y publicación operativa STOP; sin cambios en main, secretos, permisos ni rulesets. Máximo 8 despachos: 3 consumidos, 4 productores reservados, 1 W autorizado condicionado. USD 10 API, Plus-first; PT0 abierto y F1 no iniciada. | Aprobación expresa; preflight y ejecución W pendientes. | Amplía exclusivamente en uno el máximo previo de siete; no autoriza consumidores. |
| DEC-PT0-C-BOUNDARY-RESOLUTION-001 | DEC-PT0-C-BOUNDARY-RESOLUTION-001 — Dirección, 2026-12-11: aprobada implementación delimitada del mediador de inferencia y broker obligatorio LINUX-002, comprobación integrada con credencial ficticia donde exista confinamiento efectivo y recopilación administrativa de solo lectura de protección de rama, permisos, modelo y margen. Sin despacho adicional, API real, modificación de main, secretos, permisos, reglas o infraestructura permanente. Si se requiere nuevo despacho o cambio de controles, elevar autorización específica. 2/6 despachos consumidos; cuatro reservados C; objetivo USD 10; Plus-first; C STOP hasta acreditar todas las puertas. | Candidato implementado y acreditación parcial. C STOP. [Resolución de frontera C](work-packages/PT0/PT0-C-BOUNDARY-RESOLUTION-001-REPORT.md). | Resolución delimitada de H01/H03/H04. |
| DEC-PT0-C-PREFLIGHT-HOSTED-001 | DEC-PT0-C-PREFLIGHT-HOSTED-001 — Dirección, 2026-12-11: autorizado un único despacho adicional sin API, máximo 30 min, intento único y cero reintentos, y preparación/publicación delimitada en rama auxiliar para H01 protección efectiva de rama y privilegios mínimos, H02 binario/hash/configuración/reintentos CLI, H03 aislamiento de credencial ficticia, H04 separación del transporte de inferencia, H05 control terminal conectado a entrega/integración efectiva, H06 detector Playwright/axe C03 con navegador confinado. Preflight de identidad, alcance, registro y disparadores obligatorio. No usar secreto real ni entorno que lo inyecte, no modificar main, permisos, secretos o protecciones existentes; sin cancelación externa experimental. Máximo acumulado seis despachos: CF03/B10 consumido, uno preflight, cuatro C reservados. Presupuesto objetivo 10 USD intacto. B12 y CF03/B10 acreditados en su alcance; C STOP hasta todas las puertas, después continuidad conforme al mandato previo. Si la vía registrada no es compatible o exige ampliar alcance, STOP de la actuación afectada. | Ejecutado sin API. H02/H05/H06 PASS en alcance ensayado; H01/H03/H04 parciales. [Resultado del preflight hospedado](work-packages/PT0/PT0-C-PREFLIGHT-HOSTED-001-REPORT.md). | Amplía solo el límite de despachos de PT0. |
| DEC-PT0-CF03-PUBLICATION-01 | DEC-PT0-CF03-PUBLICATION-01 — Dirección, 2026-12-11: autorizada expresamente la publicación delimitada de la variante CF03/B10 en web/pt0-cf03-timeout sobre fc7e9a939fb3757e4ddf440aa79142f79e9cfd84, exclusivamente .github/workflows/tgcv-web-feedback-linux-002.yml, web/feedback-poc/b_sandbox.py, web/feedback-poc/linux/b_probe.py y web/feedback-poc/cf03_trial.py, según parche PT0-CLOSURE-RESIDUAL-01-CF03-B10.patch (SHA-256 0038ad115efb8b346b01c3a020fe500b8de487b5e3041b7af2770ecb8091c23b). Un único despacho manual del workflow registrado 446927310, condicionado a preflight de disparadores, identidad, registro, alcance y seguridad, máximo 30 min, intento 1, cero reintentos, sin API. No main, permisos, secretos, infraestructura permanente ni cancelación externa experimental. Si falla preflight, STOP; C sigue condicionado a las puertas restantes. B12 APTO en revisión independiente de código y trazabilidad, pruebas reutilizadas. | Ejecutado. PASS de vencimiento interno hospedado. | Precisa DEC-PT0-CLOSURE-RESIDUAL-01. [Ejecución hospedada CF03/B10](work-packages/PT0/PT0-CLOSURE-CF03-48685796796.md). |
| DEC-PT0-CLOUD-003 | Arquitectura híbrida **Cloud-first**: Codex Cloud realiza ingeniería SP1–SP4; GitHub conserva las fuentes y decisiones; Actions aporta validación independiente según modalidad autorizada. | Vigente. PT0 abierto; F1 sin autorización. | Distribuciones locales obligatorias y procedimiento inicial de DEC-PT0-CLOUD-001. |
| DEC-OP-PACKAGE-001 | **Paquete autorizado como unidad de trabajo**. Siete pasos: definir, autorizar, fijar fuentes/identidad, implementar y controlar, validar independientemente, revisar y aceptar, consolidar y verificar Git remoto. | Vigente; separar autorización de preparación, ejecución, commit, integración y publicación. | Continuidad por conversación, intervención comando a comando y ejecución automática implícita. |
| DEC-DEV-PERSIST-001 (CD1-PERSIST-001) | Integración incremental de decisiones, procedimientos, resultados y límites en **todos los maestros afectados**, con commit y relectura remota. | Vigente. La consolidación final audita coherencia y cobertura, no sustituye mantenimiento durante la ejecución. | Aplazamiento documental a PT0.7 o almacenamiento exclusivo en el chat. |
| DEC-WEB-VALIDATION-001 | Validación transversal reutilizable mediante GitHub Actions y **Run workflow**; parámetros y alcance según Plan Maestro; resultados técnicos y aceptación humana separados. | C03.4 y C03.5 acreditadas en su alcance. Cada ejecución nueva requiere la autorización que proceda. | CI-004 y PC04 descartados; contratos G01–G10 y activaciones históricas no reactivables. |
| RA04–RA06 / DEC-FEEDBACK-ARCH-001 | Realimentación híbrida J01→J02→J03→J04 en Ubuntu 24.04; Codex CLI auxiliar aislado, integración determinista, revalidación y aceptación humana. **Bubblewrap de distribución + perfil AppArmor específico**, sin relajación global. | Etapa A LINUX-002: H.1 PASS sintético; H.2 custodia permanente verificada; H.3 documentación integrada; **H.4 cerrado APTO (2026-12-09)**. B.3 abierto y C condicionada, sin aceptación automática. | Landlock heredado de LINUX-001 y ejecución auxiliar macOS como arquitectura objetivo. |
| DEC-PT0-FEEDBACK-ECONOMICS-01 | Plus es la modalidad preferente de realimentación; Codex CLI en Actions con API de pago es auxiliar selectiva, acreditada y expresamente autorizada por paquete/caso. Páginas estáticas y detalle Starlight sin dependencia de API de pago; demás activos Plus por defecto. Playground y demostrador integrado son prioridades de eventual inversión, no autorización de gasto. No escalado automático a pago por fallo o cuota agotada. Retorno automático a Cloud no acreditado; distinguir intervención humana. No credenciales personales Plus en CI. | Vigente; evaluación en PT0 sin ampliar alcance. | Uso auxiliar indiscriminado. |
| DEC-PT0-FEEDBACK-ECONOMICS-01 | Plus es la modalidad preferente; Codex CLI en Actions con API de pago es auxiliar selectiva, acreditada y autorizada por paquete/caso. Estáticas y detalle Starlight sin dependencia API de pago; demás activos Plus por defecto. Playground y demostrador integrado prioridades de eventual inversión, no autorización de gasto. Sin escalado automático a pago; retorno desatendido Cloud no acreditado; no credenciales personales Plus en CI. | Vigente; evaluación en PT0 sin ampliar alcance. | Uso auxiliar indiscriminado. |
| DEC-EVIDENCE-001 | Tres clases independientes de evidencia: científica, desarrollo e infraestructura; trazabilidad, integridad, custodia, aceptación y publicación diferenciadas. | Vigente según Evidence Artifact Register y Anexo B.12 del Plan Maestro. | Inferencia de aceptación global por un PASS parcial o por mera custodia. |
| DEC-CLOUD-EXCHANGE-002 | TGCV canónico, TGCV-Evidence custodia permanente, TGCV-Exchange intercambio temporal privado. | Vigente; T04 texto inocuo acreditado, T06 pendiente. | DEC-CLOUD-EXCHANGE-001 en su función de intercambio ordinario. |
| DEC-SP4-INTEGRATED-001 | **Un único demostrador TGCV integrado**: Full Chain como motor de transformaciones y VALUE como recorrido de valoración. | Diseño conceptual aprobado, implementación funcional e integración pendientes; **Value Explorer no tiene código implementado**. | Dos aplicaciones independientes o derivación de requisitos desde el caso clínico. |
| SP4-LR (etiqueta editorial, no nueva autorización) | Incorporar exploradores conceptuales complementarios de Learning en SP4, con autoridad editorial SP2. Decisión de Dirección registrada en [archivo histórico](archive/2026-12-09/README.md). | Alcance recuperado en Plan Maestro, Work Packages y criterios; catálogo individual y desglose pendientes de aprobación. Mantener 46 paquetes existentes. | Limita la descripción de SP4 a tres familias; no autoriza implementación. |
| DEC-SP2-EDITORIAL-001 | Fuente editorial canónica y sincronización unidireccional versionada hacia Astro/Starlight, sin alterar texto aprobado. | Vigente; mecanismo concreto sujeto a verificación de PoC y aceptación editorial. | Edición divergente de la copia web o publicación automática al integrar. |
| DEC-SP1-BILINGUAL-001 | Home y navegación ES/EN sobre componentes comunes; cerrar Home EN y validación bilingüe antes de Explora. | Aprobada, ejecución pendiente dentro de F1 autorizada. | Avanzar páginas sin aceptación ES/EN. |
| DEC-SP3-ARTIFACT-PUBLICATION-001 | Utilizar fuentes científicas verificadas y enlaces autorizados; no duplicar indiscriminadamente; custodia privada ≠ publicación. | Vigente; cada divulgación requiere control de confidencialidad, procedencia y permiso. | Subida masiva de originales o equiparar repositorio público con custodia científica. |
| DEC-DEV-DEPS-001 / DEC-DEV-COMMANDS-001 | npm ci, lockfile versionado, dependencias fijadas; catálogo de validación técnica en Technical Baseline. | Vigentes; cambios de dependencias y permisos sujetos a autorización. | Actualizaciones automáticas no autorizadas. |
| DEC-PT0-EFFICIENCY-001 | Supervisión por hitos, controles proporcionados al riesgo y reutilización, sin reducir gates. | Vigente en lo compatible con Cloud-first y los permisos vigentes. | Microgestión y duplicación de experimentos de preparación. |

**Regla de precedencia.** Para ejecutar, consultar conjuntamente la decisión vigente de este registro, el Plan Maestro, Work Packages, Acceptance Criteria, Codex Workflow, los dos AGENTS.md y el estado más reciente de Development Progress. Ante contradicción, no inferir autorización: detener la operación afectada, contrastar fuente y fecha, registrar resolución expresa y actualizar todos los maestros correspondientes. Una decisión nueva solo sustituye las partes que identifica, no elimina restricciones compatibles.

### A07 — aceptación de la consolidación documental (2026-12-09)

Dirección aprueba expresamente A07 y el cierre de CDI de los 14 maestros, sobre la referencia `0bffbe2c0abb44fc9140fb4865df06420a4d4d70`. A06 independiente APTO CON SALVEDADES, ajuste de continuidad incorporado y verificado. Aceptación documental proporcionada, no cierre integral PT0.7 ni acreditación técnica adicional. H.4 siguiente, con autorización propia; B, C y F1 no autorizadas por esta decisión.

### DEC-PUB-ORG-001 — Publicación selectiva organizativa (2026-12-09)

Dirección solicita persistir arquitectura, alternativas y solución propuesta. Se incorpora al Plan Maestro §2.1 la separación entre custodia científica, activos editoriales y distribución organizativa; publicación selectiva y fichas reutilizables ES/EN. Transferencia a organización GitHub recomendada, no ejecutada ni autorizada; dominio, alojamiento y permisos pendientes. No autoriza implementación ni publicación.

### H.4 — aceptación formal LINUX-002

Dirección aprueba expresamente H.4 el 2026-12-09 sobre base documental `b1d52cfbf01e061f5baff7a04d7d39804f75142d`, candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`, R04 18/18 PASS y custodia H.2, H.3 integrada. Dictamen APTO: etapa A cerrada exclusivamente en alcance sintético Linux, sin nuevas pruebas ni API. R02 permanece FAIL CONTROLADO; EXDEV explicación plausible no demostrada retrospectivamente. B y C requieren autorización propia; PT0 abierto y F1 no autorizada.

### Etapa B — especificación y planificación documental (2026-12-09)

Dirección solicita persistir arquitectura J01–J04, diagrama, C01–C08, criterios B01–B12 y plan B.1–B.4. Integrados en Plan Maestro capítulo 9, Acceptance Criteria A.2 y Work Packages PT0-TRANS-04B. No constituye autorización de implementación, ejecución, API, escritura remota ni F1. Primera actuación: recuperación técnica de solo lectura.

### Autorización PT0-TRANS-04B-B.1 — 2026-12-10

Dirección aprueba expresamente la [ficha y encargo](PT0-TRANS-04B-B.1.md), Git bundle, plantilla inactiva, perímetro y exclusiones, 60 minutos y 3 ciclos de corrección técnica. Sin push remoto del candidato ni GitHub Actions. Autorización limitada a B.1; no consumida todavía.

### Autorización complementaria de recuperación B.1

Dirección autoriza expresamente la recuperación del checkout Cloud preservando la rama work y la reanudación de PT0-TRANS-04B-B.1 con los límites originales (60 minutos, 3 ciclos de corrección técnica, máximo una corrección por escenario, cero API del circuito, cero Actions, cero push remoto del candidato). Recuperar referencia focal, verificar SHA exacto e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f, seleccionar checkout sin modificar work, sin reset, merge, rebase ni nuevo worktree. Completar preflight y reanudar E01–E07 si todos los controles pasan; detener ante divergencia o impedimento. No amplía ni reinicia implícitamente presupuesto consumido. Fecha: 2026-12-10.

### DEC-CLOUD-EXCHANGE-001 — antecedente sustituido, no operativo (2026-12-10)

**DEC-CLOUD-EXCHANGE-001.** TGCV-Evidence es el canal privado ordinario bidireccional de intercambio de archivos entre Codex Cloud y ChatGPT, además de custodia permanente. La ficha autorizada delimita archivos, dirección, destino y límites; no requiere autorización adicional para transferencias ya comprendidas, ni concede acceso general. Antes de transferir, confirmar privacidad, acceso mínimo y Actions deshabilitado (confirmación administrativa de Dirección si la API no permite comprobarlo); detenerse si falta confirmación. Usar rutas únicas por fase, paquete y operación; distinguir entregas de trabajo y originales permanentes. Registrar procedencia, tamaño, SHA-256, manifiesto cuando corresponda y commit; recuperar por SHA y verificar integridad y rutas seguras. No ejecutar código recibido sin autorización, almacenar secretos, sobrescribir originales, publicar ni ampliar permisos. TGCV conserva autoridad normativa y técnica. No usar Base64 manual como canal ordinario. Política: [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/89233638b2530806a0883dbace3b444ab139f793/CUSTODY_POLICY.md).

### DEC-CLOUD-EXCHANGE-002 — decisión vigente (2026-12-10)

Dirección aprueba tres repositorios: TGCV autoridad canónica; TGCV-Evidence exclusivamente custodia permanente autorizada; TGCV-Exchange intercambio temporal privado bidireccional, sin Actions ni secretos, acceso mínimo, SHA-256, trazabilidad por paquete y renovación que considere historial Git. Preferir entrega nativa acreditada; T01 BLOCKED en sesión probada. T03 configurado, T04 acreditado para texto inocuo. No depositar temporales en Evidence ni eliminar expedientes existentes. T05 integración documental, T06 auditoría antes de B.2.6. Políticas de intercambio y custodia aplicables.

#### Verificación T04 — acreditación funcional (2026-12-10)

T04.1 PASS comunicado por Codex Cloud (challenge.txt 84 bytes, commit d9f553ec69783551e4ac1d807afc99dd83ad797f, SHA-256 25385a1e9cf541cf18457f96acc2e351b06696b0c5e0e869940a1e28cbd7b6d2). T04.2 PASS independiente en ChatGPT: archivo response.txt recuperado por commit 7dcdf1a1fa74bfc1b447d058d825170162fd43ee, 103 bytes, SHA-256 e79d81ead1ab5f6484ec0ff95bddb117d79146ae53ad5bf578ad9b9e062006a1, contenido exacto, única adición del commit, main coincidente, repositorio privado y cero runs push. Intercambio autorizado de texto inocuo acreditado; no inferir transferencia binaria/grande, automatización ni borrado histórico. T05 reconciliación integrada y T06 cierre pendientes. B.2.6 no iniciado.

**Estado operativo PT0.** B12 APTO independiente y CF03/B10 PASS en vencimiento interno. Preflight hospedado sin API completado en el run 48688579260, intento 1, 63 s. H02 PASS en binario/configuración ensayados; H05 PASS de entrega e integración provisional, H06 PASS Playwright/axe en Chromium tablet y móvil. H01, H03 y H04 parciales. C01–C04 con API real siguen STOP. Despachos consumidos 2/6. [Resultado del preflight hospedado](work-packages/PT0/PT0-C-PREFLIGHT-HOSTED-001-REPORT.md).



**DEC-PT0-CLOSURE-RESIDUAL-01 — Aprobación expresa de Dirección, 2026-12-11. Se acepta conceptualmente la contención del efecto ante cancelación externa, condicionada a acreditación de confinamiento, protección de credenciales, invalidación de resultados cancelados y bloqueo de integración de resultados ausentes, ambiguos u obsoletos. No constituye PASS; registrar terminación de descendientes no observada y conservar prueba hospedada independiente de vencimiento interno. B12: mantener autorización de único commit delimitado a test_jobs.py sobre base exacta; publicación condicionada a confirmación administrativa de Dirección sobre disparadores externos y preflight técnico, seguida de relectura y revisión independiente. CF03/B10: autorizada preparación de variante manual mínima del informe, un despacho, 30 min, un intento, cero reintentos, vía registrada compatible; elevar cambio concreto antes de ejecutar si requiere main o ampliar perímetro. C: preparación autorizada, ejecución condicionada a aceptación B12, evidencia hospedada CF03/B10, acreditación del criterio alternativo y preflight de seguridad. Sin cambios en main, permisos, secretos, infraestructura permanente, despliegue o F1; máximo cinco despachos y presupuesto objetivo 10 USD. Aceptación final B.3, PT0 y F1 reservada a Dirección. La aprobación de esta resolución no constituye confirmación administrativa de disparadores externos.**

## 2. Arquitectura y evolución de las decisiones

```mermaid
flowchart TD
    L["Preparación local y clon aislado\nDEC-DEV-ISOLATION-001"] --> C1["Cloud-first inicial\nDEC-PT0-CLOUD-001"]
    C1 --> C3["Híbrida Cloud-first\nDEC-PT0-CLOUD-003"]
    C3 --> V["Validación Actions\nC03.4 y C03.5"]
    C3 --> F0["Realimentación auxiliar\nPT0-TRANS-04B"]
    F0 --> M["macOS + sandbox-exec\nantecedente DIAG; suspendido"]
    F0 --> LL["LINUX-001 · Landlock heredado\nBLOCKED; sustituido"]
    LL --> BW["LINUX-002 · Bubblewrap + AppArmor\nH.1 PASS sintético / H.2 custodia"]
    BW --> H4{"H.4 cierre formal\nAPTO"}
    H4 --> B["B · Cuatro jobs sintéticos\nrequiere autorización separada"]
    B --> C["C · Agente real y escritura remota\nrequiere nueva acreditación y autorización"]
    C --> A["Aceptación humana\nno automática"]
```

**Lectura del diagrama:** una transición tecnológica no cambia los objetivos de ingeniería ni convierte una prueba sintética en permiso operativo. Las alternativas macOS y Landlock se preservan como antecedentes, pero **no son instrucciones para lanzar nuevas ejecuciones**. El modo manual Run workflow sigue disponible bajo su contrato y autorización.

## 3. Estado actual y límites para continuar

| Área | Comprobación o antecedente | Conclusión operativa |
|---|---|---|
| SP1 / navegador | [C03.4 run 48132749450](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48132749450) y [C03.5 run 48134895690](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48134895690): 330 pruebas funcionales PASS, 51 a11y PASS, cero fallos, 42 exclusiones justificadas. | Validación técnica acreditada en su alcance; no aprobación integral de producto, ni custodia científica. Los ZIP de C03.5 no se inspeccionaron en el registro previo. |
| SP3 / ciencia | [Release C10-S Direct Zₜ](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-confirmatory-evidence); 3.606 archivos y 1.800 identidades primarias documentadas. | Evidencia científica sintética acotada al expediente, sin extrapolación empírica/predictiva; no confundir PDF Tier A con el paquete confirmatorio. |
| Infraestructura J02 | [LINUX-002 R04 run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416): 18/18 controles PASS; H.2 registra custodia privada íntegra. | Acredita el escenario sintético inspeccionado, no inferencia API, transferencia B, escritura remota ni autonomía C. **H.4 cerrado APTO (2026-12-09)**. |
| Antecedentes macOS | DIAG-002 FAIL CONTROLADO por SIGABRT; DIAG-003 suspendido. | No reabrir autorización consumida ni reactivar candidato; custodia DIAG-003 pendiente de comprobar. |
| PT0 / F1 | PT0 sigue abierto, PC04 cancelado y CI-004 descartado. | Ninguna evidencia aislada habilita Fase 1, publicación o cambios de main. |

**Próxima decisión operativa:** preparar ficha y autorización independientes para la etapa B, sin API. La etapa C permanece condicionada a controles reales de credenciales, inferencia, red, escritura remota, límites y P01–P08. El registro no concede por sí mismo ninguna de esas autorizaciones.

## 4. Contrato permanente de decisión y autorización

Toda decisión nueva o modificada debe incorporar: **ID estable; fecha y autoridad; problema y alternativas; decisión y motivación; fuentes Git/ejecuciones; alcance por SP, paquete, etapa y archivos; condiciones y exclusiones; naturaleza de la evidencia; estado de aplicación; relación explícita con decisiones anteriores; efecto sobre seguridad, costes, validación, custodia y publicación; maestros afectados; próximos gates**.

Separar los estados **propuesto**, **aprobado**, **implementado**, **verificado**, **aceptado**, **sustituido**, **suspendido** y **cerrado**. «Aprobado» no significa «implementado»; «PASS» no significa «aceptado»; «cerrado experimentalmente» no equivale a «acreditado operativamente»; «custodiado» no significa «publicable». Registrar autorizaciones **preparadas, concedidas, consumidas y caducadas/revocadas** sin reactivarlas por traslado de texto.


### 4.1 Ciclo de incorporación y cierre

```mermaid
flowchart LR
    P["Propuesta motivada\ny fuentes"] --> D["Aprobación expresa\ny alcance"]
    D --> I["Aplicación en paquete\nautorizado"]
    I --> E["Evidencias por clase\ny límites"]
    E --> R["Revisión y dictamen\nhumano"]
    R --> G["Persistencia Git\ny relectura exacta"]
    G --> T["Trazabilidad cruzada\ny siguiente gate"]
```

La decisión se integra en **su apartado normativo natural** de cada documento, no como apéndice sucesivo de actualizaciones. Development Progress conserva el diario cronológico; Evidence Artifact Register conserva la identidad y custodia de resultados; el Decision Register preserva el **porqué**, las sustituciones y la vigencia. No reescribir el pasado como si una tecnología descartada hubiera sido vigente desde el comienzo.

## 5. Correspondencia con documentos maestros

| Documento | Autoridad y propósito |
|---|---|
| Development Master Plan | Arquitectura, siete pasos, validación y dependencias; anexos B.12 y ámbito SP1–SP4. |
| Work Packages | Fichas y secuencias autorizables, precondiciones y entregables. |
| Acceptance Criteria | Condiciones de aceptación y evidencia exigible; aceptación humana independiente. |
| Codex Workflow / Initial Prompt / AGENTS.md raíz y web | Ejecución y límites; nunca sustituir autorización explícita por instrucciones genéricas. |
| Technical Baseline | Herramientas, scripts, seguridad y capacidades demostradas. |
| Authorized Source Map / Source Inventory / Local Sources Configuration Guide | Fuentes autorizadas, inventario verificable y recuperación auxiliar excepcional. |
| Evidence Artifact Register | Evidencia científica, de desarrollo e infraestructura; integridad, custodia y recuperación. |
| Development Progress | Último punto operativo, runs, bloqueos, pendientes y cierres. |

## 6. Expediente histórico íntegro y justificación de las transiciones

**Archivo histórico dentro de este mismo documento, conservado sin supresión de decisiones ni autorizaciones previas.** Las cláusulas que contradigan las secciones 1–5 se leen exclusivamente como relato de lo aprobado, probado o consumido entonces. Los encabezados «siguiente» o las indicaciones imperativas dentro del histórico **no habilitan trabajo actual**. La selección de Linux con Bubblewrap y AppArmor, el estado H.1/H.2/H.3 y el gate H.4 prevalecen frente a snapshots anteriores. Consultar Development Progress para el punto de ejecución de cada expediente.

<details>
<summary>Expediente histórico · decisiones, autorizaciones y resultados originales</summary>

# TGCV — Registro de decisiones de desarrollo

## Estado operativo de realimentación — LINUX-002 (2026-12-09)

RA04–RA06 permanecen aprobados. Agente auxiliar objetivo: Codex CLI no interactivo con Bubblewrap y perfil AppArmor específico, en runner Ubuntu 24.04; Landlock heredado descartado. Resultado LINUX-002: **viabilidad documental favorable, preparación del candidato BLOCKED por checkout incorrecto**. Codex encontró checkout limpio en rama `work`/SHA `6d0c02b02fd1095ed309533a5798d76f0b5fa88e`, mientras rama autorizada remota `web/pt0-feedback-poc` apunta a `cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9`. `web/AGENTS.md` requiere verificar rama antes de operar. Sin archivos de LINUX-002, commit, push, Actions ni API. V01/V08 parciales locales, V02–V07 NOT RUN; ninguna prueba hospedada ni sandbox acreditados. DIAG-003 suspendido; custodia del parche anterior en sesión Cloud actual NO VERIFICADA. Proseguir solo con checkout limpio y switch seguro a rama técnica exacta; no ejecutar reset/clean/stash ni eliminar otros trabajos. Si faltan archivos históricos, registrar custodia como pendiente, sin reconstrucción inventada. Preparación permitida limitada a dos nuevos archivos `web/feedback-poc/linux/probe.sh` y `web/feedback-poc/linux/workflow.yml` (workflow inactivo). Una ejecución hospedada eventual requerirá autorización específica y límites RA05: 1 run, 1 job Ubuntu24.04, máximo10min, cero API, solo lectura y AppArmor global intacto. Los párrafos anteriores sobre macOS, Landlock y autorizaciones consumidas son históricos, no sustituyen este estado.


## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Antecedente RA04–RA05, anterior al resultado LINUX-001 y sustituido en la selección tecnológica por el estado operativo LINUX-002 anterior. Codex Cloud conserva ingeniería principal; GitHub Actions Ubuntu 24.04 ejecuta J01 validación, J02 agente auxiliar Codex CLI con Landlock inicialmente candidato, J03 integración determinista y J04 revalidación. J02 recibe copia aislada autorizada y devuelve diagnóstico/parche; sin sudo ni credenciales Git de escritura. Mantener AppArmor global intacto, protección de credenciales API, red y archivos, pruebas/coordinador protegidos, control SHA, alcance, límites, deduplicación y aceptación humana. Reutilizar C01–C03/C05–C08 sujetos a compatibilidad; sustituir C04 si se acredita Linux. Modalidad manual Run workflow permanece vigente; autonomía no acreditada ni activada por defecto.

### Plan operativo 4B aprobado inicialmente (antecedente técnico, selección de Landlock superada)
- A — PT0-FEEDBACK-LINUX-001: viabilidad, un job Ubuntu 24.04, una ejecución hospedada máxima 10 min, cero API, contents:read, checkout sin credenciales persistentes, sin reintentos. V01 versión fijada; V02 Landlock efectivo; V03 AppArmor global intacto; V04 elevación denegada; V05 escritura autorizada permitida y exterior denegada; V06 archivos protegidos y credenciales ficticias inaccesibles según perímetro; V07 red de comandos restringida; V08 compatibilidad no interactiva hasta donde permita prueba sin API. Usar mecanismo oficial de prueba de la versión elegida, sin sandbox propio. Distinguir cobertura de Landlock y controles complementarios; ausencia de credenciales reales no acredita protección de API real. PASS solo con evidencia efectiva de controles obligatorios; compatibilidad real con inferencia pendiente de C. Si mecanismo no disponible o control no acreditable, BLOCKED; no simular PASS. Si falla, evaluar Bubblewrap con perfil AppArmor específico, sin cadena diagnóstica ni relajación global.
- B — realimentación sintética distribuida: cuatro jobs Ubuntu, defecto controlado, FAIL, transferencia, corrección determinista, integración, nuevo SHA, revalidación PASS; sin API. Reutilizar B01–B12 adaptando B04/B05 a Linux; distinguir integración Git local de escritura remota acreditada.
- C — realimentación real: sustituir adaptador por Codex CLI, acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operación autónoma. Consumo y ejecución requieren autorización expresa separada.
- Cada etapa exige revisión y aceptación antes de avanzar. PT0 abierto; F1 no autorizado. DIAG-003 suspendido, sin activación ni nuevas correcciones; conservar candidato local, parches e históricos RO-001/DIAG-001/DIAG-002. Custodia permanente pendiente, artefactos siete días, revisión de sensibilidad antes de publicación.

### Siguiente paquete: preparación local A
Codex Cloud TGCV Web Solo yo, rama web/pt0-feedback-poc, base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Preservar candidato DIAG-003 fuera del nuevo diff; no borrar trabajo sin copia verificada. Verificar fuente oficial y versión exacta CLI, mecanismo de sandbox sin API, perímetro y controles; STOP si no soportado. Proponer lista cerrada de archivos nuevos bajo web/feedback-poc/linux/ y plantilla inactiva fuera de .github/workflows; no modificar históricos ni componentes aceptados. Pruebas sintéticas inocuas, manifiesto SHA256, resultados individuales PASS/FAIL/BLOCKED/NOT RUN, evidencia de identidad y configuración antes/después, sin secretos. Regresión existente, distinguir B12 histórico si falla; no modificarlo sin autorización. Entregar parche íntegro, hash, bytes, líneas, árbol previsto, estado local/remoto e índice real vacío. Dirección autoriza diseño y preparación del encargo; ejecución local por lanzamiento expreso de Codex, sin commit técnico, push, Actions, API, main, publicación ni ampliación de permisos. Activación hospedada requiere revisión independiente y autorización separada.

Las especificaciones macOS, autorizaciones consumidas y secuencias 4B anteriores conservadas a continuación son antecedentes históricos, no instrucciones vigentes. RA04–RA06 sustituyen exclusivamente la selección tecnológica y secuencia operativa de realimentación; restantes restricciones y contratos siguen vigentes.




## Decisión de planificación PT0-TRANS-04B (2026-12-08)

**2026-12-09 · Dirección aprueba 4B.3b.4a.** Activación focal por push en web/pt0-feedback-poc desde 5a61d95825417d1c48f985c309ff8c8385086826, escenario correction, cuatro jobs read-only, 3 min/job, retención 7 días, cero API, sin main ni escritura remota. Preparar paquete 4B.3b.4b con revisión de disparadores contra diff exacto y autorización operativa separada antes de push. No autoriza ejecución todavía.

**2026-12-09 · Aceptación formal de Dirección.** Cerradas 4B.3b.2 y 4B.3b.3 en alcance local y sintético, candidato 5a61d95825417d1c48f985c309ff8c8385086826. Siguiente: preparar 4B.3b.4, primero ejecución hospedada de solo lectura sin API y después evaluación de escritura remota restringida. No se autoriza todavía activación, ejecución, modificación de main ni ampliación de permisos.

**2026-12-09 · Revisión independiente PT0-TRANS-04B.3b.3 — APTO en revisión independiente; posteriormente aceptado por Dirección.** Comparación 0a5995e33539dbcd516e4f834dd5a7ade958e713 → 5a61d95825417d1c48f985c309ff8c8385086826: ahead 2/behind 0, catorce archivos (siete técnicos, siete maestros); implementación 8536a3cb035459c7a45cb9cd86df31a65bd2f15c. Relectura directa de handoff.py, git_adapter.py, job.py, integration.py, macos-sandbox.sh, templates/feedback.yml, test_jobs.py y documentos de candidato; rama remota coincide. GitHub devuelve cero runs push para ambos commits; main permanece 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Se revisó fuente oficial fijada de upload-artifact y download-artifact: artifact-digest en output hexadecimal de 64 caracteres compatible, descarga por ID y ZIP bruto soportadas. Orquestación de cuatro jobs con contenidos read, plantilla inactiva, transferencias con validación de identidad y SHA-256, Git local transaccional sin remoto; no se detectó defecto estático bloqueante en alcance local. Las 27 pruebas PASS, npm validate, actionlint y comprobación de entorno constan en informe Codex, no reejecutadas independientemente. B04 confinamiento macOS efectivo, B01/B03 custodia y transferencia hospedadas, B05 perímetro macOS y B07–B09 concurrencia entre runners y escritura Git remota siguen SIN ACREDITAR. La prueba B07 solo demuestra commit Git local en repo sintético; B09 deduplicación local, no distribuida. Tras aceptación de Dirección, preparar 4B.3b.4 con autorización específica, primera ejecución de lectura sin API, sin token de escritura y sin relajar seguridad. Resolver activación desde rama predeterminada o repositorio aislado antes de cambiar workflows; no modificar main ni ejecutar Actions por este dictamen.

**2026-12-09 · Aprobación documental 4B.3b.** Dirección solicita persistir la especificación y continuar. Se adopta el diseño C01–C08, B01–B12 y secuencia 4B.3b.1–.5 de Plan Maestro §7.7 y Work Packages (2a6df5749e40276b41d58e98f804dd5dfdc5ee39 y 699aac8ac092577c4a2497811b86b7554a319604). Siguiente: preparar ficha de implementación Cloud, sin API ni Actions, con autorización operativa separada. No acredita aislamiento ni integración efectiva.

**2026-12-09 · Aceptación formal PT0-TRANS-04B.3a.** Dirección acepta el cierre en alcance de simulación determinista, candidato 0a5995e33539dbcd516e4f834dd5a7ade958e713, revisión independiente registrada en 3a92cf0bea889f8408e631ec371a237641890bb9. S01–S14 PASS reportados por Codex, código revisado independientemente, sin reejecución independiente. No acredita agente real, autenticidad de artefactos, persistencia entre jobs, concurrencia distribuida ni integración Git efectiva. Siguiente 4B.3b: especificar aislamiento, permisos y controles entre jobs; requiere autorización separada. No API, Actions, main, publicación ni F1.

**Arquitectura aprobada por dirección (2026-12-08), pendiente de acreditación mediante PoC 4B.** Codex Cloud permanece como ingeniería principal; Codex GitHub Action se selecciona como agente auxiliar de diagnóstico y corrección, no como sustituto ni reanudación de la tarea Cloud original. Uso selectivo por paquete: validación directa (Cloud), auxiliar (añade navegador Actions), o con realimentación autónoma (añade corrección y revalidación). Previsión cualitativa: uso excepcional SP1–SP2, selectivo SP3, especialmente útil SP4 (Playground y demostrador completo). No activar agente ni consumo API por defecto. Mantener workflow manual acreditado. Separar validación sin clave API, agente sin sudo ni credenciales Git de escritura, e integración determinista con comprobación de alcance y SHA. Autorización inicial delimita iteraciones, duración, coste, archivos y permisos; aceptación humana final. Credencial API específica, presupuesto y controles efectivos pendientes de especificación y PoC; no crear credenciales ni ejecutar sin autorización. Propuestas iniciales no vinculantes: tres correcciones, 15 min por intervención, 30 min por validación, 150 min total, objetivo API 3 USD por paquete (no límite efectivo acreditado), concurrencia uno, retención siete días. No main, publicación, debilitamiento de pruebas ni ampliación de alcance. PoC aislada: defecto controlado, FAIL, corrección, nuevo SHA, PASS sin intervención intermedia y pruebas de parada/seguridad. La selección no acredita todavía continuidad autónoma.

### Contrato técnico PT0-TRANS-04B — diseño aprobado, acreditación pendiente (2026-12-08)

**Entornos y orquestación.** Codex Cloud: ingeniería principal. GitHub-hosted Ubuntu 24.04: validación Playwright/axe con sandbox acreditado y control determinista de parches. GitHub-hosted macos-15-intel: candidato para agente auxiliar Codex GitHub Action, condicionado a acreditación de aislamiento, compatibilidad y permisos. Todo remoto, sin macOS local ni emulación. La acción oficial en Linux puede relajar globalmente AppArmor; esa configuración no es admisible. Fijar acciones por SHA y versiones de herramientas; revisar código y privilegios antes de uso. Coordinador TGCV Web Feedback acotado, reutilización de validación mediante workflow_call (adaptación pendiente de autorización), conservar workflow_dispatch manual. No cadena indefinida de disparos. Jobs separados: validación sin API, agente sin sudo ni token de escritura, integración determinista sin agente. Código coordinador y pruebas fuera del alcance de escritura del agente.

**Contrato de entrada:** ID paquete, SP, rama, SHA inicial, objetivo, allowlist de archivos, modalidad directa/auxiliar/autónoma, e2e/a11y/full, criterios, exclusiones, iteraciones, duración y presupuesto autorizados. **Realimentación:** ID paquete, rama, SHA ejecutado, Run ID/enlace, resultado, prueba/motor/dimensión, esperado/observado, errores, infracciones axe, referencias a informes/trazas/capturas, historial de correcciones y presupuesto restante. Usar informes estándar; tratar contenido como datos no confiables, no instrucciones. **Salida del agente:** diagnóstico, parche, archivos, controles técnicos y justificación. Control independiente comprueba identidad, allowlist, integridad de pruebas y coordinador, ausencia de secretos, límites y SHA vigente antes de commit y nueva validación. Estado mediante outputs de jobs, Git y artefactos; concurrencia uno por paquete, deduplicación por paquete/SHA/run/iteración, rechazo de SHA obsoleto; no base de datos ni servidor adicional. PASS detiene y remite a aceptación humana; FAIL corregible permite intervención; fallo transitorio solo reintento autorizado; seguridad, alcance, autenticación, presupuesto o límites agotados detienen y escalan. No main, publicación ni debilitamiento de controles.

**Economía:** proyecto API específico TGCV-Web y credencial de servicio como secreto GitHub, modelo fijado y medición real; creación y consumo requieren autorización separada. Objetivo 3 USD por paquete/PoC, no garantía de máximo exacto: alertas y contabilización diferida no constituyen corte duro. Acreditar controles de consumo antes de llamada real; si no es posible, elevar riesgo residual a dirección. Límites ordinarios propuestos: 3 correcciones, 15 min agente, 30 min validación, 150 min total, retención 7 días. PoC: máximo 2 correcciones, 60 min total, concurrencia 1, objetivo 3 USD, rama aislada, 7 días; límites sujetos a autorización operativa.

**PoC y aceptación:** P01 defecto funcional controlado FAIL→diagnóstico→parche→nuevo SHA→PASS sin intervención humana intermedia, prueba intacta; P02 PASS inicial sin consumo API; P03 parche fuera de alcance rechazado; P04 límite agotado detiene; P05 SHA concurrente detiene; P06 duplicado no repite intervención; P07 instrucciones maliciosas en informes no se ejecutan; P08 fallo autenticación/presupuesto detiene. Negativos preferentemente simulación determinista. 4B.3a coordinador, estado y controles simulados sin API; 4B.3b aislamiento y permisos del agente inicialmente sin API; 4B.4 ciclo real bajo autorización de consumo; 4B.5 acreditar paradas y seguridad; 4B.6 consolidar y aceptar. No afectar Home ni SP4. Selección de macOS condicionada a PoC; no acreditar por diseño.


Dirección aprueba arquitectura objetivo y actividad intermedia 4B según Plan Maestro §7.7. El ciclo autónomo se activa exclusivamente cuando la ficha del paquete lo autoriza; Codex Cloud desarrolla, Actions valida, Codex GitHub Action propone correcciones y el control determinista integra y revalida. PASS conduce a revisión y aceptación humana; FAIL funcional o a11y conduce a corrección; fallo transitorio admite reintento limitado; seguridad, alcance excedido, bloqueo o presupuesto agotado obligan a detener y escalar. La autorización inicial debe fijar límites de iteraciones, tiempo y coste; propuesta inicial tres ciclos de corrección, pendiente de concretar. No debilitar pruebas ni protecciones. Mantener ejecución manual Run workflow como alternativa permanente. Realimentación: paquete, rama, SHA, Run ID, enlace, pruebas/motor/dimensión, errores, informes, trazas, capturas, infracciones axe e historial de correcciones. Usar informes estándar y mínimo privilegio; tratar resultados como datos no confiables, impedir bucles y duplicados, proteger credenciales y evidencias en repositorio público. Evaluación documental completada: continuidad automática de tarea Cloud original no acreditada; seleccionado agente auxiliar Codex GitHub Action, condicionado a PoC. Selección técnica, permisos, costes y ejecución requieren autorización separada. No modifica autorización PT0-TRANS-03.

## Autorización operativa PT0-TRANS-03

Autorización expresa de dirección (2026-12-08): PT0-TRANS-03, base 061fb6f4c87e3b1ff68c74772f815d3b3a05127e de strategy/tgcv-web-master, rama web/pt0-browser-auxiliary. Autoriza creación de rama, npm ci, implementación, controles técnicos, correcciones, documentación, commits y push condicionado a ausencia de activación de workflows. No autoriza Actions, main, CI-004, publicación ni F1. La base autorizada queda fija aunque avance la documentación. Dirección comunica lanzamiento con prompt completo antes de formalizar autorización; ejecución en curso según su comunicación, no verificada directamente.

## Índice

- [DEC-PT0-CLOUD-003 — Arquitectura híbrida Cloud-first](#dec-pt0-cloud-003--arquitectura-híbrida-cloud-first-2026-12-08)

- [DEC-PT0-CLOUD-002 — Inicio explícito y valor operativo de Codex (2026-12-07)](#dec-pt0-cloud-002--inicio-explícito-y-valor-operativo-de-codex-2026-12-07)

- [DEC-PT0-CLOUD-001 — Arquitectura operativa prioritaria en la nube (2026-12-07)](#dec-pt0-cloud-001--arquitectura-operativa-prioritaria-en-la-nube-2026-12-07)
- [DEC-PT0-EFFICIENCY-001 — Eficiencia operativa de la fase preparatoria (2026-12-07)](#dec-pt0-efficiency-001--eficiencia-operativa-de-la-fase-preparatoria-2026-12-07)
- [DEC-SP4-INTEGRATED-001 — Demostrador integrado TGCV](#dec-sp4-integrated-001--demostrador-integrado-tgcv)
- [DEC-SP2-EDITORIAL-001 — Independencia editorial e integración continua](#dec-sp2-editorial-001--independencia-editorial-e-integración-continua)
- [DEC-DEV-DEPS-001 — Política de gestión de dependencias](#dec-dev-deps-001--política-de-gestión-de-dependencias)
- [DEC-DEV-COMMANDS-001 — Catálogo de comandos](#dec-dev-commands-001--catálogo-de-comandos)
- [CD1-PERSIST-001 — Persistencia incremental](#cd1-persist-001--persistencia-incremental)
- [PT0.5-CD1 — Consolidación documental intermedia](#pt05-cd1--consolidación-documental-intermedia)
- [DEC-DEV-ISOLATION-001 — Perfiles de seguridad y clon independiente (decisión histórica de preparación local)](#dec-dev-isolation-001--perfiles-de-seguridad-y-clon-independiente-decisión-histórica-de-preparación-local)
- [DEC-SP1-BILINGUAL-001 — Home bilingüe y secuencia de páginas](#dec-sp1-bilingual-001--home-bilingüe-y-secuencia-de-páginas)
- [DEC-SP3-ARTIFACT-PUBLICATION-001 — Disponibilidad pública de artefactos científicos](#dec-sp3-artifact-publication-001--disponibilidad-pública-de-artefactos-científicos)
- [Registro cronológico de decisiones y autorizaciones de PT0](#registro-cronológico-de-decisiones-y-autorizaciones-de-pt0)

Registro de decisiones aprobadas, su alcance, justificación y antecedentes; el Plan Maestro define el procedimiento vigente.

## DEC-PT0-CLOUD-003 — Arquitectura híbrida Cloud-first (2026-12-08)

**Estado: aprobada por dirección; ejecutor auxiliar implantado y acreditado, 4B pendiente.** Codex Cloud asume el ciclo de ingeniería de SP1–SP4: análisis, implementación, calidad, pruebas unitarias, build, diseño de pruebas de navegador, diagnóstico, corrección y documentación. GitHub Actions se limita a ejecutar Playwright y axe-core cuando sean aplicables, con herramientas e informes estándar. GitHub conserva la fuente única de verdad. Dirección y ChatGPT autorizan y aceptan paquetes.

Justificación: informes Cloud comunicados por dirección acreditan descarga de los tres motores pero no navegación segura en ninguno; Chromium sin sandbox utilizable, Firefox con uid_map de solo lectura y WebKit sin seis bibliotecas. Ejecución automática de setup v4–v6 no acreditada. No se afirma incompatibilidad permanente. No continuar investigación del entorno actual.

PC01–PC03 quedan como antecedentes; PC04 cancelado; CI-004 descartado; infraestructura compleja no se integra. PT0 abierto. Transición aprobada: consolidación documental y esquema operativo, simplificación Cloud, implementación auxiliar por Codex, prueba real de tres motores, aceptación PT0 y preparación F1. Plan Maestro §§7.1, 7.4 y 7.7 son normativos. No autoriza main, publicación ni ejecución CI-004.

Seguridad proporcional al riesgo como principio rector SP1–SP4; conservar sandbox Chromium obligatorio, protecciones predeterminadas de Firefox/WebKit, runner efímero, SHA autorizado, permisos mínimos, sin credenciales persistentes ni relajación global de AppArmor. Revisar amenazas ante cambios de alcance, contenido no confiable o actualización de navegador; no reducir controles sin decisión expresa.

C03.4 (run 48132749450) acredita sandbox efectivo mediante perfil específico, UID ordinario, PID anidado y seccomp; C03.5 (run 48134895690, job 147720644781) acredita full: 330/369 E2E y 51/54 a11y PASS, cero FAIL, 42 exclusiones justificadas (F18–F26 escritorio, F33–F34 tableta/móvil, A04 escritorio); A04 6/6 PASS. Candidato 8314cbf205619f75f4a2222a5835eefdd1cbdcff; workflow main 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Informes 16201093024 y 16200448566, retención siete días; metadatos y logs verificados, ZIP no inspeccionados. Véase Development Progress.

Las decisiones anteriores se conservan como antecedentes en cuanto contradigan esta distribución.

## DEC-PT0-CLOUD-002 — Inicio explícito y valor operativo de Codex (2026-12-07)

**Complemento aprobado sobre CI:** workflow transversal SP1–SP4, cuatro modalidades, PT0 push restringido en `web/pt0-validation` con solicitud separadamente autorizada, F1 lanzamiento manual tras integración expresamente autorizada, custodia por niveles y retención pública de 30 días, sin relajación de sandbox. Especificación canónica Master Plan §7.7.1–10. Implementación inicial persistida; acreditación y autorización de ejecución pendientes. No implica autorización de main, F1 ni publicación.

**Aprobada por dirección.** El inicio explícito mediante la ficha autorizada es suficiente; la activación automática de la habilidad y la observación del orden de arranque no son requisitos de aceptación. Antes de instalar o ejecutar, Codex debe verificar repositorio, rama, SHA, integridad, fuentes y alcance; si no puede hacerlo, detenerse. El script provisional no instala dependencias. La autonomía exigida comienza con la recepción del paquete: implementar, probar, diagnosticar, corregir dentro de alcance y entregar evidencias sin supervisión comando a comando. Priorizar código del Playground y demostrador integrado, pruebas funcionales, responsive, visuales, accesibilidad (Playwright/axe-core) y calidad técnica. La aceptación humana y científica y las autorizaciones de consolidación y publicación siguen separadas. Preservar los resultados originales de ambas acreditaciones; no reclasificarlos retroactivamente. No se autoriza tercera acreditación completa, instalación, F1 ni publicación. Completar controles pendientes con alcance y autorización específicos. Evaluar valor neto por autonomía y reducción de intervención manual, no por automatización del arranque. Complementa DEC-PT0-CLOUD-001 y DEC-PT0-EFFICIENCY-001.

## DEC-PT0-CLOUD-001 — Arquitectura operativa prioritaria en la nube (2026-12-07)

**Antecedente:** la distribución de responsabilidades y el workflow quedan sustituidos por DEC-PT0-CLOUD-003; se mantienen las reglas compatibles de aislamiento, respaldo y autorización.

**Estado:** dirección selecciona arquitectura objetivo cloud-first durante PT0; respaldo registrado; verificación de viabilidad remota pendiente. ChatGPT y Codex web + GitHub serán el modelo principal; Astro, Starlight, TypeScript, Vitest y Playwright se ejecutarán en entornos remotos, con GitHub Actions para automatización cuando proceda. Los cuatro subproyectos no dependerán del equipo local. WSL y Codex CLI instalados se conservan como auxiliares, no infraestructura obligatoria. Codex y Prompt Inicial reservados para Fase 1.

Antes de adaptar infraestructura y maestros: realizar respaldo local espejo de todas las referencias Git remotas anunciadas (main, ramas, etiquetas e historial), verificar integridad y cobertura; preservar separadamente cambios locales no publicados y evidencias. Distinguir respaldo Git de metadatos de plataforma y LFS si aplica. Después contrastar acceso privado, configuración reproducible, permisos/perfiles, ramas, CI, evidencias, preview privada y límites; adaptar únicamente documentos y procedimientos afectados. No iniciar Codex ni publicar, ni ampliar EXEC-004 o autorizar commits técnicos por esta decisión. Mantener DEC-PT0-EFFICIENCY-001 y evitar duplicación de preparación. El entorno local es auxiliar; implementación y aceptación remotas aún pendientes.


### Arquitectura operativa objetivo — DEC-PT0-CLOUD-001

Aprobada por dirección el 2026-12-07; viabilidad e implantación pendientes. GitHub es fuente única de verdad. Dirección opera desde navegador sin dependencia del equipo local. ChatGPT dirige, diseña, planifica y supervisa; Codex web implementa y valida remotamente desde Fase 1. GitHub coordina mediante documentación, código, ramas, pull requests y evidencias; no se presupone contexto conversacional compartido.

```mermaid
flowchart TD
    U["Dirección · navegador · cualquier dispositivo"]
    C["ChatGPT · dirección técnica, diseño y supervisión"]
    X["Codex web · desarrollo remoto desde Fase 1"]
    G["GitHub · fuente única de verdad · ramas, PR, maestros y evidencias"]
    R["Entornos remotos · Astro, Starlight, TypeScript, Vitest, Playwright"]
    A["GitHub Actions · automatización y validación"]
    P["Preview privada y resultados · sin publicación no autorizada"]
    L["Equipo local · backup y recurso auxiliar · WSL / Codex CLI"]
    U <--> C
    U <--> X
    C <--> G
    X <--> G
    G --> R
    G --> A
    R --> P
    A --> P
    G -. respaldo .-> L
    P --> U
```

Los cuatro subproyectos deben poder desarrollarse con el equipo local apagado. WSL y Codex CLI quedan como recursos auxiliares, no requisitos ordinarios. Mantener un único proyecto Astro, Starlight y tecnologías aprobadas; no rediseñar Home ni cambiar alcance editorial o científico. Antes de transición: respaldo espejo Git verificado y preservación separada del trabajo local y evidencias; después comprobar acceso privado, configuración reproducible, permisos equivalentes a perfiles, CI, almacenamiento de evidencias, preview privada y límites. No activar Codex ni Prompt Inicial hasta Fase 1 autorizada. No publicar ni ampliar EXEC-004. Las prescripciones locales anteriores se conservan como antecedentes o procedimientos auxiliares, no como arquitectura objetivo obligatoria; reconciliación operativa detallada pendiente tras backup. Aplicar DEC-PT0-EFFICIENCY-001.


### Alcance y aplicación de la decisión

El modelo operativo vigente es híbrido Cloud-first (DEC-PT0-CLOUD-003). El paquete autorizado es la unidad de trabajo. PT0 comprende la preparación y acreditación del entorno; el diagnóstico inicial y el desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica por esta definición.

El paquete autorizado es la unidad de trabajo, independiente de dispositivo y sesión. Ciclo: (1) ChatGPT prepara objetivo, alcance, exclusiones, fuentes con referencias Git, dependencias, entregables y criterios; (2) dirección autoriza el paquete; (3) GitHub proporciona base consolidada y rama específica, nunca main; (4) Codex Cloud implementa, prueba y corrige autónomamente dentro del alcance; (5) GitHub Actions realiza validación independiente reproducible cuando esté autorizada; (6) ChatGPT y dirección revisan resultados técnicos, funcionales, visuales, editoriales y científicos; (7) consolidación Git autorizada, verificación remota, actualización de maestros y cierre. No presumir contexto compartido entre agentes: persistir ficha, decisiones, resultados y referencias. Autorizaciones de implementación, commit/push/integración y publicación son independientes. Supervisar por hitos, no por comandos.

Repositorio público verificado mediante metadatos GitHub: cualquier push puede exponer contenido. Mantener visibilidad existente; entorno Solo yo, red pública general deshabilitada, dominios de paquetes habilitados únicamente según necesidad autorizada, SSH deshabilitado, sin secretos ni puertos públicos. No equiparar instrucciones con controles efectivos. Sustituir perfiles CLI por capacidades remotas verificadas: auditoría de solo lectura y desarrollo limitado al paquete, aislamiento, mínimo privilegio, credenciales gestionadas sin exposición, operaciones Git supervisadas. No ampliar permisos automáticamente. Preview HTTP privada pendiente de verificar antes de uso. Material restringido requiere destino remoto autorizado separado; no crear repositorio ni cambiar visibilidad sin aprobación.

La dirección aprueba persistir este modelo integrado; viabilidad y aceptación pendientes. La preparación de configuración Cloud en PT0 es distinta de activar el Initial Prompt o ejecutar paquetes F1.



El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

## DEC-PT0-EFFICIENCY-001 — Eficiencia operativa de la fase preparatoria (2026-12-07)

**Estado:** aprobada por dirección; aplicación inmediata hasta el cierre de PT0. Codex y su Prompt Inicial se reservan para la Fase 1 y sus cuatro subproyectos. No anticipar su activación.

- ChatGPT ejecutará directamente las operaciones disponibles en GitHub; evaluar GitHub Actions para validaciones automatizables, dentro de las autorizaciones vigentes. WSL únicamente cuando sea necesario el entorno local; agrupar comandos en bloques significativos, preferir herramientas reutilizables y evitar scripts desechables, sustituciones frágiles y microgestión.
- Separar granularidad de planificación y evidencia de granularidad de intervención humana. Agrupar implementación, comprobaciones y validaciones con paradas automáticas; supervisar por hitos y decisiones relevantes. Aplicar rigor proporcional al riesgo sin reducir criterios de aceptación, integridad, trazabilidad ni gates autorizados.
- Consolidar documentación por hitos significativos; no crear nuevos paquetes o auditorías de preparación salvo necesidad justificada. Minimizar intervenciones de dirección, no meramente longitud de comandos. Resolver errores técnicos directamente cuando sea posible.
- Aplicar desde PT0.5.6.7/6.3.2: consolidar I04, agrupar I01–I03 e integración, agrupar validaciones estáticas, sintéticas, piloto y matriz respetando gates; después evaluación, resolución autorizada y cierre. Revisar brevemente actividades restantes de PT0 para eliminar redundancias.
- No amplía EXEC-004 ni autoriza commit/push técnico, cambios de producto, dependencias, main o publicación. Si automatizar exige ampliar alcance, solicitar autorización agrupada y explícita. No altera arquitectura ni criterios de cierre de PT0/Fase 1.

## DEC-SP4-INTEGRATED-001 — Demostrador integrado TGCV

**Estado:** aprobada y confirmada por la dirección. **Fuente:** Plan maestro TGCV, páginas 110–112. Confirmación explícita en página 111: la concepción es coherente con la Home; la correspondencia entre fases VALUE y operaciones TGCV se resolverá mediante diseño funcional específico posterior. La experiencia integrada de transformación y construcción de valor constituye el alcance aprobado, no una especificación técnica definitiva. Prevalece sobre cualquier formulación anterior que proponga dos aplicaciones o derive requisitos del caso clínico.

El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado.

La especificación conceptual completa, diagrama, responsabilidades, tabla de arquitectura y continuidad Home–Playground–Experimenta–Starlight se mantienen en la sección 6.2 del [Development Master Plan](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md). Esta decisión no aprueba una arquitectura técnica definitiva ni una correspondencia exacta de fases, ni acredita implementación. Aplicar a paquetes, fuentes, instrucciones Codex, aceptación y seguimiento.

## DEC-SP2-EDITORIAL-001 — Independencia editorial e integración continua

Estado: aprobada explícitamente por dirección (página 37). Identificador asignado para trazabilidad documental.

- Una única fuente editorial canónica para cada capítulo.
- Un único proyecto Astro para toda la web.
- Integración de contenidos reproducible y versionada.
- Preservación íntegra del contenido editorial aprobado.
- Evolución independiente del libro y de la web.
- Sincronización de capítulos, traducciones, figuras, glosarios y referencias.
- Separación entre integración técnica y autorización de publicación.

| Identificador | Paquete | Objetivo |
|---|---|---|
| SP2-IE.1 | Contrato de integración editorial | Definir el contrato de integración editorial |
| SP2-IE.2 | Mecanismo reproducible de sincronización | Construir el mecanismo de sincronización |
| SP2-IE.3 | Integración de capítulos y recursos aprobados | Integrar los capítulos y recursos ya aprobados |
| SP2-IE.4 | Validación de fidelidad editorial y visual | Validar la fidelidad editorial y visual |
| SP2-IE.5 | Procedimiento permanente de actualización | Establecer el procedimiento de actualización continua |

SP2-IE.5 establece una capacidad permanente, no una tarea que termine con la primera versión de la web.

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro antes de elegir tecnología. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar.

Propagar a Development Master Plan, Work Packages, Authorized Source Map, AGENTS.md raíz y web, Codex Workflow, Technical Baseline, criterios de aceptación editorial y Learning Master Architecture. La referencia histórica a PT0.7 queda reconciliada: actualización realizada durante CD1.4 en la rama editorial correspondiente: Learning Master Architecture v2.1, commit f601b4e102e36e5c0591768b276ddd8dc8194d5d. La plataforma Astro + Starlight está establecida; el mecanismo concreto de sincronización queda pendiente de auditoría PoC.

## DEC-DEV-DEPS-001 — Política de gestión de dependencias

Estado: aprobada explícitamente por dirección, página 84. Identificador documental asignado.

| Aspecto | Política aprobada |
|---|---|
| Gestor | npm |
| Instalación reproducible | npm ci |
| Lockfile | Versionado obligatorio |
| Dependencias existentes | Conservar salvo justificación técnica |
| Nuevas dependencias | Autorización previa |
| Actualizaciones | Autorización previa |
| Opcionales | Respetar resolución npm |
| Auditoría | npm audit |
| Correcciones automáticas | No ejecutar sin autorización |
| node_modules | Prohibida modificación manual |
| Globales | Limitadas a herramientas del entorno |
| Node y npm | Mantener línea base validada |

Codex puede inspeccionar dependencias, analizar incompatibilidades, ejecutar instalaciones reproducibles dentro del alcance autorizado y proponer mejoras. No puede ejecutar por iniciativa propia npm update, npm audit fix, npm audit fix --force, npm prune, instalar nuevas dependencias ni cambiar versiones de Astro, Starlight u otras dependencias. La autorización de desarrollo no implica autorización de red ni de cambios tecnológicos.

Conservar las siete dependencias opcionales extraneous y package-lock.json conforme al dictamen de PT0.5.4.2. Aplicar en Technical Baseline 7.4.3 y web/AGENTS.md sección 12; instrucciones incorporadas en web/AGENTS.md durante CD1.4, commit fa71a99b19d7340725410605da0e2fa1d1a1f269; verificación integral pendiente.

## DEC-DEV-COMMANDS-001 — Catálogo de comandos

Aprobado página 85. Catálogo completo en Technical Baseline 7.4.4; distinguir comandos de ejecución inmediata y referencia. Scripts de calidad consolidados en PT0.5.5; otros scripts pendientes según Technical Baseline.

## CD1-PERSIST-001 — Persistencia incremental

**Ratificación de dirección (2026-12-07):** cada avance debe integrar decisiones, implementación, resultados, limitaciones y siguiente paso en los maestros afectados, persistir y verificar relectura remota antes de continuar. No aplazar hasta PT0.7 ni depender de memoria conversacional.

Identificador original de la decisión explícita de página 100 (anterior alias documental DEC-DEV-CD1-001). Cada conversación con avances debe completar el ciclo: analizar el bloque o trabajo, identificar decisiones y requisitos, actualizar directamente los documentos afectados, persistir en GitHub, verificar referencia remota y contenido recuperado, e informar resultados y pendientes. No esperar a un hito futuro ni a completar un documento. Mantener explícito su estado de elaboración. Si falla la escritura, comunicar el bloqueo y no declarar consolidado el avance. La persistencia parcial no equivale a completitud. Aplicar durante CD1 y los cuatro subproyectos.

Justificación: evitar pérdida de conocimiento operativo y permitir continuidad independiente del chat. Alcance: todos los documentos de desarrollo, instrucciones permanentes y maestros afectados. La suficiencia se verifica mediante los seis criterios de Acceptance Criteria y la matriz de trazabilidad de CD1.5; no basta existencia de archivos. Estado: aprobada, aplicación en curso.


**Refuerzo aprobado por dirección (2026-12-06).** Al finalizar cada actividad o paso operativo, identificar todos los maestros e instrucciones afectados y actualizar sus secciones correspondientes con decisiones aprobadas, requisitos, procedimientos y resultados verificados. Development Progress es registro cronológico y punto de continuidad, no sustituto de los maestros. Distinguir estados propuestos, aprobados, implementados, verificados y pendientes. Persistir y verificar en GitHub los documentos afectados antes de declarar cerrada la actividad; informar de bloqueos de autorización o escritura. Mantener los documentos progresivamente, sin aplazar actualizaciones necesarias al cierre del paquete. La consolidación final verifica coherencia, no sustituye mantenimiento continuo. Evitar duplicaciones y preservar la función de cada documento. Mantener los límites de autorización vigentes.

## PT0.5-CD1 — Consolidación documental intermedia

Actividad aprobada en página 88, intercalada entre PT0.5.4 y PT0.5.5; no sustituye PT0.7. Mantener suspendida la selección e instalación de herramientas; el cierre CD1 no autoriza su reanudación.

| Paso | Actividad | Entregable |
|---|---|---|
| CD1.1 | Verificar GitHub | Referencia remota y coincidencia local verificadas |
| CD1.2 | Crear rama específica | web/f0-documentation-consolidation desde strategy/tgcv-web-master |
| CD1.3 | Persistir plan y documentos | Documentos completos, autocontenidos, versionados |
| CD1.4 | Incorporar AGENTS y reconciliar maestros | Instrucciones activas y maestros afectados; integración editorial en su rama independiente |
| CD1.5 | Verificar integridad y coherencia | Auditoría de cobertura, decisiones, procedimientos, restricciones y contradicciones |
| CD1.6 | Consolidar y sincronizar | Integración autorizada en strategy/tgcv-web-master y sincronización local |

La rectificación posterior de dirección registrada en Development Progress prevalece: el cierre CD1 no autoriza retomar PT0.5.5 ni ningún otro paquete; se requiere decisión posterior expresa. No intervenir en main. Distinguir decisiones aprobadas, propuestas y validaciones pendientes. No declarar implementado lo diseñado. Excluir credenciales, configuraciones sensibles y rutas personales absolutas de documentos públicos; utilizar guía local. Cada decisión relevante aprobada actualiza el documento correspondiente, cada paquete cerrado actualiza seguimiento y cada consolidación tiene commit verificable. GitHub es fuente de verdad; conversación no es repositorio documental.

## DEC-DEV-ISOLATION-001 — Perfiles de seguridad y clon independiente (decisión histórica de preparación local)

Se conservan los objetivos de aislamiento y mínimo privilegio; su implementación local no es requisito vigente. La ejecución ordinaria utiliza capacidades Cloud verificadas conforme a DEC-PT0-CLOUD-001.

Estado: configuración adoptada y validada históricamente dentro del alcance ensayado (páginas 47–73; recapitulación 96–97). Identificador documental asignado. Justificación: el worktree vinculado depende de metadatos Git externos al sandbox y bloqueaba git status. Evitar ampliar permisos sobre TGCV original o desactivar restricciones. Adoptar clon independiente TGCV-web con .git propio y mismo remoto, preservar TGCV original y respaldo del worktree. Audit: lectura autorizada, escritura denegada, red deshabilitada, approval never. Dev: lectura autorizada, escritura dentro de raíz autorizada TGCV-web, red deshabilitada, approval on-request. Consolidación supervisada según operación y autorización, acceso GitHub cuando proceda, no tercer perfil permanente. Configuración local fuera del repositorio, sin credenciales ni rutas personales versionadas. Las pruebas acreditan comportamiento observado, no garantía absoluta de aislamiento.

| Documento | Aplicación |
|---|---|
| Technical Baseline | Configuración completa, diagnóstico, pruebas y migración |
| Codex Workflow | Selección de perfiles y procedimientos |
| AGENTS.md | Restricciones generales de acceso y seguridad |
| Authorized Source Map | Acceso selectivo a fuentes externas |
| Initial Prompt | Restricciones de auditoría inicial |
| Decision Register | Justificación y alcance de esta decisión |
| Development Progress | Cierre y validaciones históricas |

No habilitar nuevas fuentes externas sin autorización selectiva y comprobaciones correspondientes. Conservar respaldo hasta autorización expresa.

## DEC-SP1-BILINGUAL-001 — Home bilingüe y secuencia de páginas

Aprobada por dirección el 2026-12-06. Completar PT1.1.1 infraestructura compartida y bilingüe, PT1.1.2 Home EN y PT1.1.3 validación integral ES/EN antes de PT1.2 Explora. Preservar Home ES aprobada, reutilizar componentes y estilos, reconciliar copy inglés con decisiones vigentes y aceptar cada página posterior en ambos idiomas antes de iniciar la siguiente. No crear un paquete principal adicional ni autorizar implementación o publicación en CD1. Identificador asignado para trazabilidad. Aplicación en Master Plan, Work Packages, Acceptance Criteria, Source Inventory, Authorized Source Map, Technical Baseline, Codex Workflow e Initial Prompt; reconciliación de maestros afectados realizada en CD1.4; referencias y commits registrados en Development Progress.

## DEC-SP3-ARTIFACT-PUBLICATION-001 — Disponibilidad pública de artefactos científicos

Aprobada por dirección el 2026-12-06. Separar almacenamiento original de disponibilidad pública: enlazar versiones verificadas existentes en GitHub o repositorios científicos; para artefactos solo locales, subir únicamente copias seleccionadas, verificadas y expresamente autorizadas a GitHub o repositorio científico adecuado, preferido para datasets voluminosos y grandes paquetes. Si no publicable, presentar resultados autorizados y limitaciones de acceso. Preservar originales, registrar correspondencia, integridad, permisos y enlaces, no exponer rutas locales. La subida a repositorio público requiere autorización independiente del despliegue web. Aplicación en Evidence Artifact Register, Authorized Source Map, Work Packages PT3.4–PT3.7 y Acceptance Criteria SP3. Aplicación adicional en Local Sources Configuration Guide, Codex Workflow e Initial Prompt; reconciliación de maestros afectados realizada en CD1.4; referencias y commits registrados en Development Progress. Identificador asignado para trazabilidad; no autoriza subidas ni ejecución ahora.

## Registro cronológico de decisiones y autorizaciones de PT0

### Precisión aprobada — continuidad CD1.5 y PT0.7 (2026-12-06)

CD1.5 exige una prueba independiente de continuidad documental desde GitHub, sin memoria de conversaciones anteriores ni PDF: recuperar decisiones, procedimientos, estado de suspensión y pendientes, sin exigir la operacionalización todavía pendiente. PT0.7 exige una segunda prueba independiente de continuidad y operatividad integral tras completar y aceptar PT0.5.5–PT0.5.8 y PT0.6: comprobar la línea base técnica, visual y funcional, herramientas y controles de calidad, perfiles y procedimientos efectivos, y preparación para iniciar F1. Reutilizar evidencias vigentes de CD1 sin duplicar comprobaciones innecesarias; verificar cambios y carencias posteriores. Ninguna prueba autoriza por sí misma reanudar F0, iniciar F1 o publicar.

### Actualización operativa PT0.5.5 — 2026-12-06

Estado histórico previo a consolidación (2026-12-06): PT0.5.5 reanudado expresamente tras CD1; 6/8 actividades completadas. Selección aprobada e instalación local verificada; configuración, validación efectiva y consolidación pendientes. No autoriza otros paquetes.

Decisión aprobada por usuario: reanudación limitada a revisión y posterior autorización expresa de instalación de las nueve versiones exactas enumeradas en Technical Baseline. Preservar infraestructura y opcionales; sin force, legacy-peer-deps ni fixes automáticos. No autoriza nuevas dependencias, publicación ni otros paquetes.

### PT0.5.5.7 — Resolución autorizada (2026-12-06)

Usuario aprueba proteger documentación normativa/editorial del formato automático, limitar scripts a archivos técnicos, normalizar controladamente los 13 archivos fuente señalados por Prettier, preservar contenido/diseño/comportamiento Home, identificar requisitos unitarios reales sin pruebas artificiales ni refactorización innecesaria, mantener exigencia quality y no instalar dependencias adicionales. Primero previsualizar diff de formato sin escribir fuentes y comprobar configuración ESLint; después aplicar únicamente cambios revisados y validar regresión. Vitest sin pruebas no es PASS; si no hay requisito adecuado mantener pendiente explícito. PT0.5.5 6/8; configuración en curso, sin consolidación técnica autorizada. Actualizar AGENTS y texto normativo Workflow conjuntamente tras verificar reglas efectivas.

### PT0.5.5.7 — Extracción funcional y pruebas unitarias autorizadas (2026-12-06)

Usuario aprueba extracción mínima de selección de canales de SocialLinks.astro a src/lib/social-links.ts y ocho pruebas en src/lib/social-links.test.ts: ausencia en producción, placeholders en desarrollo, HTTPS, vacío, HTTP, espacios, mezcla y canales activos en desarrollo. Preservar regex y comportamiento existente, tipos, orden, marcado, estilos y condiciones de publicación; sin dependencias adicionales. Validar ocho pruebas, check/lint/formato/build y equivalencia con referencia de artefactos anterior. No constituye validación completa de URL ni de interacción DOM. Pendiente ejecución local y aceptación; PT0.5.5 6/8. Sin autorización de commit técnico ni publicación.


### Estado de consolidación PT0.5.5 — 2026-12-06

PT0.5.5: consolidación técnica verificada en GitHub, commit 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900, rama strategy/tgcv-web-master. 21 archivos (15 modificados, 6 nuevos), 2913 inserciones y 269 eliminaciones. Validación local final aportada por usuario: Astro Check 19 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 (1,51 s), build 9,78 s, dos páginas y Pagefind; advertencias docs/i18n/site conocidas. Push y árbol limpio, divergencia 0/0 según salida local; cabecera, inventario y package.json recuperados directamente de GitHub. Nueve devDependencies exactas, validate secuencial estricto; test:watch confirmado por usuario. Instalación limpia final no repetida; dos extraneous residuales no se eliminan manualmente. No equivale a validación integral de navegador, accesibilidad o Codex. PT0.5.5.8 técnicamente completado; cierre formal en Development Progress tras reconciliación. PT0.5.6 requiere autorización expresa.


### PT0.5.6.3 — Selección aprobada y cierre (2026-12-06)

Dirección aprueba @playwright/test 1.65.2 y @axe-core/playwright 4.14.1 como devDependencies exactas; Chromium, Firefox y WebKit; headless habitual, headed cuando proceda. Resolución temporal estricta PASS: cinco registros añadidos, cero eliminados y cero versiones existentes modificadas. Inventario preliminar 21/24 presentes; requisitos efectivos y arranque pendientes. PT0.5.6.3 cerrado; PT0.5.6 3/8 (37,5 %). PT0.5.6.4 autorizado: sincronizar documentación, preparar y verificar manifest y lockfile, npm ci, consultar requisitos efectivos, solicitar autorización separada para paquetes Ubuntu, instalar navegadores, verificar arranque de tres motores y ejecutar npm run validate. No sudo ni cambios de sistema sin autorización específica; preservar versiones existentes, diseño y comportamiento Home. No se ha instalado nada todavía.


### PT0.5.6.4 — Autorización específica de dependencias Ubuntu (2026-12-06)

Dirección autoriza expresamente la instalación de los 118 paquetes nuevos y actualización de los 12 existentes (4 GLib, 8 Mesa) evaluados en la simulación APT, sin eliminaciones, sin actualización general ni recomendados adicionales. Repetir simulación inmediatamente antes de ejecutar; detener si cambia el conjunto previsto. sudo exclusivamente para esta operación APT directa; verificar después mediante dpkg y Playwright. Autorización no equivale a ejecución; paso 5 en curso, 4/8 completados. Rama strategy/tgcv-web-master; sin cambios adicionales de código autorizados.


### PT0.5.6.4 — Consolidación y cierre (2026-12-06)

Dirección autorizó expresamente commit/push y sincronización. Commit técnico e710bbc7ef531e45f2dfb67fae8af93d1249311b verificado directamente en GitHub: únicamente web/package.json y web/package-lock.json, 75 inserciones según salida local y diff remoto, dos devDependencies exactas y cinco registros nuevos; sin cambios de scripts ni versiones previas. Rebase sin conflictos, hashes 2/2, árbol limpio y divergencia 0/0 en el checkpoint técnico aportado. PT0.5.6.4 cerrado técnicamente; PT0.5.6 4/8 (50 %), PT0.5 5/8 (62,5 %). Siguiente .5 configuración, previa sincronización de estos cierres documentales. No se acredita aún prueba Home, axe ni operacionalización integral.


### PT0.5.6.5 — Configuración aprobada (2026-12-06)

Dirección aprueba arquitectura y secuencia PT0.5.6.5: tests/e2e y tests/a11y separados de Vitest; configuración compartida playwright.config.ts; matriz Chromium, Firefox y WebKit × escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px (9 combinaciones). Servidor gestionado por Playwright independiente del habitual; headless, ejecución serial inicial, cero reintentos, capturas y trazas en fallo, informes terminal y HTML local, artefactos excluidos de Git. Objetivo WCAG 2.2 AA sin certificación integral. Mantener npm run validate sin cambios; añadir test:e2e y test:a11y; evitar descubrimiento cruzado Vitest/Playwright. Sin referencias visuales permanentes hasta PT0.6. Secuencia: aprobación, configuración Playwright, separación de ámbitos, exclusiones, scripts, verificación y consolidación autorizada. Estado aprobado, no implementado.


### PT0.5.6.5 — Consolidación técnica (2026-12-06)

Configuración técnica consolidada en e2c4b68b2745c6893740cb6082d2aa964fbba0f3, verificado directamente en GitHub: cuatro archivos previstos, scripts separados, validate intacto, matriz de nueve proyectos y exclusiones. Salida local: 55 inserciones/1 eliminación, lockfile intacto, hashes 4/4, rebase sin conflictos, push y divergencia 0/0. Configuración y conectividad verificadas; ejecución real de pruebas, aislamiento efectivo y gestión automática del servidor pendientes de PT0.5.6.6/.7. No acredita aceptación visual ni WCAG. Siguiente sincronización documental antes de iniciar PT0.5.6.6.


### PT0.5.6.6 — Secuencia aprobada (2026-12-06)

Dirección aprueba siete pasos: 1) inventario funcional de Home existente; 2) especificación de pruebas y criterios de aceptación; 3) autorización y persistencia documental; 4) implementación Playwright; 5) ejecución matriz nueve proyectos; 6) evaluación, resolución de incidencias y regresión; 7) consolidación técnica y documental. Preservar diseño y comportamiento aprobados; no exigir destinos aún no implementados ni introducir funcionalidades artificiales. Distinguir desarrollo y producción. Aprobación de planificación, no de implementación. Paso 1 en curso; 0/7 cerrados.


### PT0.5.6.6 — Aprobación de especificación y cierre pasos 2–3 (2026-12-06)

Dirección aprueba 41 controles F01–F41, siete ámbitos, cinco archivos E2E, siete anchuras complementarias y criterios de superación; especificación íntegra en TGCV_WEB_ACCEPTANCE_CRITERIA.md y organización técnica en TGCV_WEB_TECHNICAL_BASELINE.md. Pasos 1–3 cerrados 3/7 (42,9 %) tras persistencia; PT0.5.6 5/8, PT0.5 5/8. Siguiente paso 4: sincronización documental y preparación de implementación, respetando autorización técnica y de commit/push. No se han ejecutado pruebas ni modificado código.


### PT0.5.6.6 — 5.3.2: corrección F38 aprobada (2026-12-06)

Dirección autoriza explícitamente la corrección exclusiva de F38 en web/tests/e2e/keyboard.spec.ts: registrar espera framenavigated del marco principal antes de Enter, esperar conjuntamente respuesta de navegación y evento, admitir explícitamente HTTP 200/304, esperar load y mantener URL raíz y main visible. Preservar recorrido Tab, foco, href, nueve enlaces y nueve proyectos. Sin excepciones por motor, desactivación caché, cambios Home, otros controles, configuración o dependencias. Acceptance Criteria blob fab095f9322e8160bae9deab07705c11fed7a93d contrastado; requisito F38 no cambia, F01 mantiene 200. Validación estática, F38 9/9 y matriz completa 330 PASS/39 skip/0 FAIL pendientes. 5.3.2 cerrado, 2/7 del control 5.3; siguiente 5.3.3 implementación local controlada. Sin autorización de commit/push técnico.


### PT0.5.6.6 — 5.3.4: aislamiento de artefactos Playwright autorizado (2026-12-06)

Verificación estática comunicada: V01–V08 completados, Astro Check 33 archivos, 0 errores, 0 warnings, 183 hints; ESLint y Prettier PASS; F38 descubierto 9/9, matriz 369 (330 aplicables previstas, 39 exclusiones), manifiesto original verificado. Muestra diagnóstica confirma análisis de playwright-report/trace/sw.bundle.js y uiMode.DuLwZHRf.js; atribución de los 183 hints aún pendiente de comprobación completa. Dirección autoriza modificar exclusivamente web/tsconfig.json además de F38: añadir playwright-report y test-results a exclude, preservando dist, include y strict. No suprimir diagnósticos fuente ni borrar evidencias. Validar con informes presentes, comprobar integridad y descubrimiento. 5.3.4 permanece abierto hasta verificar resultado; 5.3 sigue 3/7. Sin autorización de commit/push técnico.

### PT0.5.6.6 — Paso 7: consolidación técnica y acta documental (2026-12-06)

PT0.5.6.6 — Consolidación técnica y cierre documental (2026-12-06): PASS funcional acotado Home; pasos 1–6 cerrados, 7.1–7.6 PASS; 7.7 persistencia documental en curso, sincronización local final pendiente. Commit técnico a4c4f76f85352c74696b981a133e9591d073ce27, rama strategy/tgcv-web-master, base 22a5de14be6f4a65fa4d8000e2c2af3bfa0115a3. 41 controles, 330 PASS/39 exclusiones autorizadas/0 FAIL, 9 proyectos, validate 5/5, tres incidencias resueltas o mitigadas. 7.1–7.2: 66 commits incorporados por fast-forward, diferencia neta seis documentos, 402 inserciones/2 eliminaciones, huellas técnicas intactas. 7.3: cinco manifiestos 61/61, selector corregido a SHA256SUMS; sin anclaje externo. 7.4: staging 8/8, cinco altas y una modificación, SHA256 6/6. Dirección aprobó expresamente secuencia y commit/push; 7.5: 8/8, push ordinario, 896 inserciones/1 eliminación, árbol limpio y divergencia 0/0 según salida local. 7.6: comparación directa GitHub un commit y seis archivos, igualdad rama/commit y SHA256 recalculado 6/6. Sin nuevas pruebas, merge a main ni despliegue. Tras sincronización final conforme: PT0.5.6.6 7/7 (100 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente actividad prevista: accesibilidad automatizada (.7), previa confirmación de planificación y autorización; aislamiento a11y empírico pendiente. No conformidad WCAG ni aceptación visual.

### PT0.5.6.7 — Inventario y especificación aprobados (2026-12-07)

PT0.5.6.7 — Inventario y especificación aprobados expresamente por dirección (2026-12-07); pasos 1–2 cerrados metodológicamente (5/5 y 6/6), paso 3 persistencia documental en curso hasta verificación 6/6. PT0.5.6.7 2/7 (28,6 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). PT0.5.6.6 permanece cerrado. No autorización de implementación, ejecución, instalación, commit técnico, merge a main ni publicación. Siguiente: verificar persistencia y solicitar autorización técnica para paso 4.

Decisión PT0.5.6.7-SPEC-001 (identificador documental): dirección responde «Sí» a solicitud expresa de aprobación de inventario, especificación 2.1–2.6 y consolidación de seis maestros en strategy/tgcv-web-master. Incluye matriz 10 controles/72 casos/48 análisis axe/8 manuales, 22 criterios, 15 evidencias y precisiones R01–R05 (guardar antes de aserciones, ampliación real, revisión perceptiva, pendientes no PASS, huellas código sin commit). Autoriza exclusivamente escritura documental y verificación; no implementación ni ejecución. Preservar Home, E2E, dependencias, configuración y validate; cambios técnicos, instalaciones, commit/push técnico requieren autorización expresa. No main ni publicación. Referencias normativas: WCAG 2.2 y Understanding, WAI-ARIA; fuentes técnicas axe-core y axe-core-npm; catálogo instalado pendiente. PT0.5.6.6 cierre definitivo acreditado por dirección D01–D06 y acta vigente en Progress; no reabrir.

### PT0.5.6.7 — Implementación auditada y consolidación 4.7.3 (2026-12-07)

PT0.5.6.7 — Paso 4: implementación autorizada y auditada (2026-12-07), 4.7.2 cerrado, 4.7.3 consolidación documental en curso; pendiente 4.7.4 verificación y cierre. Paso 4 6/7; 4.7 2/4; PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Base local y remota comprobada antes de consolidar: 1a75c578ce798894cd099b0b872e40782d7f5e5e. Dos suites nuevas sin commit, validación estática PASS, descubrimiento 467/467, siete manifiestos 38/38 según salidas locales de dirección. Paso 5 requiere autorización expresa y preflight/sincronización preservando las dos altas. Sin ejecución de pruebas de accesibilidad, instalación, commit técnico, merge a main, publicación, conformidad WCAG ni aceptación visual.

PT0.5.6.7-IMPL-001 (identificador documental asignado): dirección autorizó expresamente paso 4 y posteriormente R01–R03 exclusivamente en home.accessibility.spec.ts. Sin autorización de ejecución de matriz, instalación, cambios Home/E2E/infraestructura ni commit/push técnico. Incidencia Q03: error sintáctico del script Node inicial, no modificó fuente; integridad original comprobada, sustitución por script Python con copia original y diff preservados; Q01–Q07 PASS. R01 inventario foco; R02 geometría textual ampliada; R03 reutilización para espaciado. A06/A08/A10 preservados según salida del mecanismo. T01–T07 y U01–U08 PASS. No alterar criterios aprobados; revisión perceptiva y ejecución pendientes. Consolidación documental autorizada por continuación expresa.

### PT0.5.6.7 — Acta de cierre del paso 4 (4.7.4)

PT0.5.6.7 — Paso 4 CERRADO (2026-12-07): implementación autorizada, validación estática y descubrimiento PASS, 4.7 cerrado 4/4; paso 4 7/7; PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Consolidación 4.7.3 verificada 6/6; comparación directa GitHub 1a75c578ce798894cd099b0b872e40782d7f5e5e..f63c17c4eef7d5976624074441a765efc2dc6458: seis commits, seis maestros exclusivamente, 52 inserciones/4 eliminaciones. Dos altas a11y locales sin commit; 467 casos descubiertos, siete manifiestos/38 entradas según auditoría local comunicada. Siguiente paso 5, pendiente autorización expresa: sincronización segura de documentación preservando altas y huellas, preflight PF01–PF10, piloto A01 Chromium escritorio y evaluación antes de matriz completa. No ejecución de pruebas de accesibilidad todavía, instalación, commit/push técnico, merge a main, publicación, conformidad WCAG ni aceptación visual. La sincronización local del acta de cierre queda pendiente del preflight siguiente.

### PT0.5.6.7 — Autorización del paso 5 (2026-12-07)

PT0.5.6.7-EXEC-001: dirección responde «Sí» a la solicitud expresa de inicio del paso 5, sincronización local, preflight y ejecución controlada, con evaluación obligatoria del piloto A01 Chromium escritorio antes de matriz completa. Preservar altas a11y y huellas, evidencias originales, ejecución serial, cero retries y aislamiento. No autoriza modificaciones técnicas, instalaciones, commit/push técnico, merge a main ni publicación. Paso 4 cerrado; paso 5 autorizado, ejecución pendiente. STOP ante discrepancias de preflight o piloto que requieran resolución.

### PT0.5.6.7 — Resolución autorizada de incidencia de arranque (2026-12-07)

PT0.5.6.7-EXEC-002: dirección responde «Sí» a la propuesta expresa de ampliar exclusivamente webServer.timeout de 120_000 a 300_000 ms en web/playwright.config.ts, actualizar su huella, persistir incidencia y repetir piloto A01 chromium-desktop con evidencias independientes. Mantener timeout individual 30 s, un worker, cero retries, aislamiento, Home, suites y dependencias. Sin autorización de commit/push técnico, matriz completa, main ni publicación. Paso 5: 5.1–5.2 cerrados (2/7); 5.3 bloqueado hasta corrección y nuevo piloto; 5.4 evaluación obligatoria. INC-T-PT0.5.6.7-001: piloto original timeout webServer 120 s, cero casos/adjuntos, código 1; build independiente 80 s PASS, Preview independiente HTTP 200 a 66 s, suma estimada 146 s (no medición integrada); causa subyacente WSL/9p no demostrada. Límite 300 s pendiente validación integrada. Evidencias locales comunicadas por dirección: preflight/execution-DmUfoP2y (4 entradas, SHA256SUMS 06ae47ec222bbdb1fee2dc0143b80042d8cae032c7c269ed208475d6caa8b37d); pilot/A01-chromium-desktop-YmfupJW0 (11, 50f8cd5d41f7a14c27b0d1c8a0a3a548dca3f263ebd359a6a4de03b18cc69986); incidents/webserver-timeout-cyPoP5YD (6, 587dbe188a5ea46a136d2d7dbcdbe3be408fa3be926d299ff78c701317d98c8a); incidents/preview-latency-5UWz6LBX (6, ffe6650187b662ff1ca22f31acc734416dc8b285fff4daed9386a52117e71b77). Acumulado 11 manifiestos/65 entradas; ocho huellas fuente preservadas. Base técnica 8e2fec014bead96d62746abc457c66f1153a6a1d. Sin aceptación de accesibilidad.

### PT0.5.6.7 — Evaluación del piloto y resolución técnica (2026-12-07)

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Piloto A01 chromium-desktop intento 2 PASS, arranque integrado 142,4 s, HTTP 200, caso 3,578 s, total 156 s, exit 0, cero retries, dos análisis axe 4.14.1. Timeout 120 s insuficiente, 300 s validado; causa subyacente no demostrada. E01–E08 PASS tras corregir aserción de unicidad y verificar independientemente E07 (6/6). 64 reglas normativas únicas/65 entradas (22 passes, 0 violations, 1 incomplete, 42 inapplicable), 27 buenas prácticas (14/0/0/13); 91/91 habilitadas, cero solapamiento o inesperadas; nueve ausentes deshabilitadas por defecto (seis normativas, tres buenas prácticas). aria-prohibited-attr aparece en dos categorías; conservar categorías y contar IDs únicos. HA01 .header__languages y HA02 span[lang="en"] INC-P, revisión normativa pendiente paso 6; no modificar Home antes de autorización. Evidencia local comunicada por dirección, no acceso directo a bytes. 14 manifiestos/95 entradas acumuladas, no auditoría conjunta final.

EXEC-001 y EXEC-002 ejecutadas dentro de alcance; resolución técnica acreditada. No se registra autorización nueva de matriz. Cierre formal condicionado a relectura de seis maestros.

Cierre formal 5.4 e INC-T-PT0.5.6.7-001: seis maestros escritos y releídos exactamente 6/6, referencia a7cbf4493d63364f2147d695a1ec56da39999675. Siguiente 5.5 pendiente autorización expresa. HA01/HA02 INC-P y aceptación final pendientes.

### PT0.5.6.7 — Autorización de matriz completa (2026-12-07)

PT0.5.6.7-EXEC-003: dirección responde «Sí» a la solicitud expresa de ejecución de matriz completa. Autoriza sincronización documental segura, preflight de 12 huellas vigentes, descubrimiento y ejecución de 90 casos (72 aplicables, 18 exclusiones previstas; 48 análisis axe), conservación de resultados incluidos fallidos y auditoría de cobertura, exclusiones, aislamiento e integridad. Mantener ejecución serial, un worker, cero retries, webServer.timeout 300 s, timeout individual 30 s, puerto 4322 y evidencias independientes. 5.4 e INC-T-PT0.5.6.7-001 cerrados; 5.5 autorizado, ejecución pendiente. Base documental 18660a5075dfd6fd369e24c0ede0e28c8d46f8c9; base local previa 8bf877393a411c8a2e77109cca88c6b6c1cb93d4. Preservar modificación autorizada de playwright.config.ts y dos altas a11y sin seguimiento. HA01/HA02 INC-P pendientes paso 6. STOP ante discrepancias de preflight. No autoriza cambios en Home, suites, configuración o dependencias, instalaciones, commit/push técnico, main ni publicación. No aceptación WCAG.

### PT0.5.6.7 — Matriz completa y auditoría (2026-12-07)

EXEC-003 ejecutada. 5.5 y 5.6 cerrados localmente: 90/90 casos reconciliados, 72 aplicables, 18 exclusiones justificadas, 52 PASS, 20 FAIL, 48/48 análisis axe preservados (24 normativos y 24 buenas prácticas), cero violations, 24 incomplete normativos de aria-prohibited-attr (HA01/HA02), cero retries/flaky/errores globales. A05 9 FAIL, A07 9 FAIL, A08 2 FAIL (Firefox y WebKit móvil). I01 foco/obstrucción 6, I02 recorrido Firefox 3, I03 posible recorte 10, I04 decodificación imagen Firefox 1; causas pendientes, no equivalen a infracciones confirmadas. HA01/HA02 INC-P. A08 Firefox móvil sin JSON específico por fallo previo; 20/20 capturas, trazas y contextos. Auditoría local comunicada por dirección: 20 manifiestos/313 entradas (19/308 auditados conjuntamente y cinco nuevas verificadas), 12/12 huellas antes/después, puerto 4322 libre. Base local 95489d44021dad1d6b7212dd45bcc78705e8aed1, rama strategy/tgcv-web-master, configuración autorizada modificada y dos altas a11y sin seguimiento. 5.7 pendiente de verificación documental 6/6; paso 5 6/7 hasta entonces. Paso 6: diagnóstico, clasificación, revisión manual, autorización expresa de correcciones y regresión; aceptación técnica y accesibilidad pendientes. Sin autorización de cambios técnicos, instalaciones, commit/push técnico, main ni publicación. No conformidad WCAG declarada. Evidencias locales no accesibles directamente desde GitHub.

EXEC-003 consumida dentro de alcance; no concede autorización de corrección ni de nueva ejecución. I01–I04 son agrupaciones provisionales, no clasificación normativa definitiva. Mantener INC-P HA01/HA02.

### PT0.5.6.7 — Cierre formal del paso 5 (5.7)

Paso 5 CERRADO (2026-12-07), ejecución y preservación, no aceptación: seis maestros escritos y releídos exactamente 6/6; comparación GitHub 95489d44021dad1d6b7212dd45bcc78705e8aed1..d105b0b8322760ad57e8cc33473373301e849161, seis commits, exclusivamente seis maestros, 47 inserciones/0 eliminaciones. Paso 5 7/7; PT0.5.6.7 5/7 (71,4 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente paso 6: diagnóstico y clasificación de I01–I04 y HA01–HA12, revisión manual, propuesta y autorización expresa antes de correcciones o nuevas ejecuciones, regresión y evaluación; sincronización documental segura pendiente. Aceptación técnica y accesibilidad pendientes. No commit/push técnico, main ni publicación.

### PT0.5.6.7 — 6.1 diagnóstico y plan de resolución aprobado (2026-12-07)

Dirección aprueba expresamente («Sí») el plan de resolución y su persistencia documental; no autoriza modificaciones técnicas ni nuevas ejecuciones. Base documental c13d7592db29e568a550fa481c37a0f8053e8a6d. Secuencia vigente: 6.1 diagnóstico inicial; 6.2 especificación y autorización del instrumento; 6.3 corrección del instrumento y reevaluación de Home original; 6.4 evaluación manual M01–M08 y clasificación normativa; 6.5 especificación, autorización y corrección de producto; 6.6 matriz completa, regresión E2E y validate; 6.7 dictamen, auditoría y cierre. Separar cambios del instrumento y producto para conservar capacidad diagnóstica. I01 estabilización del foco INC-P (6 casos); I02 recorrido Firefox INC-P (3); I03a heurística de recorte e I03b desbordamiento real bajo simulación CSS INC-P (10 casos originales compartidos, no sumar dos veces); I04 decodificación Firefox móvil INC-T (1 caso sin medición A08); HA01/HA02 INC-P, restantes HA03–HA12 pendientes. Inspección estática local: medición inmediata tras Tab con scroll suave; blur no garantiza reinicio secuencial; parada por repetición; heurística scrollHeight/clientHeight no prueba recorte; A08 sin cobertura textual completa; Promise.all de decode interrumpe medición. Candidatos de producto: contracción de identidad, selector idioma, posicionamiento Aprende, adaptación de titulares, ARIA sobre genéricos e idioma mixto. Causas raíz y clasificación normativa pendientes; revisar contenedores compartidos y recursos efectivos. Mantener inventario, criterios, comportamiento natural, evidencias originales, sin excepciones por navegador ni supresión de errores. Sin cambios Home, suites, configuración, dependencias, instalaciones, commit/push técnico, main ni publicación sin autorización correspondiente. Sincronización local segura pendiente. 6.1 cierre condicionado a relectura documental 6/6; siguiente 6.2. Aceptación técnica y accesibilidad pendientes.

Cierre formal 6.1 (2026-12-07): diagnóstico inicial y plan aprobado CERRADOS 3/3; seis maestros escritos y releídos exactamente 6/6; comparación c13d7592db29e568a550fa481c37a0f8053e8a6d..3592b6251ebfe04524a7273506dd33a29f75f473: seis commits, seis maestros exclusivamente, 24 inserciones/0 eliminaciones. Paso 6 1/7 (14,3 %); PT0.5.6.7 5/7 (71,4 %); PT0.5.6 6/8 (75 %); PT0.5 5/8 (62,5 %). Siguiente 6.2 especificación del instrumento y solicitud de autorización expresa; no implementación ni ejecución autorizadas. Causas raíz, aceptación y revisión manual pendientes.

### PT0.5.6.7 — 6.2 especificación integrada del instrumento (2026-12-07)

Estado: propuesta técnica pendiente de autorización expresa; 6.2.1–6.2.5 especificados, 6.2.6 persistencia y revisión. Base a66e1ea7f44bacdd8787d75bb81476607461b996. No autoriza cambios ni ejecuciones. Alcance exclusivo de implementación: tests/a11y/home.accessibility.spec.ts (confirmar ruta efectiva en preflight); preservar configuración, suite axe, E2E, Home, recursos, dependencias y lockfile. Orden I04→I01→I02→I03. No excepciones por navegador, supresión de hallazgos, cambios de producto, instalación, commit/push técnico, main ni publicación.

**6.2.1 I01 A05:** tras Tab real registrar geometría inicial; observar elemento activo, scrollX/Y, rectángulo y scroll de antecesores mediante requestAnimationFrame; estabilidad continua 100 ms respecto al inicio de ventana, tolerancia acumulada 0,5 CSS px, máximo 1500 ms. No scrollIntoView, foco forzado ni desactivar smooth scroll. Medir identidad, focus-visible, indicador y estilos, intersección, recorte por antecesores, obstrucción, exposición parcial/total y estabilidad. Hit testing y geometría son candidatos, no prueba perceptual ni normativa definitiva; 2.4.11 AA exige no ocultación completa por contenido del autor. Timeout FOCUS_STABILITY_TIMEOUT o cambio inesperado de foco: conservar evidencia, resultado no satisfactorio sin atribución normativa automática. A05-focus.json conserva campos previos y añade initialGeometry, settledGeometry, stabilityDurationMs, stabilitySamples, stabilityStatus, scrollDisplacement, visibilityAssessment.

**6.2.2 I02 A05:** tres estados originales por proyecto (27 contextos nuevos independientes en nueve casos), conservar opciones efectivas de cada proyecto. Cargar Home, preparar estado, verificar, inventariar antes del recorrido elementos visibles/habilitados/no inert y elegibilidad secuencial, registrar identidad estable, nombre, tipo, ubicación, orden DOM, tabIndex y foco inicial. No asumir blur reinicia ni excluir elementos omitidos por Firefox. Tab real, estabilizar, registrar secuencia, repeticiones, body/salida del documento cuando observable, inesperados, cambios de estado; no terminar por primera repetición. Límite 3N+6 pulsaciones, ciclo sin progreso comprobable o presupuesto agotado; cobertura visitados esperados únicos/N=100% requerida, además evaluar orden, inesperados y posibles trampas (cobertura sola no basta). Registrar initialFocus, expectedInventory, focusSequence, visitedExpected, missingExpected, unexpectedVisited, repeatedElements, stateTransitions, coveragePercent, terminationReason, elapsedMs. No alterar preferencias de teclado del navegador.

**6.2.3 I03a/b A07/A08:** categorías no excluyentes G01 adaptación, G02 desbordamiento horizontal, G03 exceso interno sin recorte demostrado, G04 candidato recorte efectivo, G05 pérdida de contenido/funcionalidad. A07 capturar baseline, duplicar tamaños originales de texto sin acumulación por herencia, verificar tamaño efectivo tolerancia 0,1 CSS px, estabilizar, medir, conservar controles/estados, comparar y adjuntar antes de aserciones. Simulación CSS no sustituye ampliación real manual M08; desbordamiento por sí solo no prueba 1.4.4. A08 320 CSS px, tres móviles × tres estados, seis exclusiones intactas; incorporar medición textual además de interactiva. Función compartida: clientWidth/scrollWidth, rectángulos exteriores/internos, Range.getClientRects(), antecesores de recorte/scroll, overflow/white-space/text-overflow, disponibilidad funcional; tolerancia geométrica 1 CSS px, conservar valores brutos y candidatos originales. No equiparar scrollHeight>clientHeight con recorte ni suprimir desbordamientos. Revisar impacto A06/A09. JSON: baselineGeometry, evaluatedGeometry, effectiveTextSizes, horizontalOverflow, internalOverflowCandidates, clippingCandidates, textOutsideViewport, clippingAncestors, functionalityCandidates, manualReviewRequired; capturas representativas. Mantener criterio de reflujo 1.4.10, sin excepciones nuevas.

**6.2.4 I04:** sustituir Promise.all de decode por evaluación individual concurrente acotada (allSettled o equivalente con deadline), máximo 3000 ms por imagen elegible, cero retries. Registrar src/currentSrc, complete, naturalWidth/Height, loading/decoding, geometry, decodeStatus/error original, elapsedMs, eventos load/error/requestfailed disponibles. IMG01 cargada/decodificada, IMG02 lazy no activada pendiente, IMG03 carga correcta con error decode, IMG04 fallo carga, IMG05 timeout, IMG06 cambio recurso, IMG07 indeterminado. complete no prueba éxito. Fase A preparación natural de recursos activos/visibles; fase B verificación específica de pendientes por navegación natural en contexto diagnóstico independiente si necesario; no alterar posición inicial de A05 ni estados A07/A08, no considerar pendientes verificadas. Adjuntar image-readiness.json por control/proyecto/estado antes de interrumpir, preservar parcial, decisión explícita de fiabilidad. Cinco imágenes estáticamente identificadas (WebP Why y cuatro SVG Concepts), recurso causante desconocido. Verificar alcance settle A05–A10 y si A01–A04 comparten lógica. No ocultar fallos.

**6.2.5 protocolo:** propuesta timeout específico A05 300 s en prueba, tres presupuestos internos de 85 s y reserva común 45 s; general 30 s, servidor 300 s, un worker, cero retries, serial. Presupuestos deben permitir adjuntar evidencia antes de timeout, incluidos carga y cierre; parámetros estimados, no medidos. 6.3.1 sincronización segura/preflight; 6.3.2 implementación; 6.3.3 estática/integridad/descubrimiento; 6.3.4 verificaciones controladas; 6.3.5 piloto; 6.3.6 matriz completa; 6.3.7 auditoría/comparación/clasificación. STOP ante discrepancias de integridad/cobertura/instrumento; evaluar cada gate antes de continuar. VC01 foco estable visible; VC02 scroll activo; VC03 foco totalmente obstruido; VC04 recorrido completo con repeticiones; VC05 recorrido incompleto/trampa; VC06 exceso sin recorte; VC07 recorte efectivo; VC08 desbordamiento horizontal; VC09 imagen decodificada; VC10 lazy pendiente; VC11 fallo carga/decode; VC12 agotamiento temporal. Escenarios sintéticos independientes, no páginas de producto ni casos oficiales; comprobar resultados esperados positivos y negativos, preservar evidencia. Piloto A05 Chromium desktop, A05 Firefox mobile, A07 WebKit mobile, A08 Firefox mobile; aceptar calidad/completitud del instrumento, no exigir PASS de producto. Después 90 casos/72 aplicables/18 exclusiones/9 proyectos/48 axe; reconciliar 90/90 por identidad, estado, aplicabilidad, evidencias y mecanismo. PASS→FAIL investigar regresión; FAIL→PASS no demuestra falso positivo; cambios SKIP discrepancia no autorizada. Separar dictámenes metodológico, técnico y accesibilidad.

**Criterios CE (no sustituyen CT/CA):** CE01 nueve proyectos A05; CE02 tres estados; CE03 estabilidad verificable; CE04 timeout explícito; CE05 evidencia original; CE06 ocultación parcial/total; CE07 comportamiento natural; CE08 recorrido completo; CE09 comparación; CE10 integridad Home. CE11 independencia 27 estados; CE12 inventario previo; CE13 punto inicial registrado; CE14 Tab real; CE15 no parada prematura; CE16 cobertura completa exigida; CE17 ciclos/trampas; CE18 orden; CE19 nueve casos; CE20 sin excepciones. CE21 nueve A07; CE22 tres A08; CE23 seis exclusiones; CE24 ampliación efectiva; CE25 320 CSS px; CE26 texto/interactivos; CE27 distinguir desbordamiento/recorte; CE28 conservar hallazgos reales; CE29 pérdidas funcionales trazables; CE30 Home y A09 preservados. CE31 inventario imágenes; CE32 recurso inequívoco; CE33 error original; CE34 lazy/fallo; CE35 tiempo acotado; CE36 sin supresión; CE37 carga natural; CE38 evidencia previa a interrupción; CE39 controles dependientes; CE40 integridad recursos/Home. CE41 evidencia original íntegra; CE42 alcance autorizado; CE43 VC01–12; CE44 estática PASS; CE45 descubrimiento 467/467; CE46 matriz 90/90; CE47 48 axe; CE48 comparación individual; CE49 sin regresiones metodológicas pendientes; CE50 trazabilidad y limitaciones. CE16 exige detectar cobertura incompleta, no falsear PASS si producto falla; CE32 puede quedar pendiente si recurso original no reproducible, declarar limitación, no inventar causa. Criterios 0/50 verificados empíricamente.

**Evidencias:** preservar 20 manifiestos/313 entradas, run-01 original ancla 5009aa2cfd7830fb469f5dc1f519285e562363c2043ab3cbe2a5c0a088837343; nueva evidencia en incidents/instrument-correction-*, preflight/reevaluation-*, discovery/revised-instrument-*, pilot/revised-instrument-*, run-02, final-audit; SHA256SUMS y anclaje GitHub por unidad. Preflight verificar divergencia y fast-forward documental exclusivamente, tres cambios locales autorizados y 12 huellas originales antes de intervención; después registrar nueva huella de suite modificada y preservar restantes. No sobrescribir evidencias. 6.4 manual M01–M08 y HA01–HA12 pendientes; no conformidad WCAG ni aceptación técnica final. Parámetros, escenarios sintéticos y timeout son propuestas sujetas a aprobación. Paso 6 1/7, PT0.5.6.7 5/7, PT0.5.6 6/8, PT0.5 5/8. 6.2 cierre pendiente autorización y verificación documental.

### PT0.5.6.7 — EXEC-004 autorización expresa (2026-12-07)

Dirección responde «Sí» a la solicitud formal EXEC-004 y aprueba íntegramente la especificación 6.2 consolidada en be723eb47bd79cc24b01fc4563bd65e211584603. Autoriza 6.3.1–6.3.7 condicionados a gates: sincronización documental segura y preflight, correcciones I01–I04 exclusivamente en suite complementaria (confirmar ruta efectiva), timeout específico A05 300 s en prueba (85 s por estado, reserva 45 s), general 30 s y servidor 300 s intactos, un worker, cero retries, serial; validación estática e inventario 467/467, VC01–VC12 independientes, piloto cuatro casos, matriz 90/72/18 y 48 axe tras gates satisfactorios, preservación y auditoría comparativa CE01–CE50. Preservar 20 manifiestos/313 entradas, tres cambios locales autorizados y 12 huellas originales antes de intervención; registrar nueva huella de suite y preservar restantes después. STOP ante discrepancias de integridad, cobertura o instrumento. No autoriza cambios Home/recursos, suite axe, E2E, configuración general, dependencias, instalaciones, commit/push técnico, main ni publicación. No aceptación WCAG ni cierre técnico. 6.2 cierre condicionado a verificación documental 6/6; siguiente 6.3.1, sincronización y preflight pendientes.

Cierre formal 6.2 (2026-12-07): CERRADO 6/6, especificación y autorización EXEC-004 persistidas y releídas exactamente en seis maestros. Comparación GitHub a66e1ea7f44bacdd8787d75bb81476607461b996..3a25f7a186af99c91e2354b1b92398da1635cc71: 12 commits, exclusivamente seis maestros, 132 inserciones/0 eliminaciones. CE01–CE50 especificados, verificación empírica pendiente. Paso 6 2/7 (28,6 %), PT0.5.6.7 5/7 (71,4 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 6.3.1 sincronización documental segura y preflight, sin implementación antes de PASS. No aceptación técnica final ni WCAG.

### PT0.5.6.7 — 6.3.1 preflight de implementación (2026-12-07)

Evidencia local aportada por dirección: 6.3.1.1 03:23:14 divergencia 0/42, seis maestros 251 inserciones/0 eliminaciones (comparación GitHub 95489d44021dad1d6b7212dd45bcc78705e8aed1..9ad7580e0496184117f8b752b752a8fe5d1eabaa); 6.3.1.2 03:24:19–37 fast-forward PASS F01–F10, 0/0, 12/12 huellas antes/después, tres cambios preservados; 6.3.1.3 03:25:33–55 PF01–PF12 PASS, 20 manifiestos/313 entradas verificados contra registro, 12/12 huellas dos veces, Node22.23.5 npm10.9.9 Playwright1.65.2 axe4.14.1 Vitest5.1.2, tres ejecutables disponibles (no lanzados), configuración intacta, puerto4322 libre. Suite original tests/a11y/home.accessibility.spec.ts SHA256 3d2b9ad97a9b36f08ef3f2ebbda7a2c054c5556dbcc1732942fdcfa90a8a1db0; copia sellada. Nueva unidad preflight/reevaluation-iXTMweDx, 5 entradas, SHA256SUMS 8e9bfd013e61dcb74d20d89995017b900cb6056ba465476e4b9f71fe03cad627; acumulado 21/318. Resultados locales evaluados desde salida aportada, no acceso directo al equipo. 6.3.1 ejecución PASS 3/3; cierre documental condicionado a relectura 6/6. Siguiente 6.3.2 I04→I01→I02→I03 conforme EXEC-004; antes de editar comprobar nueva divergencia exclusivamente documental y preservar huellas. No pruebas ni cambios técnicos realizados en preflight; CE empíricos pendientes.


### PT0.5.6.7 — 6.3.2.1 implementación I04 (2026-12-07)

Implementación local completada; aceptación empírica pendiente. Consolidación integral K01–K10 PASS según salida aportada por dirección: tipos semánticos PASS, seis controles preservados, código exterior a diagnosePendingImages intacto en última intervención, 11/11 huellas protegidas, puerto 4322 libre. Suite tests/a11y/home.accessibility.spec.ts SHA256 a6e659364aca2ede48acd857d3b850c2d50eb16c12159e7752eb736ebe848427. Fase B: observaciones únicas, plazo objetivo 18 s, errores de cierre y red bloqueantes, evidencia parcial antes de cierre. No garantiza cancelación interna ni reproduce todos los estados DOM; atribución de red conservadora, transición explícita en B, causa original Firefox no demostrada. Intento interrumpido previo no sellado, conservar. No pruebas empíricas nuevas ni commit técnico.

Unidades nuevas bajo incidents/ (5 entradas cada una; anclas SHA256SUMS):
- instrument-correction-I04-aquhNLBV: 35aa1c24c41c0b9a87dce0df9ecedf71ecf6f83abdabe172e9e2c221d1a5304c
- instrument-correction-I04-integration-BWtX0R0b: 0cc3774556c140f92487f7470aa7988025f95482b60404fe46639914d2ef2a84
- instrument-correction-I04-phaseB-ZoK2lro6: 353ecd53c5959f99f89fe1ec6c03197e684767db40b817477640dd88701ebd58
- instrument-correction-I04-consolidated-CX1pcHSO: 96310a3449511411e2cd113490cc646b616923c31e3e00e6efd7913d2ff31f23

Acumulado registrado 25 manifiestos/338 entradas (no reverificación integral nueva). 6.3.2.1 implementación 3/3; 6.3.2 1/5; 6.3 1/7; paso 6 2/7; PT0.5.6.7 5/7; PT0.5.6 6/8; PT0.5 5/8. Siguiente: agrupar I01–I03 e integración conforme EXEC-004 y DEC-PT0-EFFICIENCY-001; validaciones posteriores con gates automáticos. No cierre técnico ni conformidad WCAG. Base local reportada dcccb49f7f6eded3ad53c9e00e77cc6f198cb351; sincronización documental segura pendiente antes de siguiente ejecución local.


## Anexo histórico — CI-003 y correcciones anteriores

No normativo; sustituido por DEC-PT0-CLOUD-003.

## PT0 · Estado CI-003 — 2026-12-08

Run [47951746360](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47951746360), intento 1, completed/failure; candidato 58ead5daa6d5d7592f3ff752dd7979ff3eb520e0, control b6571bef154f2648220867f3fc922cf4a7f29fdc. Inventario, provisión e instalación de tres motores superados. Preflight negativo; el colector devuelve código 1 ante controles no superados, no implica ausencia de evidencia. Artefacto agregado publicado. PT0 permanece abierto; no autoriza CI-004, Fase 1 ni publicación. Los resultados históricos anteriores no representan el estado vigente.

La autorización de 003 queda consumida por su ejecución. No constituye autorización de 004. PC01 — CERRADO en alcance de implementación y regresión simulada. Candidato de código 6d86d49eb39918f7acda9898ec8a306e2bd2408c; evidencia reproducible en web/pt0-validation, commit 3dd7098574b9a613c871ed4304d506284ce42407, archivos .github/validation/pc01-regression.py y pc01-regression-results.md. Identidad Git del módulo verificada, sintaxis Bash PASS, regresión Bash 9/9 (18 invocaciones), colector y validador 9/9 con interfaces simuladas, lógica aislada 27/27. Perfil temporal Chromium/AppArmor, sandbox conservado por diseño, preparación y limpieza integradas en G05/G09. Validación real del perfil y sandbox pendiente en runner autorizado; no constituye aceptación de PT0. PC02 — implementación y regresión simulada completadas: doble control button-name (detección deliberada y ausencia tras reparación), diagnóstico axe_control_false_positive integrado en colector y validador. Evidencia en web/pt0-validation, e67cbf99bac8d94fb317dd152e15351c001537ac, .github/validation/pc02-regression-results.md y dos bancos reproducibles. 5/5 instrumento y 27/27 agregación/esquema ejecutados con interfaces simuladas; ejecución independiente Node, comprobación DOM real y axe en tres motores pendientes. PC02 — CERRADO en alcance de implementación y regresión simulada. Comprobación final V8 de cuatro cuerpos JavaScript 4/4 PASS; reejecución de ambos bancos persistidos con interfaces simuladas 5/5 y 27/27 PASS. Evidencia final: ca605f52cc8594b84d65428f77a3bba4ff4429ab. No equivale a aceptación de PT0 ni a ejecución nativa Node. PC03 — CERRADO en alcance de implementación y regresión simulada. Diagnósticos por navegador y etapa mediante stageReasons, conservación de causas simultáneas y filtrado/validación por lista permitida y estado FAIL/BLOCKED. Código 60a04dbbe4306b646f9d3fed53f37c2524a9f8f5; banco 019f8182bc4ded627329b43bd721d8562d104edc; evidencia final 05d95ba18fea435c408d7f243f07f2e602573ec1 en web/pt0-validation. Regresiones simuladas 53/53 (PC01 agregación 9, PC02 32, PC03 12); banco PC03 recuperado y repetido 12/12. Node nativo, Bash PC01 y validación real de navegadores/AppArmor pendientes de comprobación; no constituye aceptación de PT0. Siguiente paso: revisión integral del candidato y preparación de solicitud CI-004. CI-004 requiere autorización separada. No relajar controles ni publicar logs brutos.




</details>


### PT0-TRANS-04B · B.2.6 — autorización (2026-12-10)
Dirección autoriza expresamente paquete integrado C01–C04 (ARQ01–03, SEG01–04, REG01–03), 60 minutos, tres ciclos técnicos, npm ci con dependencias declaradas, encargo Codex Cloud y persistencia documental. Ficha normativa del encargo [B.2.6](https://github.com/jcarmonabastida-pixel/TGCV/blob/08124a70f3f4c9a4dba2a1b9c06d25cedeaafb21/06_WEB/development/PT0-TRANS-04B-B.2.6.md), relectura exacta PASS. Siguiente: ejecución del encargo en Codex Cloud y revisión independiente; ejecución aún no acreditada. Sin commit/push del candidato, Actions, main, B.3 ni F1. Pendientes hospedados separados; transferencia binaria Exchange no acreditada.


### B.2.6 — resultado comunicado y autorización de transferencia (2026-12-10)
Codex comunica APTO PARA REVISIÓN INDEPENDIENTE local: recuperación B.1 sobre base exacta, 40 pruebas Python PASS (34 anteriores incluidas), J02 parada j02-platform, J04 importa 551 bytes J03, protección/sintaxis PASS, npm ci y npm run validate PASS (8 unitarias, build), manifiestos intactos. ARQ01–03 y SEG01–04 pendientes hospedados; SEG02 abierto: aislamiento namespace y denegación conexión no acreditan filtro seccomp apertura sockets IPv4/IPv6 de LINUX-002. Expediente /workspace/scratch/TGCV-B2-correcciones.yeOhlc/PT0-TRANS-04B-B2-correcciones-review.tar.gz, 25271 bytes, SHA-256 7c1510d1d9d0a283c381dc9fed39d7f564efdf0392e2cb3417127bacf34c2656. Transferencia inicialmente BLOCKED por prohibición de commits. Dirección autoriza expresamente excepción: un commit y push exclusivamente del expediente existente a TGCV-Exchange, ruta PT0/TRANS-04B/B.2.6/, verificación remota y recuperación independiente, persistencia documental. Sin modificar candidato, repetir pruebas, Actions, custodia permanente ni B.3/F1. Recepción y revisión pendientes; resultados aún comunicados, no verificados independientemente.


### B.2.6 — recepción independiente del expediente (2026-12-10)
TGCV-Exchange privado, commit fb8b774668b993ea1c022d813b1f2760ee665a4f, único archivo PT0/TRANS-04B/B.2.6/PT0-TRANS-04B-B2-correcciones-review.tar.gz. ChatGPT recuperó contenido GitHub base64, decodificó y calculó SHA-256 independientemente: 25271 bytes; 7c1510d1d9d0a283c381dc9fed39d7f564efdf0392e2cb3417127bacf34c2656, ambos PASS. Consulta de runs push del commit: 0. Recepción e integridad PASS; inspección interna tar.gz, manifiesto, diff y revisión técnica E01–E07 aún pendientes. SEG02 permanece abierto por diferencia seccomp IPv4/IPv6 frente a aislamiento namespace. No B.3/F1, Actions, custodia permanente, ni candidato publicado.


### B.2.7 — autorización de Dirección (2026-12-10)
Dirección autoriza CF01–CF04, 60 minutos, tres ciclos, npm ci si necesario, encargo Codex Cloud y persistencia/verificación documental. Ficha normativa [B.2.7](https://github.com/jcarmonabastida-pixel/TGCV/blob/55c777d32973902095025bd3dde7e0066c670b3b/06_WEB/development/PT0-TRANS-04B-B.2.7.md), relectura exacta PASS. Siguiente: ejecutar encargo Cloud; ejecución aún no acreditada. Transferencia Exchange requiere autorización específica; sin commit/push candidato, Actions, main, B.3/F1.


### B.2.7 BLOCKED — autorización de intercambio (2026-12-10)
Dirección autoriza exclusivamente un commit y push del expediente existente /workspace/work/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz (124130 bytes, SHA256 cec3584d7f86671f7fe45763690f175f524267ab3726f31dee536c87b36be646) a TGCV-Exchange privado, main, PT0/TRANS-04B/B.2.7/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz, conforme DEC-CLOUD-EXCHANGE-002. Verificar privacidad, política Actions deshabilitadas, único archivo, identidad remota y hash; preservar original hasta recepción independiente. Autorizadas recepción, revisión independiente documental y persistencia/verificación. No nuevas ejecuciones técnicas, cambios candidato, escrituras TGCV-Evidence, Actions, B.3/F1. Transferencia aún pendiente.


### B.2.7 BLOCKED — transferencia fallida por pérdida de acceso intersesión (2026-12-10)
Codex Cloud reporta que el expediente original de 124130 bytes /workspace/work/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz no existe en el nuevo entorno y búsqueda por nombre/tamaño negativa. Sin commit ni push, sin recuperación remota, sin comparación SHA256 del original, sin expediente recibido; transferencia BLOCKED, no declarar evidencia perdida definitivamente ni inventar un reemplazo idéntico. GitHub get_repo confirma TGCV-Exchange privado, main predeterminada y permiso admin de conexión; consulta actions/runs total_count=0; comprobación de Actions deshabilitadas NO acreditada: endpoint de configuración no accesible por herramienta (rechazo de URL), Codex informó HTTP 403. Siguiente autorizado: explorar recuperación en sesión original/artefactos ya custodiados y verificar configuración administrativamente; no regenerar y atribuir identidad al archivo ausente. No reejecución técnica, candidato, Actions, B.3/F1. Autorización de transferencia original permanece sin consumir, condicionada a localizar y verificar bytes idénticos.


### B.2.7 — confirmación administrativa y referencia de tarea (2026-12-10)
Dirección confirma expresamente Actions Disabled en TGCV-Exchange. Confirmación administrativa, no lectura API. Dirección facilita enlace de tarea original https://chatgpt.com/local/6b1a0ad5-cd3c-83eb-9d3b-9d3bf4c7907d; acceso a filesystem original no acreditado. Pendiente único de transferencia: localizar original y verificar tamaño 124130 y SHA256 cec3584d7f86671f7fe45763690f175f524267ab3726f31dee536c87b36be646. Autorización previa vigente; no regeneración ni ejecución técnica autorizada.


### B.2.7 — recepción independiente del expediente y regla de intercambio (2026-12-10)
Transferencia TGCV-Exchange `main` confirmada por commit dc855f336ea9ba4787599238fb733fd949185507: único archivo `PT0/TRANS-04B/B.2.7/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz`, commit examinado. Recepción independiente desde commit exacto: 124130 bytes, SHA256 cec3584d7f86671f7fe45763690f175f524267ab3726f31dee536c87b36be646 PASS; identidad con hash reportado, igualdad byte-a-byte con original acreditada por Codex, no independiente desde Cloud original. GitHub get_repo Exchange private/main; runs asociados commit push [] y confirmación administrativa de Dirección 'Actions Disabled' ya registrada. AGENTS.md actualizado commit 97c0e2ecac67600fcfb46afa28d7306e50e42647 y web/AGENTS.md commit 712084cb99d408912a873190f274094931c828c0: reutilizar confirmación administrativa vigente; HTTP403 no es bloqueo automático; exigir siempre autorización específica de cada push, integridad, privacidad y ausencia de evidencia contradictoria. Ambas relecturas exactas PASS, resto intacto. Anteriores estados BLOCKED de transferencia históricos, superados por commit recibido; B.2.7 sigue BLOCKED para CF01–CF04, B.2/B.3/F1 sin cierre o inicio. Revisión interna del TAR pendiente; no aceptar CF01–CF04 ni acreditar entorno hospedado.


### B.2.7-A — autorización expresa (2026-12-10)
Dirección autoriza implementación CF01–CF04 desacoplada de acreditación hospedada, límites originales, npm ci si necesario, encargo Cloud, transferencia en misma sesión y persistencia documental. Ficha normativa 06_WEB/development/PT0-TRANS-04B-B.2.7-A.md fijada en 26629de52987008c8244f1090ded2be346b55f48, relectura exacta PASS. Excepción única commit/push expediente Exchange privado main en ruta especificada, no candidato. Siguiente ejecución Cloud y revisión independiente B.2.7-B; ejecución aún no acreditada. B.3, Actions y F1 no autorizadas.


### Reconciliación de especificaciones Learning (2026-12-10)
Fuente canónica verificada en strategy/transformational-value-learning:05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md, v1.0, blob d18ee0c0656384b95037763bc2868bbdbcba603f. TV-CE-001–003 especificados; catálogo global, aprobación integral e implementación pendientes. Reconciliados ambos AGENTS, Master Plan, Authorized Source Map, Initial Prompt, Workflow, Acceptance Criteria, Technical Baseline y Local Sources Configuration Guide; Source Inventory y Work Packages ya contienen referencia y estado parcial; Evidence Artifact Register sin impacto directo. SP2 autoridad editorial, SP4 implementación; fijar revisión autorizada por paquete. Sin cambios editoriales, técnicos ni autorización de implementación o publicación. B.2.7-A no alterado.


### B.3.1-R02 — recepción, dictamen independiente y límites (2026-12-10)
Dirección había autorizado R02 en ficha `06_WEB/development/work-packages/PT0/PT0-TRANS-04B-B.3.1-R02.md`, commit `cb7d37ecd2201794ee54c04eae784dc532c051f7`: scope workflow, plantilla, observador, integrador y pruebas; transferencia única a Exchange, sin publicación técnica ni Actions. Codex entregó y custodió expediente en TGCV-Exchange commit `a347998f5c5c5e56720bd6c22714e93347a08343`, archivo 35687 B SHA256 `d425b56d4df10ee7665cd1b70517171a1d9eff19826c51116972f073ca78f622`, parche 28324 B SHA256 `7c50eb3a92cadb2348d46c99e9230ede353244973658ff0e5a24101fde4d47a2`, manifiesto 1161 B SHA256 `4e5e9cc03979563a87e47abc7c4e6c0e4a4f88eca991bdcae2f920dfb1899c72`, árbol candidato `22b5801281d044d950c411e1b7fd43c3cea52500`, base técnica `2406d8eb3d28f84920f1e79804c076cbfb89586c`. Integridad y alcance estático revisados independientemente en `06_WEB/development/work-packages/PT0/PT0-TRANS-04B-B.3.1-R02-INDEPENDENT-REVIEW.md` commit `804b95457b5c9c1a379deb2cf8200da399295c3e`. **Dictamen técnico de revisión: APTO CONDICIONADO únicamente para preparar la siguiente puerta; STOP para publicar, activar, ejecutar Actions o aceptar confinamiento.** Los PASS locales son de Cloud y no se reejecutaron independientemente; B12 y tres diagnósticos auxiliares permanecen ERROR preexistente. Falta J02→J03 Ubuntu hosted y CF01 efectivo. La preparación de la autorización técnica futura no concede por sí misma esa autorización. No modificar main, B.3.2, F1 ni cerrar B.2/B.3.

### Criterio administrativo y autorización P01-R01 (2026-12-10)
Dirección confirma que bloqueos administrativos no deben bloquear indefinidamente el proyecto. Evaluar controles alternativos, distinguir falta de visibilidad de ausencia de riesgo y someter riesgo residual a decisión explícita. Autoriza diagnóstico P01-R01 según ficha, no publicación, cambios de permisos ni Actions.

### P01-R01 — dictamen condicionado (2026-12-10)
Ficha dc6ab52c3998d1eb6c1dd2ba5326c68ccc655a7b. Comparativa Cloud sin nuevas regresiones observadas: B12 ERROR 50/51, Linux 11/11, diagnósticos 20/23. Plataforma falla en worktree enlazado por .git/HEAD, pasa en checkout independiente; fuente comprobada independientemente, pruebas no reejecutadas. Auditoría Cloud 0/13 push aplicables, cobertura externa parcial HTTP403/404. Pendiente aceptación expresa de excepción B12 limitada al workflow y árbol R02 y riesgo externo residual con vigilancia. Sin publicación ni Actions; hosted NOT RUN.

### P01-R02 autorizado (2026-12-10)
Dirección aprueba E01 B12 ERROR limitado al workflow Linux y árbol exacto R02, E02 riesgo administrativo residual limitado a único push con vigilancia inmediata/+5/+15/+30 min. Autoriza publicación condicionada según ficha 0bd4cde245676b420eeaa229773abfd3b8e4eb2f. Sin main ni despacho manual Actions; hosted NOT RUN. Pendiente ejecución Cloud.

### P01-R02 — publicación técnica completada (2026-12-10)
Commit técnico 1c05cc9ac2b652119d93e65b57804535aa20d22e, padre 2406d8eb3d28f84920f1e79804c076cbfb89586c, árbol 22b5801281d044d950c411e1b7fd43c3cea52500, cinco rutas/blobs verificados independientemente, main inalterado. Codex completó cuatro puntos vigilancia inicial/+5/+15/+30 sin incidencias visibles; verificación independiente push runs0, checks0. Excepción E01 B12 ERROR y tres auxiliares históricos abiertos, E02 incertidumbre externa residual documentada. Ficha de resultado commit fb7a8df8f0c4a6045bf858fc2f182518837b2a15. P01-R02 APTO publicación; hosted NOT RUN, no cierre B.3.1/B.3.


## B.3.1-R02-H01 — autorización expresa (2026-12-10)
Dirección autoriza un único despacho correction sobre 1c05cc9ac2b652119d93e65b57804535aa20d22e, según ficha H01, Ubuntu 24.04, máximo integral 30 minutos, vigilancia y capacidad de cancelación obligatorias, sin reintentos, cambios técnicos, main, B.3.2 ni F1. Sustituye estado previo propuesto de H01. Pendiente ejecución y revisión independiente.

### H01 — FAIL observado en J02 (2026-12-10)
Run 48592418709 J01 success, J02 failure j02-external-observation, J03/J04 skipped. AppArmor profile provenance/load global PASS; confinement efectivo y seccomp/D03–D08 NOT ACCREDITED. Revisión independiente del código revela supresión de stderr del observador por require del supervisor, sin causa material determinada. Evidencia del ZIP original J01 y logs J01/J02 custodiados en TGCV-Evidence commit 30531e3812b65494a2bf21c51c7dfad98f926051; TAR temporal Codex no recuperado. Ficha H01 resultado 89d01577196d302e925027b20d7613f937f8bd57. No más lanzamientos integrales sin captura causal y comprobaciones previas específicas; B.3 abierto.

### Recuperación integrada posterior a H01 (2026-12-10)
Propuesta B.3.1-R02-RECOVERY-01, ficha commit 14b06aee06754bb08dde2721250568e452f636fa: eliminar fallos opacos del observador, pruebas positivas/negativas y diagnóstico causal, corrección sin rebajar aislamiento, una publicación y hasta dos hosted controlados solo con nueva autorización expresa. Prioridad: funcionamiento end-to-end y evidencias duraderas; no fragmentar en sucesivos diagnósticos sin trazas. Estado propuesta, aún no autorizada. H01 FAIL y B.3 abierto.


### RECOVERY-01 — autorización expresa (2026-12-10)
Dirección aprueba el paquete integrado: implementación y validación Cloud hasta 90 minutos y dos ciclos, publicación técnica condicionada y hasta dos despachos hospedados de máximo 30 minutos cada uno, segundo únicamente tras causa acreditada y reparación validada. Mantener todos los controles, vigilancia, custodia y límites de la ficha. No main, B.3.2, F1 ni TinyFish. E01/E02 anteriores no se amplían automáticamente; nuevas excepciones de seguridad o preservación fuera del alcance requieren decisión expresa. Estado AUTORIZADO, pendiente ejecución. No fragmentar en autorizaciones menores dentro del perímetro.

### RECOVERY-01 — rectificación de STOP y alcance E01-R/E02-R (2026-12-10)
Dirección aclaró que la elección STOP fue accidental. Sigue autorizado RECOVERY-01. Candidato Cloud no publicado árbol 0b7174e9cee5d7ac8c66c65119ecf89bb537cbd5, tres rutas; B12 ERROR histórico bajo excepción limitada si árbol y workflow iguales a H01. Aceptación administrativa residual limitada a un push vigilado; TGCV-Evidence privado, workflows0, runs0 observados, Actions deshabilitado **NO VERIFICABLE** (HTTP403/configuración no accesible), no afirmar lo contrario. Confirmar controles antes de publicar, STOP solo ante automatismo concreto incompatible. Ficha resolución 4ec5a9f0552dc1f667f4ad602abc705fe6ee2f14; no commit técnico ni hosted en este paso.

### RECOVERY-01 — aplicación acotada de E01-R/E02-R (2026-12-10)

Las excepciones se aplicaron únicamente al árbol `0b7174e9cee5d7ac8c66c65119ecf89bb537cbd5` y al push técnico `3f8ccb18defb0b73f57328f42f8c64e54cc290ff`. B12 sigue siendo ERROR. El run `48601114580` falló en J02 en la comprobación del entorno. El nuevo árbol local `1028bf252dd89456dfa97ed5a155826dc8078ebb` queda fuera de ambas excepciones. Segundo despacho no realizado. TGCV-Evidence sin workflows en el árbol y sin runs visibles, configuración Actions no verificada.

### RECOVERY-01: revisión independiente de 48601114580 (2026-12-10)
Run GitHub completed/failure: J01 success, J02 fail credential-environment (114ms, rc1), J03/J04 omitidos. Publicado árbol 0b7174e9cee5d7ac8c66c65119ecf89bb537cbd5 con tres rutas, main intacto. Inspeccionado parche custodiado de nuevo árbol 1028bf252dd89456dfa97ed5a155826dc8078ebb: valores exactos LC_ALL=C, PATH=/usr/bin:/bin, PWD=/, rechazos negativos, nuevo contrato job; suite focal 16/16 según log. Causa PWD es plausible sin env real capturado. Segundo despacho aún STOP por falta de E01-R2/E02-R2 explícitas para este árbol; primer despacho consumido. Ficha independiente 4c67f3746affa2165de0fb77ad076128323484d8.


### Autorización expresa E01-R2 y E02-R2 — 2026-12-10
Dirección aprueba ambas excepciones exclusivamente para el árbol `1028bf252dd89456dfa97ed5a155826dc8078ebb`, base técnica `3f8ccb18defb0b73f57328f42f8c64e54cc290ff`. E01-R2 conserva B12 ERROR histórico condicionado a workflow idéntico a H01. E02-R2 acepta visibilidad administrativa residual exclusivamente para un push fast-forward vigilado, sin automatismo concreto incompatible. Autorizada continuación RECOVERY-01 bajo límites existentes: reconstrucción exacta desde custodia, comprobaciones previas, publicación condicionada y segundo y último despacho correction de máximo 30 minutos, vigilancia, custodia durable y dictamen causal. Sin tercer despacho, nuevos ciclos fuera del presupuesto, cambios main, B.3.2, F1 ni relajación de seguridad. Estado AUTORIZADO, pendiente ejecución.

### RECOVERY-01 — aplicación acotada de E01-R2/E02-R2 (2026-12-10)

Excepciones aplicadas al único fast-forward técnico `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`, árbol `1028bf252dd89456dfa97ed5a155826dc8078ebb`, workflow H01 idéntico. B12 sigue ERROR. Último despacho `48603795806` PASS J01–J04, dos despachos acumulados y ninguno adicional. Evidencias releídas en TGCV-Evidence. La aceptación y el cierre de B.3 requieren revisión humana.

### RECOVERY-01 · recepción independiente de PASS hospedado (2026-12-10)
Verificados por consulta directa commit fc7e9a939fb3757e4ddf440aa79142f79e9cfd84 árbol 1028bf252dd89456dfa97ed5a155826dc8078ebb, tres rutas, workflow idéntico, main sin cambios; run 48603795806 completed/success, J01–J04 success y logs con validate/correct/integrate/revalidate PASS. Cuatro artefactos y SHA256 comparados con índice de custodia privada a97c016ecfde5875dd75317d005c3923890ed32b. Dictamen PASS recorrido hospedado; B12 ERROR histórico bajo E01-R2, 3 TypeError auxiliares y pruebas forzadas/negativas hospedadas sin completar; diario REVISIÓN HUMANA, B.3 no cerrado. Ficha independiente commit 59a1b6d022a48f45f48612ad4222f4726b833f6c.

### B.3 — plan de cierre aprobado y B.3.2 autorizado (2026-12-10)
Dirección aprueba plan B.3.1 acreditado → B.3.2 initial-pass (un despacho, 30 min, SHA fc7e9a939fb3757e4ddf440aa79142f79e9cfd84, sin cambios técnicos) → B.3.3 revisión residual CF03, B12/S01–S14 y tres errores auxiliares → B.4 aceptación formal. Ficha autorizada 522e06c40df9cf48593eeb46b833a2dbec4fc528. B.3.3 planificación aprobada, ejecución adicional requiere autorización específica. B.3.2 pendiente de ejecución.

### B.3.2 — acreditación de B11 y límites del resultado (2026-12-10)

[Dictamen y matriz](work-packages/PT0/PT0-TRANS-04B-B.3.2.md). Run 48607741068, intento 1. B11 acreditado sobre el candidato autorizado en Chromium, Firefox y WebKit. J02–J04 omitidos, sin propuesta, corrector ni integración. Escritura Git local limitada a la inicialización de la prueba con un fixture desechable. B02 limitado a procedencia e integridad de J01. B04 y B10 parciales. B12 ERROR histórico y CF03 sin ejercicio. Custodia permanente pendiente por alcance de transferencia y falta de acreditación de Actions deshabilitado en TGCV-Evidence. Se mantiene la revisión humana y se conserva la planificación autorizada de B.3.3 sin iniciarla.

### B.3.2 · revisión independiente del run 48607741068 (2026-12-10)
GitHub completed/success en 64s, J01 success (initial-pass) J02–J04 skipped, artefacto 16432489826 896B SHA256 ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69, caduca 2026-12-17T17:45:01Z. B11 PASS corroborado; B02 limitado, B04/B10 parciales, CF03 y B12 no ejercitados. Dos salvedades: Git local desechable de fixture (interpretación del cero Git aún sin decisión) y POST cancelación histórica 48603795806 rechazada HTTP 409, fuera del perímetro y sin efecto, no acredita cancelación real. Custodia permanente no realizada ni autorizada. Acción prioritaria: autorización delimitada o custodia alternativa, conservar evidencia, sin dar por acreditado Actions deshabilitado en Evidence. Referencia ficha 59ea7a48c3e6e8abb1c4e4d9ff79ca6202e282f0. B.3 revisión humana.


### Autorización expresa de Dirección — 2026-12-10
Autorizada custodia delimitada B.3.2 conforme a ficha 0c20a641f7fe2b44f46f5fe070a518eff0a6f3f7, manteniendo condiciones de seguridad y sin nuevos despachos. Depósito condicionado a verificación de política de destino; Actions NO VERIFICADA no equivale a deshabilitada. Sin cambios de permisos, código o main. Vencimiento artefacto 16432489826: 2026-12-17T17:45:01Z. Estado AUTORIZADO CONDICIONAL, pendiente depósito y relectura.


### Confirmación administrativa de Dirección — 2026-12-10
Dirección confirma expresamente haber comprobado en TGCV-Evidence > Settings > Actions > General que está seleccionada la opción Disable actions. Se satisface la condición administrativa de custodia mediante confirmación humana; no equivale a verificación independiente API, que sigue limitada. Puede continuar el encargo de custodia ya autorizado, sujeto al resto de controles de la ficha. Sin nuevos despachos ni cambios de permisos. Depósito pendiente de ejecución y relectura.

### Custodia B.3.2 · verificación parcial y depósito detenido — 2026-12-10

Dirección confirmó Actions deshabilitado en TGCV-Evidence. La autorización del depósito sigue sin consumir. Coinciden los SHA-256 del log J01 y de los tres JSON de origen. La descarga del ZIP original quedó bloqueada por HTTP 403 y la verificación de webhooks y reglas efectivas sigue limitada. Depósito y relectura pendientes. B.3 continúa en revisión humana. [Ficha de custodia](work-packages/PT0/PT0-TRANS-04B-B.3.2-EVIDENCE-CUSTODY.md).


### B.3.2 · Custodia permanente efectuada y comprobada independientemente (2026-12-10)
**PASS de custodia, sin nuevo despacho.** Se resolvió el HTTP 403 del canal usado por Codex mediante la operación específica de descarga de artefactos del conector de GitHub, que materializó el ZIP original `16432489826`. Comprobación local real del ZIP: 896 bytes, SHA256 `ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69` contra Actions, CRC ZIP PASS, exactamente un miembro `manifest.json` de 2238 bytes, SHA256 `b51630fe78119386a0e7508842e5dd411eb7ada090ddf3633b1079f5205a7be7`, JSON válido. Contenido confirma `initial-pass`, Chromium/Firefox/WebKit PASS y `REVISIÓN HUMANA`.
Depósito atómico autorizado en privado `jcarmonabastida-pixel/TGCV-Evidence`, rama `custody/pt0-recovery-01`, commit `bfbc834241fb0cab7d7e52dc216b76e4acf3d74c`, padre exacto `a97c016ecfde5875dd75317d005c3923890ed32b`, ruta `06_WEB/PT0/PT0-FEEDBACK-LINUX-002/B.3.2/run-48607741068/`. Siete entradas: ZIP original (incluye manifiesto dentro), log único job ejecutado J01, run.json, jobs.json, artifacts.json, SHA256SUMS, OBSERVACION.md. Relectura remota independiente 7/7 blobs SHA Git correctos, incluidos ZIP binario recuperado como base64; no se realizó segundo push, se modificó ningún workflow ni se lanzó Actions. Recuento de workflows en repositorio 0, runs 0 en observación posterior. No declarar que se ha comprobado el ZIP agregado de logs (anterior HTTP 403); el log individual de J01 sí quedó custodiado.
Seguridad administrativa: Dirección confirmó `Disable actions` en UI de TGCV-Evidence. La consulta de reglas por API devolvió HTTP 403 con mensaje `Upgrade to GitHub Pro or make this repository public to enable this feature`, indicador de indisponibilidad de la funcionalidad en repositorio privado, **no** prueba de reglas configuradas. Consulta de webhooks no soportada por el conector; la visibilidad de automatismos externos sigue incompleta, sin señal positiva de automatismo incompatible. Sin permisos ampliados, sin cambios de visibilidad, rama técnica ni main. El expediente privado protege los bytes originales frente a caducidad de Actions (2026-12-17T17:45:01Z). El cierre general de B.3 continúa en revisión humana por B.3.3/CF03, B12 y cuestiones históricas.
[Repositorio privado de evidencias](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/bfbc834241fb0cab7d7e52dc216b76e4acf3d74c/06_WEB/PT0/PT0-FEEDBACK-LINUX-002/B.3.2/run-48607741068)


### Autorización expresa de Dirección — 2026-12-10
Autorizada ejecución integrada B.3.3 conforme a ficha 3f1330c7dc85a1698c3d2fbfd4a4a5aac699d94a. Un ciclo Cloud máximo 60 minutos, base fc7e9a939fb3757e4ddf440aa79142f79e9cfd84, checkout independiente, pruebas existentes y harness temporal fuera del árbol versionado, cero cambios técnicos, push técnico, despachos hospedados o API corrector. Sin main, TinyFish, B.4 ni F1. Informe integrado y persistencia documental con relectura. Estado AUTORIZADO pendiente ejecución; cualquier ensayo hospedado o modificación técnica requiere autorización específica.


### B.3.3 · Dictamen y propuesta pendiente de Dirección (2026-12-10)

Se conserva la acreditación de los dos recorridos hospedados y el alcance exacto de E01-R2. B.3 continúa en revisión humana. El dictamen identifica como pendientes obligatorios CF03/B10 (vencimiento, cancelación activa y limpieza de descendientes hospedados) y B12 (preservación con el blob autorizado, con S01–S14 PASS local). Para la decisión integrada figuran un ensayo hospedado delimitado, la reconciliación estricta de B12 y la resolución documental de la escritura local de fixture y del POST histórico fuera de perímetro. Los tres TypeError conocidos de DIAG-002 se clasifican como mantenimiento separado. Esta entrada registra resultados y una propuesta, sin conceder una autorización de ejecución. [Ficha, matriz y condiciones](work-packages/PT0/PT0-TRANS-04B-B.3.3.md).

### B.3.3 · Revisión y propuesta única B.3-CLOSURE-01 (2026-12-10)
Releída directamente la ficha B.3.3 en commit a4db9278e321b2870d24be94c8f1118a989657e2. Candidato técnico fc7e9a939fb3757e4ddf440aa79142f79e9cfd84 y main b77a2f8e169aa7adc503778dd464888b600fd81b intactos. CF03/B10 hospedado incompleto y B12 ERROR histórico requieren acreditación/comprobación adicional; S01–S14+guarda 15/15 PASS por separado, sin indicio de regresión dentro de su cobertura; tres TypeError auxiliares clasificados mantenimiento diferido. Se formuló propuesta unificada B.3-CLOSURE-01 commit 2c85a7da053c68c127e3f34e3769b59311566398: puerta A B12 estricto, puerta B diseño y máximo dos ensayos hospedados de cancelación/vencimiento sujetos a observabilidad y autorizaciones, puerta C resolución documental de salvedades B.3.2. ESTADO PROPUESTO / PENDIENTE DE AUTORIZACIÓN, no habilita ejecución, push ni despacho. B.3 continúa abierto; B.4/F1 sin iniciar.


### Autorización expresa de Dirección — 2026-12-10
Aprobada la preparación técnica integrada de B.3-CLOSURE-01 conforme a ficha 2c85a7da053c68c127e3f34e3769b59311566398, sin autorizar todavía publicaciones técnicas ni nuevos despachos de GitHub Actions. Se permite preparar y validar localmente en Cloud el ajuste estricto B12 y el diseño/harness aislado CF03/B10, preservando candidato funcional y workflow acreditado. Entregar diff, hashes, pruebas positivas y negativas, viabilidad de observación y custodia, propuesta de resolución documental de salvedades (sin ratificación implícita) y preflight de publicación y ensayos. Cero push técnico, despacho, API corrector, cambios de main o permisos; sin TinyFish, B.4 ni F1. Persistencia documental de resultados y relectura. Estado AUTORIZADO PARA PREPARACIÓN; publicación y despacho pendientes de decisión expresa.


### B.3-CLOSURE-01 · Dictamen y decisión pendiente de Dirección (2026-12-10)

Finalizada la preparación autorizada por 4e500e48. Se eleva A para revisión y autorización separada de publicación del árbol local 987a8a4306f0416c607a17e77f139eb33f136842. B queda en STOP para el paquete hospedado: la plantilla requiere registro en la rama por defecto y la cancelación exige medición y custodia fuera del ciclo de vida del runner. La alternativa de Ubuntu 24.04 dedicado con observador externo exige autorización propia y nuevos hashes. Límite propuesto de dos despachos, un escenario por despacho, 30 min incluyendo cola, intento 1 y cero reintentos. Se eleva C para resolver expresamente el alcance prospectivo de la inicialización Git de fixtures y se registra el POST histórico HTTP 409 como desviación de perímetro sin efecto observado. No se ratifica el pasado. DIAG-002 queda separado. B.3 sigue abierto. [Expediente y propuesta](work-packages/PT0/PT0-TRANS-04B-B.3-CLOSURE-01.md).

### B.3-CLOSURE-01 · revisión independiente del candidato de preparación (2026-12-10)
La revisión de documentación y código original confirma estructura del problema B12. Los objetos Git candidatos A 987a8a4306f0416c607a17e77f139eb33f136842 y B 769f2f832d6176794137df451a28755ad6fc09c6 no están publicados ni su diff/TAR transferido; los resultados Cloud son reporte, no verificación independiente del parche. Se requiere recepción acotada del parche A antes de autorizar su publicación. B permanece STOP por observabilidad de cancelación del runner efímero. C pendiente resolución expresa, DIAG-002 separado. Ref ficha 49b27fe12be169d4b4ba57803b970736dcb33991. Sin autorización de push técnico ni Actions, B.3 abierto.


### B.3-CLOSURE-01 · Transferencia B12 autorizada (2026-12-10)
Dirección autoriza una única transferencia delimitada del candidato B12 y evidencias a TGCV-Exchange para revisión independiente, conforme a ficha 3758979ce172128795fafcc4c952aa0ab27ade5c. Sin publicación técnica ni despachos de Actions. Pendiente depósito desde workspace original, verificación de precondiciones y relectura. Puerta B STOP; B.3 abierto.


### DEC-PT0-CLOSURE-INTEGRATED-01 y 02 — aprobación de Dirección
Dirección aprueba la reorientación integrada B.3–C–PT0 hacia la acreditación de Codex CLI real y la reducción de trámites. Aprueba asimismo DEC-PT0-CLOSURE-INTEGRATED-02: reutilizar recorridos sintéticos, preservar y revisar el nuevo B12, focalizar CF03/B10, evaluar vencimiento interno hospedado, limpieza, confinamiento y bloqueo de entrega/integración, elevar criterio alternativo de cancelación externa sin declarar PASS no observado, y preparar C condicionada a seguridad. B12 nuevo reportado por Codex: base fc7e9a939fb3757e4ddf440aa79142f79e9cfd84, árbol e1bac5094137159e763cff333ab48c6537bb676f, blob d2c02339be4cf0405edca488b4b8a8b0e516d640, parche SHA-256 23b74714282ce5d1f96288d1bcf7b7907a1b7c23ac317bab1f69f1a4905dad8d; 67/67, 11/11 y ocho negativas reportadas, sin revisión remota del diff. CF03/B10 hospedado incompleto. Estas aprobaciones son de orientación y preparación documental; no autorizan publicación técnica, despachos, API del agente, cambios de permisos ni levantamiento del STOP. Pendiente mandato operativo delimitado y resolución expresa de seguridad. PT0 abierto, F1 no iniciada.


### Autorización operativa expresa de Dirección — 2026-12-11
Dirección aprueba PT0-CLOSURE-INTEGRATED-01 conforme al mandato de referencia dba8a71a4f464ca9ec4eb16947ae6b30463e0c0b y al encargo consolidado presentado. Autoriza recuperar B12 o reproducirlo una vez, validar y publicar un único commit limitado a web/feedback-poc/test_jobs.py en web/pt0-closure-b12 desde la base exacta, previa comprobación de alcance, disparadores y clasificación, con relectura y revisión independiente antes de aceptación. Autoriza una prueba hospedada focalizada CF03/B10 mediante workflow manual registrado y compatible; sin cancelación externa experimental. Autoriza prospectivamente Git local imprescindible en fixtures desechables sin remotos ni credenciales y con limpieza; POST 409 histórico registrado sin ratificación retroactiva; DIAG-002 separado. Autoriza preparar candidato C en web/pt0-codex-real y, condicionadamente a aceptación expresa del criterio de cancelación externa, evidencia hospedada requerida, aceptación B12 y preflight de seguridad, ejecutar C01 compilación/tipado, C02 funcional, C03 accesibilidad y C04 parada segura. Máximo cinco despachos manuales totales (1 CF03/B10 y 4 C), 30 min por ejecución, intento único por caso, una invocación correctora por caso, cero reintentos automáticos del circuito, controlar reintentos internos CLI. Presupuesto objetivo API total 10 USD, sin recarga automática, comprobar margen entre casos; no techo absoluto. Solo J02 recibe secreto del entorno tgcv-codex-feedback, aislamiento efectivo de credencial y red obligatorio; preservar Bubblewrap/AppArmor, sin ampliación de permisos. J03 integración determinista local/artefacto verificable, sin escritura remota automática salvo autorización adicional si imprescindible. No main, cambios de permisos, nuevos secretos, infraestructura permanente, TinyFish, despliegue ni F1. Si no existe workflow compatible, elevar cambio mínimo sin modificar main. Detener actuación afectada ante incumplimiento de seguridad, alcance, presupuesto o aceptación; continuar independientes autorizadas. Persistir resultados clasificados y reconciliar maestros; aceptación final PT0 por Dirección. STOP de C permanece hasta satisfacer puertas expresas; no equivale a PASS de controles no observados.


### DEC-PT0-FEEDBACK-ECONOMICS-01 — Política de realimentación selectiva y evaluación económica (Dirección, 2026-12-11)
Dirección dispone incorporar al mandato integrado PT0, sin reabrir pruebas ni ampliar presupuesto/despachos, dos modalidades seleccionables por paquete de trabajo: preferente Codex Cloud con cuota incluida en Plus, auxiliar Codex CLI en GitHub Actions con API de pago. La modalidad preferente debe permitir recepción de evidencias y continuación de corrección; su automatización desatendida no está acreditada y se evaluará documentalmente y mediante capacidades existentes, sin nuevo proyecto de investigación ni nuevos despachos/API. Si no es viable, documentar alternativa de retorno de evidencias y continuación en Cloud, distinguiendo intervención humana de automatización. No usar credenciales personales de Plus en CI ni mecanismos no soportados. No activar modalidad de pago automáticamente por fallo o agotamiento de cuota Plus. Páginas estáticas y páginas de detalle Starlight deben poder desarrollarse íntegramente con Plus, sin dependencia de API de pago; esperar cuota o reorganizar trabajo si se agota. Navegación, diseño compartido, contenidos bilingües, libro y Learning: Plus por defecto. Playground TGCV y demostrador integrado TGCV son candidatos prioritarios para inversión selectiva de pago, no autorización de gasto futuro. Selección explícita por paquete/caso, default sin API; mantener validación e integración comunes, controles de seguridad y trazabilidad. En C01–C04 ya autorizados registrar modelo, modalidad, tokens disponibles (entrada, caché, salida/razonamiento según reporte), duración, invocaciones, resultado, coste real atribuible si disponible o estimación con tarifa fechada y limitaciones, consumo acumulado y coste por corrección exitosa; sin exponer secretos ni conceder permisos adicionales. Contrastar alternativas de autenticación soportadas, cuotas, automatización, seguridad y costes mediante documentación oficial vigente y capacidades existentes; no experimentar con tokens personales ni añadir pruebas pagadas. Presentar recomendación de modalidad por familia y mecanismo mínimo de selección, sin exigir implementación de automatización Cloud no acreditada para cerrar PT0. Los 10 USD, cinco despachos máximos, condiciones de seguridad, aceptación B12/CF03 y STOP condicionado de C permanecen intactos. Incorporar resultados al dictamen integrado y reconciliar maestros afectados. No autoriza gasto posterior a PT0, nuevos secretos, cambios de permisos, main ni F1.


## Actualización de la base editorial de Learning — 2026-12-11

Base editorial vigente (2026-12-11): Parte I completa de TRANSFORMATIONAL VALUE, capítulos 1–6 ES/EN, síntesis y reflexión (12 preguntas), 89 parejas de ilustraciones y 43 conceptos bilingües del glosario, con cierre editorial interno aprobado. Fuente canónica: strategy/transformational-value-learning, commit b3ee04d82a155049cd319d3228cb78df942509c7, 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_PART_I_INTEGRATED_EDITORIAL_REVIEW_v0.1.md. PT2.4 y SP2-IE.1–IE.5 deben contemplar esta base completa, con verificación individual de fuentes y fidelidad; no implica integración web realizada, aprobación de exploradores, publicación ni ampliación de paquetes. Las 17 obligaciones de transferencia a Parte II permanecen abiertas. La PoC histórica de cuatro capítulos sigue siendo referencia técnica, no límite editorial.

## DEC-PT0-C-BOUNDARY-HOSTED-001

**Resultado.** Ensayo hospedado de frontera C PASS con credencial ficticia, run 48692932227, intento 1, 48 s. Recorrido conjunto CLI–mediador–MCP–LINUX-002–worker verificado y tres negativos rechazados. El PASS se limita a la arquitectura ensayada. C01–C04 API real siguen STOP por puertas administrativas, transporte productivo y conexión terminal. Tres de siete despachos consumidos, cuatro reservados a C. [Resultado del ensayo conjunto CLI–LINUX-002](work-packages/PT0/PT0-C-BOUNDARY-HOSTED-001-REPORT.md).

**DEC-PT0-C-BOUNDARY-HOSTED-001 — Autorización expresa de Dirección (2026-12-11).** Se autoriza publicación delimitada del candidato de nueve rutas de PT0-C-BOUNDARY-RESOLUTION-001 en web/pt0-c-boundary-resolution, sobre base fc7e9a939fb3757e4ddf440aa79142f79e9cfd84, condicionada a revisión previa de identidad, árbol, diff, registro workflow 446927310, disparador exclusivamente manual, acciones fijadas, permisos contents:read y ausencia de entorno de secretos. Un único despacho Ubuntu 24.04, máximo global 30 min, job 10 min, intento 1, cero reintentos, credencial ficticia y cero API. Exigir recorrido positivo integrado CLI–mediador–broker–LINUX-002–worker con testigo y tres negativos seguros. No modificar main, secretos, permisos o reglas; no relajar confinamiento. Máximo global 7 despachos, 2 consumidos, 1 adicional autorizado y 4 reservados a C. C01–C04 API real STOP hasta acreditar todas las puertas, incluidas administrativas y conexión terminal. USD 10 objetivo, Plus-first, PT0 abierto, F1 no iniciada.

### Estado de implementación C (2026-12-11)

Candidato operativo C preparado para revisión independiente. El parche conecta mediador de presupuesto y TLS, productor J01/J02 y consumidor terminal externo J03/J04. Validación local sin API; producción pendiente. C01–C04 operativos siguen STOP. Tres de siete despachos consumidos, cuatro C reservados. [Candidato operativo y matriz de puertas](work-packages/PT0/PT0-C-OPERATIONAL-INTEGRATION-001-REPORT.md).

### Corrección operativa R01–R03 (2026-12-11)

Corrección R01–R03 preparada para revisión independiente. Recibo económico firmado y verificado por el mediador, vínculo de caso y nonce con el workflow y consumo terminal, lanzador J04 con namespaces y testigos de egress. Pruebas focales PASS local; quedan fijación de la clave pública de Dirección, acreditación positiva del J04 aislado, R04 y R05. C01–C04 operativos siguen STOP. [Candidato corregido y pruebas](work-packages/PT0/PT0-C-OPERATIONAL-CORRECTION-001-REPORT.md).

### PT0-C-TRUST-CLOSURE-001 · Propuesta pendiente de Dirección

[PT0-C-TRUST-CLOSURE-001](work-packages/PT0/PT0-C-TRUST-CLOSURE-001/README.md) prepara emisión y verificación Ed25519 en USD, consumidor posterior hospedado, testigo J04 y preflight de publicación. La propuesta requiere cinco despachos adicionales sin API (uno de testigo y cuatro consumidores) y aceptación expresa del relevo con revisión independiente. El mandato permanece en siete, tres consumidos y cuatro productores reservados. Pendientes ancla de Dirección, testigo positivo, publicación protegida y verificación productiva. C01–C04 STOP, USD 10 y Plus-first. PT0 abierto; Fase 1 sin iniciar.

**PT0-C-TRUST-W-001 · W ejecutado, J04 no ejecutado.** Aplicadas DEC-PT0-C-TRUST-W-RESIDUAL-001 y DEC-DEV-ADMIN-CONTINUITY-001. Rama auxiliar y árbol verificados, sin actividad inesperada visible antes del despacho. Run 48786842075, intento 1, FAIL antes de J04 por doble carga de `/dev/null` en la configuración npm. Cero artefactos, cero API y cero reintentos. 4/8 consumidos y cuatro productores reservados. C01–C04 STOP, publicación operativa STOP, Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Dictamen W](work-packages/PT0/PT0-C-TRUST-W-001.md).
