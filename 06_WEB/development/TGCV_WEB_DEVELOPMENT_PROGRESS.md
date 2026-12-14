# TGCV — Estado y continuidad del desarrollo

## 1. Situación actual

**F1 · DEC-WEB-DESIGN-003 · Explora aceptada editorial y visualmente por Dirección el 14 de diciembre de 2026, con reservas técnicas controladas.** [Candidato ES/EN](https://github.com/jcarmonabastida-pixel/TGCV/commit/4c998b37d044d685363f723c91ee0c2e096c943f) en `web/design-003` sobre `d39775469ccd3fc6d1fce187fce9cc0d2ad7ce13`. [Fuentes aprobadas](../design/explora-v2.9/) y [capturas completas con SHA-256 verificado tras recuperación](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/1c95c9f362c743737c61be990bbb6982e4046f31/06_WEB/DEC-WEB-DESIGN-003). Se mantiene la cabecera y el pie compartidos. Home permanece intacta. Las rutas activas son /explora/ y /en/explore/ con cambio de idioma y ancla interna. Los cuatro conceptos, el ejemplo interactivo y los tres accesos finales se identifican como pendientes hasta disponer de destinos canónicos implementados.

- Validación local satisfactoria con Astro, ESLint, Prettier, 14 pruebas unitarias y compilación de cinco páginas. Avisos de Starlight por la carpeta docs ausente y de sitemap por falta de site.
- Inspección local en Chromium para ambos idiomas a 320, 360, 390, 512, 513, 600, 768, 769, 820, 992, 993, 1024, 1100, 1150, 1151, 1280, 1281, 1366 y 1440 px. Sin desbordamiento horizontal de página ni solapamiento entre etiquetas del diagrama. A 1440 px coinciden los ejes de ambas cuadrículas. Con IBM Plex Sans, texto ES normalizado y alturas de las siete secciones coinciden con el boceto a 1440 px. A 390 px solo cambia la altura de la sección de posibilidades (+32 px). Se añade espacio al diagrama hasta 512 px y entre 993 y 1280 px para evitar colisiones.
- A 390 y 1440 px en ES y EN se verificaron el cambio de idioma y el foco del ancla con Enter. Axe WCAG A/AA hasta 2.2 registró cero infracciones y dejó incompleto el contraste. Los pares revisados en SVG, flechas y diagrama dan entre 5,38 y 13,38 a 1. Pendiente la matriz oficial de tres motores en Actions. Sin certificación WCAG, integración, despliegue ni inicio de Investiga.
- TGCV-Evidence privado, con escritura disponible, cero workflows y cero runs. La lectura administrativa de Actions devolvió 403. Se utilizó la confirmación de Dirección del 9 y 10 de diciembre registrada en PT0-TRANS-05.

### Base de Home

**F1 · DEC-WEB-DESIGN-002 · candidato para revisión.** Rama `web/design-002` sobre PT1.2 `deacad3f44da93c361fee6663e0d7db1f929940e`. El [estándar transversal](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md) enlaza el original recuperado y verificado. Home ES/EN incorpora la presentación v3 sin cambiar Explora ni la condición de desarrollo de la maqueta del Playground. PT1.1 permanece cerrado y PT1.3 no se ha iniciado.

Validación local con 14 pruebas unitarias, compilación, análisis estático y formato satisfactorios. En WebKit, texto visible, controles, destinos y encabezados coinciden con la base en cuatro rutas y cinco anchos. Los cuatro SVG coinciden con Explora. En ambas Home, a 390 y 1440 px, axe no registró infracciones ni comprobaciones incompletas. Se verificaron los fondos, el menú móvil y el enlace a Explora. Capturas completas de compilación y desarrollo en TGCV-Evidence, rama `custody/design-002`, directorio `06_WEB/DEC-WEB-DESIGN-002/capturas`. Sin ejecución de Actions ni despliegue.

### Antecedentes

**F1 · HOME-VISUAL-001 · candidato para revisión.** Rama `web/home-visual-001`, base `d82330cd8b396030c664c5fea8a5e271dba83463`. DEC-WEB-HERO-001 y DEC-WEB-GOV-003 se aplican a Home ES/EN sin reabrir PT1.1 ni añadir WP. El Hero incorpora el río y «¿Por qué TGCV?» incorpora la cuarta versión aprobada. Custodia prevista en TGCV-Evidence, rama `custody/home-visual-001`, directorio `06_WEB/HOME-VISUAL-001`.

Validación local satisfactoria con `npm run validate` y ocho pruebas unitarias. WebKit sin desbordamiento horizontal en 320, 390, 768, 960, 1280 y 1440 px en ambos idiomas. En 390 y 1440 px se revisaron las capturas, el foco de ambos CTA y axe sin infracciones ni comprobaciones incompletas. Se conservaron el texto visible, enlaces y orden de secciones respecto de la base. Los dos WebP suman 514 892 bytes y tienen dimensiones explícitas. Queda pendiente la revisión de Dirección. No se ejecutó la matriz de Actions ni se publicó la web.

F0/PT0 cerrados. EXEC-001 v0.2 adoptado como planificación provisional vigente por DEC-WEB-EXEC-002; 161 h humanas y 415 h agente estimadas restantes, CPM 35 y nivelación 145/74/51 días (Learning provisional), según entrega aceptada provisionalmente. Dirección coordina directamente a Codex Cloud y utiliza ChatGPT Work como instrumento auxiliar de organización, planificación, seguimiento y control. GitHub es la fuente de verdad. No se realizará una PoC, piloto ni integración programática Work–Codex; una futura capacidad nativa documentada podrá reconsiderarse mediante decisión expresa. Initial Prompt TGCV-WEB-INIT-001 ejecutado en solo lectura (intento 1) y aceptado por Dirección mediante DEC-WEB-EXEC-002; diagnóstico favorable con H01–H06 y sin candidato Git. EXEC-001 v0.1 custodiado en TGCV-Evidence (bc4ee0adcd14892918ca4f428134835a9dcafa54) y v0.2 derivada (50aef54506aa7b308d32f17ff82f343ae3f8fc78), vigente para gestión ordinaria. Los tres primeros paquetes requieren contraste de fichas con H01–H06 y autorización específica. Matriz científica v1.51: C01–C16; rectificar PT3.1. Diagnóstico original persistido y aceptado: [Acta de aceptación INIT-001](work-packages/TGCV-WEB-INIT-001-ACTA-DE-ACEPTACION.md).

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

## PT1.2 · Diseño aceptado; cierre administrativo pendiente · 14 de diciembre de 2026

[Explora ES/EN y comprobaciones](work-packages/PT1.2/README.md). Hero original incorporado, composición contrastada y capturas actualizadas. Se mantienen las reservas ordinarias de PT1.1.
