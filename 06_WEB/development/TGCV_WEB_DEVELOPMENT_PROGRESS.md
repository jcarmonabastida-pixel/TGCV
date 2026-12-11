# TGCV — Estado y continuidad del desarrollo

## 1. Situación actual

El modelo aprobado es **Cloud-first con realimentación humana**. Codex Cloud realiza el desarrollo; GitHub conserva los candidatos; GitHub Actions ejecuta las pruebas de navegador y el revisor humano examina sus resultados. El circuito autónomo permanece congelado y no es una dependencia del desarrollo.

**La validación técnica de PT0 es satisfactoria, pero aún no se ha aceptado su cierre.** La ejecución [48833531571, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1) verificó el candidato `8f7ced8950c7d56b567f3ddc253e2acece273ddc` y terminó con 330 E2E y 51 pruebas de accesibilidad superadas, sin fallos ni resultados inestables, y 42 omisiones previstas. Se recuperaron íntegramente los dos ZIP originales y se inspeccionaron nueve capturas de Home.

| Componente | Situación |
|---|---|
| Cloud, Astro/Starlight y pruebas unitarias | Comprobados en los entornos ensayados |
| Navegadores en Actions | PASS actual en Chromium, Firefox y WebKit, tres tamaños |
| Informes E2E y axe | Recuperados y contrastados, cero violaciones de axe confirmadas |
| Revisión de accesibilidad | Advertencia `incomplete / serious` de axe sobre selector de idioma, pendiente |
| Custodia permanente | ZIP originales no depositados todavía en TGCV-Evidence |
| Playwright directo en Codex Cloud | No acreditado en PoC, no bloqueante |
| Corrección autónoma | Congelada; R03 abierta, C01–C04 STOP |
| F1, F3 y F4 etapa 1 | Planificados en paralelo, implementación pendiente de autorización |
| F2 y F4 etapa 2 | Dependencias editoriales según planificación vigente |

El resultado técnico no acredita funcionalidades futuras ni sustituye la aprobación editorial y científica.

## 2. Trabajo inmediato: PT0-TRANS-05

El [informe de revisión independiente](work-packages/PT0/PT0-TRANS-05-INDEPENDENT-REVIEW.md) recoge los hashes verificados, la inspección de capturas, el análisis de axe y las condiciones pendientes. Deben depositarse los originales en el repositorio privado TGCV-Evidence, verificarse tras su recuperación por commit y conservarse sus referencias. La opción `Disable actions` fue confirmada administrativamente por Dirección los días 9 y 10 de diciembre de 2026; el 403 de la API administrativa no desmiente la confirmación.

También debe resolverse técnicamente o clasificarse expresamente como deuda delimitada de F1 la advertencia ARIA del selector de idioma, y completar la auditoría de coherencia de los catorce documentos e instrucciones. Después se presentará un único expediente para la aceptación de PT0; no se infiere de ella autorización para ejecutar F1, F3 o F4.

## 3. Estado del producto

SP1 dispone de la Home Astro y componentes de identidad y diseño; Home EN y el resto de páginas están pendientes. SP2 dispone de la Parte I del libro en ambos idiomas y una PoC Starlight que debe evaluarse para la integración. SP3 cuenta con matriz y expedientes científicos, pero requiere verificar artefactos y permisos individualmente. SP4 dispone de activos experimentales y especificaciones; Playground, demostrador integrado y exploradores necesitan implementación según los paquetes autorizados.

La continuidad debe seguir el [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) y el [catálogo de paquetes](TGCV_WEB_WORK_PACKAGES.md), no la sucesión de intentos técnicos anteriores.

## 4. Control de seguridad y consumo

El control anterior registraba siete de once despachos consumidos. La ejecución manual y autorizada 48833531571 añadió uno, de modo que el cómputo reconciliado de los hitos conocidos es **ocho de once**. Este recuento no acredita ni autoriza nuevos lanzamientos; no se ha comunicado consumo de API de pago asociado a la validación. Cada ejecución adicional requerirá comprobaciones y autorización propias.

No se ejecutan C01–C04, no se altera `main` y no se autoriza publicación por la consolidación documental.

## 5. Evidencias e historia

Los informes de la PoC, el ensayo hospedado, la validación de navegadores y la custodia se encuentran referenciados en el [Evidence Artifact Register](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md). Las decisiones vigentes están en el [Decision Register](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md).

La cronología completa anterior a esta consolidación permanece fijada en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development). Ese expediente permite reproducir las transiciones sin convertir el seguimiento diario en un diario de cientos de autorizaciones.
