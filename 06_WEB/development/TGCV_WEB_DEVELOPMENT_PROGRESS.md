# TGCV — Estado y continuidad del desarrollo

## 1. Situación actual

F0/PT0 cerrados. EXEC-001 v0.1 entregado para aceptación, no aprobado todavía; 161 h humanas y 415 h agente estimadas restantes, CPM 35 y nivelación 145/74/51 días (Learning provisional), según entrega pendiente de aceptación. La adopción permanente de Work como oficina técnica queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano de D01–D06 es una contingencia inicial, no el modelo objetivo. Si la comunicación es exclusivamente manual, Dirección coordinará Codex directamente y utilizará Work puntualmente para planificación y análisis; si es parcial, decidirá según beneficio neto. El desarrollo autorizado no queda subordinado al piloto.

El Initial Prompt será el primer encargo real, de solo lectura y con autorización expresa, antes de PT1.1, PT3.1 y PT4.1. Intentar desde Work despacho, seguimiento y recepción automática del diagnóstico, con identidad de sesión y evidencia verificable; no simular capacidades ni usar TinyFish o API de pago. Si falla, comunicar el límite y completar el reconocimiento por dirección directa. Dirección acepta el diagnóstico y autoriza su persistencia; cada sesión sucesora verifica su propio preflight. Durante ejecución autorizada acreditar concurrencia efectiva, retorno y correcciones bidireccionales sin relevo manual. Medir horas humanas de coordinación, intervenciones, transferencias, esperas, duplicación, esfuerzo activo y retrabajo evitado; distinguir QA útil de administración. El 10–15 % de sobrecarga administrativa sobre esfuerzo activo total es referencia propuesta, no umbral validado ni aprobado. Dirección decide continuidad según evidencia.

El modelo aprobado es **Cloud-first con realimentación humana**. Codex Cloud realiza el desarrollo; GitHub conserva los candidatos; GitHub Actions ejecuta las pruebas de navegador y el revisor humano examina sus resultados. El circuito autónomo permanece congelado y no es una dependencia del desarrollo.

**La validación técnica de PT0 es satisfactoria y Dirección ha aceptado el cierre de PT0 y F0.** La ejecución [48833531571, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1) verificó el candidato `8f7ced8950c7d56b567f3ddc253e2acece273ddc` y terminó con 330 E2E y 51 pruebas de accesibilidad superadas, sin fallos ni resultados inestables, y 42 omisiones previstas. Se recuperaron íntegramente los dos ZIP originales y se inspeccionaron nueve capturas de Home.

| Componente | Situación |
|---|---|
| Cloud, Astro/Starlight y pruebas unitarias | Comprobados en los entornos ensayados |
| Navegadores en Actions | PASS actual en Chromium, Firefox y WebKit, tres tamaños |
| Informes E2E y axe | Recuperados y contrastados, cero violaciones de axe confirmadas |
| Revisión de accesibilidad | Advertencia `incomplete / serious` de axe sobre selector de idioma, pendiente |
| Custodia permanente | **PASS**: ZIP y manifiesto privados en TGCV-Evidence, commit `cbcf316b9b5c2f0953bca01765eeb1b36b3a81d1` |
| Playwright directo en Codex Cloud | No acreditado en PoC, no bloqueante |
| Corrección autónoma | Congelada; R03 abierta, C01–C04 STOP |
| F1, F3 y F4 etapa 1 | Planificados en paralelo, implementación pendiente de autorización |
| F2 y F4 etapa 2 | Dependencias editoriales según planificación vigente |

El resultado técnico no acredita funcionalidades futuras ni sustituye la aprobación editorial y científica.

## 2. Validación técnica completada: PT0-TRANS-05

