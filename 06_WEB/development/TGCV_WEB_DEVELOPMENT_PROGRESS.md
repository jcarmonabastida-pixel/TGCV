# TGCV — Estado y continuidad del desarrollo

## 1. Situación actual

La arquitectura elegida es **Cloud-first con realimentación humana**: Codex Cloud realiza la ingeniería; GitHub conserva los candidatos; GitHub Actions ejecuta las pruebas de navegador autorizadas; el revisor traslada resultados y fallos a Codex.

**PT0 sigue abierto y F1 todavía no se ha iniciado.** La preparación técnica ha avanzado, pero falta la aceptación integrada de la documentación y el contraste de la cobertura actual de las suites. La corrección autónoma en Actions se ha congelado y no bloquea la fase siguiente.

| Componente | Estado comprobado o pendiente |
|---|---|
| Astro, Starlight, Node/npm y unitarias | Operativos en el alcance ensayado de Codex Cloud |
| Validación de navegadores en Actions | Históricamente acreditada en tres motores |
| Ejecución Playwright directa en Codex Cloud | No acreditada (0/3 motores navegables) |
| Chrome gestionado en Codex Cloud | Fixture funcional/responsive/axe 6/6; no equivale a E2E integrado |
| Suite E2E/a11y de la web | Cobertura y archivos actuales por contrastar |
| Modelo de realimentación humana | Aprobado; verificar el procedimiento práctico de informes |
| Circuito de corrección automática | Congelado; R03 abierta y C01–C04 en STOP |
| F1 · Web principal | No autorizada ni iniciada |
| F3 · Evidencias | Línea concurrente prevista; no iniciada por esta decisión |
| F4 · Etapa 1 | Playground y demostrador: prioridad concurrente prevista |
| F2 · Contenidos | Inicio sujeto a infraestructura Starlight disponible |
| F4 · Etapa 2 | Exploradores: espera integración aceptada de Parte I |

Las evidencias históricas del runner contabilizaron 330 pruebas funcionales y 51 de accesibilidad aprobadas, cero fallos y 42 exclusiones justificadas. Ese resultado no permite declarar aceptadas las páginas que todavía no se han desarrollado.

## 2. Trabajo inmediato: PT0-TRANS-05

El siguiente cierre debe verificar la coherencia editorial y técnica de los maestros, AGENTS e Initial Prompt, además de los diagramas y sus enlaces. También debe identificar el workflow realmente disponible y comprobar que las suites E2E y accesibilidad no se limitan a un fixture de infraestructura.

Una vez resueltas o formalmente aceptadas las carencias, Dirección podrá decidir el cierre de PT0 y, por separado, la apertura del diagnóstico inicial de F1. No es necesario reactivar el circuito autónomo.

## 3. Estado del producto

SP1 dispone de la Home Astro y componentes de identidad y diseño; Home EN y el resto de páginas están pendientes. SP2 dispone de la Parte I del libro en ambos idiomas y una PoC Starlight que debe evaluarse para la integración. SP3 cuenta con matriz y expedientes científicos, pero requiere verificar artefactos y permisos individualmente. SP4 dispone de activos experimentales y especificaciones; Playground, demostrador integrado y exploradores necesitan implementación según los paquetes autorizados.

La continuidad debe seguir el [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) y el [catálogo de paquetes](TGCV_WEB_WORK_PACKAGES.md), no la sucesión de intentos técnicos anteriores.

## 4. Control de seguridad y consumo

La última situación comunicada registraba 7 de 11 despachos previstos consumidos y cuatro reservados al circuito congelado, sin consumo de API real. Las cifras son un antecedente de control, no una reserva que habilite nuevos lanzamientos. Cualquier ejecución requiere nuevo contraste de permisos, alcance y coste.

No se ejecutan C01–C04, no se altera `main` y no se autoriza publicación por la consolidación documental.

## 5. Evidencias e historia

Los informes de la PoC, el ensayo hospedado, la validación de navegadores y la custodia se encuentran referenciados en el [Evidence Artifact Register](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md). Las decisiones vigentes están en el [Decision Register](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md).

La cronología completa anterior a esta consolidación permanece fijada en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development). Ese expediente permite reproducir las transiciones sin convertir el seguimiento diario en un diario de cientos de autorizaciones.
