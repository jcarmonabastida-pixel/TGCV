# TGCV — Inventario de fuentes y activos reutilizables

## 1. Visión de conjunto

El inventario distingue activos existentes, especificaciones y capacidades por desarrollar. No otorga autorización de uso ni confirma funcionalidad por el mero hecho de localizar un archivo.

![Visión de los activos](figures/vision-activos-proyecto.svg)

| Subproyecto | Activos conocidos | Comprobación pendiente |
|---|---|---|
| SP1 | Home Astro, componentes, tokens y cinco maestros web | Home EN y páginas restantes |
| SP2 | Parte I del libro ES/EN, glosario, figuras, PoC Starlight | Sincronización editorial reproducible |
| SP3 | Matriz vigente, expedientes científicos y resultados | Aplicar [ST/EV v0.1](work-packages/PT3/pt3.3-contrato-st-ev.md) para distinguir referencia y original, comprobar integridad, disponibilidad y permisos por operación. Reservas en [DEC-WEB-PT3.3-001](work-packages/EXEC-002/DEC-WEB-PT3.3-001.md). |
| SP4 | Experimento de referencia, TGCV Full Chain, fuentes VALUE y tres especificaciones Learning | Diseño y código de experiencias, pruebas de equivalencia |

## 2. Plataforma web

El proyecto reside en `web/`, con `astro.config.mjs`, `package.json`, lockfile, `src/`, estilos, componentes de layout y Home, páginas y configuración de contenidos. Starlight está integrado en una configuración inicial.

La identidad utiliza IBM Plex Sans y tokens TG/CV; la Home ES es el punto de partida aprobado. La implementación no debe sustituirse por una plantilla distinta sin decisión de arquitectura.

Los archivos históricos de `06_WEB/archive/2026-12-02_pre-five-menu-architecture/` y `06_WEB/archive/2026-12-04/` contienen copy y propuestas anteriores. Son materiales de consulta para nuevas páginas, no instrucciones de diseño vigentes.

## 3. Aprendizaje y libro

La fuente editorial canónica pertenece a la rama `strategy/transformational-value-learning`. La base de partida para la web comprende capítulos 1–6 ES/EN, síntesis, reflexión, ilustraciones y glosario. La PoC Starlight es un activo técnico para evaluar representación y sincronización. INIT-001 comprobó que el preparador canónico cubre capítulos 1–3 ES/EN; la referencia histórica a cuatro capítulos queda pendiente de contraste.

Learning dispone de especificaciones de tres exploradores del capítulo 6, pero no se ha acreditado código ejecutable integrado ni aprobación editorial integral. El [contrato de exploradores](technical/TGCV_WEB_LEARNING_EXPLORERS_CONTRACT.md) distingue objetivos, funciones, pruebas y carencias.

## 4. Investigación y evidencias

La matriz de evidencias científica vigente se consulta mediante el puntero canónico de `main`, no mediante una instantánea antigua web. Los expedientes y resultados se comprueban por identidad, procedencia e integridad. Algunos datos y registros originales se conservan fuera de GitHub.

La localización histórica de carpetas o archivos no equivale a disponibilidad en Codex Cloud. No se importan datasets completos ni se publican originales sin licencia y autorización verificadas.

## 5. Interacciones y software reutilizable

El Playground parte de un experimento sintético; deben auditarse entradas, resultados, límites y forma de reproducirlos antes de elegir una interfaz. Full Chain dispone de código que deberá compararse con su comportamiento de referencia al migrar a Astro. VALUE aporta fuentes metodológicas para el recorrido guiado; **Value Explorer no tiene una implementación independiente**.

Los componentes de diseño, navegación, tablas, controles y validación de la web pueden compartirse. No se impone el motor científico del demostrador a los recursos didácticos que emplean lógica determinista distinta.

## 6. Herramientas, pruebas y custodia

El proyecto declara Vitest, Playwright y axe-core. Codex Cloud superó pruebas unitarias y build en la PoC; no pudo ejecutar navegación Playwright con los controles exigidos. GitHub Actions dispone de una acreditación histórica de tres motores, cuya referencia y cobertura actual deben comprobarse antes de los nuevos paquetes.

TGCV conserva código y documentos; TGCV-Evidence custodia material privado autorizado; TGCV-Exchange permite intercambios temporales. Los artefactos de Actions están sujetos a caducidad. La [línea base técnica](TGCV_WEB_TECHNICAL_BASELINE.md) y el [registro de evidencias](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md) explican qué se ha verificado.

La planificación histórica PT0-TRANS-06 se conserva; EXEC-001 v0.1 y v0.2 están custodiados en TGCV-Evidence. La v0.2 es la planificación provisional vigente conforme a DEC-WEB-EXEC-002. Work presta apoyo auxiliar a Dirección. Procedimientos: [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md).

## 7. Cómo mantener este inventario

Cada paquete actualiza únicamente los activos que ha contrastado: ruta, rama, SHA, utilidad, estado de aprobación, disponibilidad efectiva, integridad y restricciones. Los inventarios históricos extensos y las auditorías de 2026 se conservan en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development).

La ausencia de un activo se registra como carencia; nunca se rellena con una implementación supuesta.