Los dos originales del [run 48833531571](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1) están custodiados de forma permanente en TGCV-Evidence. Su [acta de custodia](work-packages/PT0/PT0-TRANS-05-CUSTODY-RECEIPT.md) verifica el commit remoto, el alcance exacto de tres altas y la igualdad de los identificadores Git con los ZIP previamente contrastados por SHA-256. El [informe independiente](work-packages/PT0/PT0-TRANS-05-INDEPENDENT-REVIEW.md) documenta las pruebas y la revisión de capturas/axe.

La validación de infraestructura y su custodia están completadas. La reconciliación operativa de los catorce documentos e instrucciones se recoge en el [expediente de aceptación](work-packages/PT0/PT0-TRANS-05-ACCEPTANCE-DOSSIER.md); la advertencia axe `incomplete / serious` del selector de idioma queda asignada por aprobación de Dirección a PT1.1 como corrección obligatoria. PT0-TRANS-06 (planificación integrada y evaluación de Work) y PT0-TRANS-07 (backup y LB0) están cerrados por Dirección. Dirección ha aprobado PT0 mediante decisión expresa. Los permisos para implementar F1, F3 y F4 se conceden por separado.

## 3. Estado del producto

SP1 dispone de la Home Astro y componentes de identidad y diseño; Home EN y el resto de páginas están pendientes. SP2 dispone de la Parte I del libro en ambos idiomas y una PoC Starlight que debe evaluarse para la integración. SP3 cuenta con matriz y expedientes científicos, pero requiere verificar artefactos y permisos individualmente. SP4 dispone de activos experimentales y especificaciones; Playground, demostrador integrado y exploradores necesitan implementación según los paquetes autorizados.

La continuidad debe seguir el [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) y el [catálogo de paquetes](TGCV_WEB_WORK_PACKAGES.md), no la sucesión de intentos técnicos anteriores.

## 4. Control de seguridad y consumo

El control anterior registraba siete de once despachos consumidos. La ejecución manual y autorizada 48833531571 añadió uno, de modo que el cómputo reconciliado de los hitos conocidos es **ocho de once**. Este recuento no acredita ni autoriza nuevos lanzamientos; no se ha comunicado consumo de API de pago asociado a la validación. Cada ejecución adicional requerirá comprobaciones y autorización propias.

No se ejecutan C01–C04, no se altera `main` y no se autoriza publicación por la consolidación documental.

## 5. Evidencias e historia

Los informes de la PoC, el ensayo hospedado, la validación de navegadores y la custodia se encuentran referenciados en el [Evidence Artifact Register](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md). Las decisiones vigentes están en el [Decision Register](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md).

La cronología completa anterior a esta consolidación permanece fijada en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development). Ese expediente permite reproducir las transiciones sin convertir el seguimiento diario en un diario de cientos de autorizaciones.


### Decisión PT0-TRANS-06 · 2026-12-11

D01–D06 aprobadas por Dirección. [Decisión de Dirección PT0-TRANS-06](work-packages/PT0/PT0-TRANS-06-DIRECTION-DECISION.md). Modelo operativo documentado en [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md). PT0-TRANS-06 cerrado por Dirección; PT0 y F0 están cerrados.


### Cierre PT0-TRANS-07 · 2026-12-11

Dirección acepta y cierra PT0-TRANS-07. LB0 queda custodiada en TGCV-Evidence (commit `3a3286281a489acf4e7f3371562bc1b353ae3cf3`) y descargada localmente por Dirección. Restauración desde custodia PASS reportado por Codex; recepción independiente confirma cuatro archivos y tamaños. [Acta de cierre PT0-TRANS-07](work-packages/PT0/PT0-TRANS-07-ACTA-DE-CIERRE.md). PT0-TRANS-06 está cerrado; PT0 y F0 están cerrados por aceptación global expresa.


### Aceptación global · 2026-12-11

PT0 y F0: CERRADOS por Dirección con reservas controladas. [Acta de cierre global](work-packages/PT0/PT0-FINAL-CLOSURE.md). No se autoriza todavía la implementación ni nuevos despachos.
