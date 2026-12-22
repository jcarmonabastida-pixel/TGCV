# PT2.8-INFORME-ACEPTACION-001 · Revisión editorial y técnica integrada de SP2

**Fecha:** 2026-12-22. **Estado:** presentado para aceptación expresa de Dirección. **Dictamen técnico-documental:** favorable con reservas delimitadas. No constituye aceptación de Dirección, cierre de WP ni autorización de publicación.

## 1. Objeto y configuración de referencia

Consolidar el alcance aceptado de PT2.1–PT2.7, SP2-IE y la ampliación Lecturas, comprobar su continuidad en la candidata web acumulativa y trasladar las reservas a PT5.1. No reabrir los paquetes ya cerrados ni crear WP nuevo.

- Rama técnica exclusiva: `web/integration-current-001`, [38f3180258319b301594fc4e8bcec35776d30b35](https://github.com/jcarmonabastida-pixel/TGCV/commit/38f3180258319b301594fc4e8bcec35776d30b35).
- Base documental: [483289dcfcbe2f13e75a0eb144bca78312ced979](https://github.com/jcarmonabastida-pixel/TGCV/commit/483289dcfcbe2f13e75a0eb144bca78312ced979). Identidad de ambas referencias remotas verificada por comparación (0/0).
- TRACK de partida: 44 de 46 WP aceptados y cerrados, 192 registros; PT2.8 y PT5.1 pendientes. Las aceptaciones históricas que citan ramas aisladas no se reinterpretan como nuevas aceptaciones; este informe acredita su reconciliación acumulativa.
- `main` no se modifica. Ningún despliegue, promoción del Libro ni nueva ejecución QA.

## 2. Matriz de aceptación y evidencia existente

| WP | Alcance y dictamen preexistente | Evidencia y límites |
|---|---|---|
| PT2.1 | Starlight, identidad, navegación, aceptado y cerrado | [TRACK-RECON-F1-F2-001](https://github.com/jcarmonabastida-pixel/TGCV/commit/327af36cf3e943d74a7c1ede29aafe62bb79a150); [49621323934](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49621323934): 906 PASS y 48 omisiones justificadas en el corte histórico, no prueba de todos los corpus posteriores. |
| PT2.2 | Fundamentos ES/EN, cuatro conceptos, aceptado y cerrado | [Acta de integración](https://github.com/jcarmonabastida-pixel/TGCV/commit/a1f9c40bdf3bde148660cf48eac91e3c0104929d); 16 parejas de ilustraciones científicas según aceptación histórica. IT conserva carácter de hipótesis de investigación. |
| PT2.3 | Investigación ES/EN, aceptado y cerrado | [Cierre](https://github.com/jcarmonabastida-pixel/TGCV/commit/3f65a4bba4938e806893383330ee5d4618f9b857), [49850439059](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49850439059), [49870116284](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49870116284); integración y fichas de evidencias coordinadas con PT3.6/PT3.7, también cerrados. No homologación científica ni garantía futura de disponibilidad de fuentes externas. |
| PT2.4 | Libro Parte I ES/EN, aceptado y cerrado con reservas | [Acta](../../EXEC-002/PT2.4-CLOSE-001.md); [50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546): 1.512 PASS, 0 FAIL, 48 omisiones previstas sobre 38d5dbdb. 12 rutas/idioma, 6 capítulos, síntesis, glosario 43 entradas y 35 referencias/idioma. PREVIEW_ONLY, no promoción. |
| PT2.5 | Guía ES/EN de contribución, aceptada y cerrada | [Cierre](https://github.com/jcarmonabastida-pixel/TGCV/commit/a7ecd47309e6093eee1a0dd2e8860d860e851c5a), [50430207229](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50430207229) PASS y conformidad humana. Contacto inactivo, autorización independiente. |
| PT2.6 | Corpus legal ES/EN, aceptado y cerrado con reservas | [Acta](../../EXEC-002/PT2.6-CLOSE-001.md); [50441999808](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50441999808) y [50443220765](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50443220765) PASS con aislamiento de rutas y 80 configuraciones de preview; borradores en desarrollo, excluidos del build ordinario, no aprobación jurídica. R01 resuelta, R02–R09 vigentes. |
| PT2.7 | Guía de uso ES/EN del demostrador, aceptada y cerrada | [Cierre PT4.11/PT2.7](https://github.com/jcarmonabastida-pixel/TGCV/commit/dc60cac8f278354afbfb3bf900ba0dadcf6a8113), [51061873011](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51061873011) PASS focalizado; tres recorridos, seis instrumentos, 14 capturas reales R6 y cinco tablas por idioma. CTA y correctivo tipográfico aceptados después; mejora de notación matemática no bloqueante. |
| SP2-IE.1–IE.5 | Cinco WP aceptados y cerrados con sus reservas | [Cierre](../../SP2/SP2-IE-CLOSE-003.md); [50507854900](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50507854900) y [50508024556](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50508024556) PASS sobre 6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee; 36 contratos, 376 derivados, 100 MD, 178 ilustraciones, 20 páginas HTML sin discrepancias; BE-12 14 acreditados_preview, 0 parciales, 1 reservado_F5. Aceptación de ilustraciones CH1 reutilizada, no nueva revisión humana. |
| Lecturas | Ampliación editorial aceptada e integrada dentro de SP2 | [Acta de Lecturas](PT2.8-LECTURAS-001.md); [51069794047](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51069794047), [51074994193](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51074994193) PASS; último run sobre 5901363a, cuatro perfiles ES/EN escritorio/móvil. Ajuste posterior 38f31802 de una regla de ancho de portada aceptado por Dirección sin nuevo run; no atribuir PASS al SHA nuevo. |

Las cifras pertenecen a los cortes consignados, pueden solaparse y no deben sumarse como una nueva matriz acumulativa. Los fallos históricos y sus correctivos permanecen en sus expedientes.

## 3. Cotejo estático de la candidata integrada

Se han recuperado directamente del SHA técnico 38f31802 los 38 archivos fuente correspondientes a 19 pares ES/EN: cinco de Fundamentos, siete de Investigación, tres guías (ecosistema de participación, contribución y demostrador), cuatro familias legales. Resultado: 38/38 presentes. Es comprobación de presencia de fuentes, no de renderización, exhaustividad del corpus ni traducción. La configuración Astro/Starlight conserva las entradas de Fundamentos, Investigación, Libro y Guías. El contrato de admisión del Libro conserva la fuente editorial 5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f y PREVIEW_ONLY; el mecanismo de disponibilidad legal mantiene el aislamiento de borradores.

Comparaciones remotas de historia contra la candidata: 38d5dbdb (integración inicial), 6bf4f763 (fidelidad del Libro), d828da84 (contribución), 897bb8db (legal), cc7a6197 (demostrador y guía), 5901363a (Lecturas) son ancestros sin divergencia. Esto acredita continuidad de historia, no identidad de todos los árboles ni ausencia absoluta de regresiones. No se repiten compilación, E2E, axe ni pruebas de navegadores.

Lecturas dispone de índice y tres artículos localizados por idioma, fuera de Starlight y bajo el layout principal; metadatos de categoría, fecha real de edición (no fecha ficticia de publicación), tiempo de lectura y autor/publicación opcionales solo si acreditados. Se conserva el ancho de lectura de artículos y se amplía únicamente el texto introductorio del índice. Maestros transversales reconciliados en [a82501d5](https://github.com/jcarmonabastida-pixel/TGCV/commit/a82501d50e50ff7810ab393db3c4590f90408073) y [e72694b3](https://github.com/jcarmonabastida-pixel/TGCV/commit/e72694b363f67dcf671556cdf53d57eb360d3e76), más acta definitiva de Lecturas.

El demostrador R6 y la guía están aceptados por Dirección en sus WP propios, incluidos refinamientos y recuperación; Q28 acumulada 18/18 y recuperación 9/9 según expedientes R6 y cierre de guía. Su aceptación no equivale por sí sola a validación de toda la web ni se reabre aquí F4.

## 4. Reservas que permanecen vigentes

| Reserva | Tratamiento posterior |
|---|---|
| Libro | Mantener PREVIEW_ONLY; promoción y publicación independientes; Partes II/III excluidas. Preservar fidelidad y mantenimiento IE.2/IE.5, admisiones editoriales futuras independientes. |
| Legal, derechos y privacidad | R02 atribución de bundles JS/CSS/WASM; R03 avisos accesibles en distribución; R04 derechos propios/terceros; R05 activos y dependencias F4; R06 titular/alojamiento; R07 privacidad/almacenamiento real; R08 revisión jurídica; R09 contacto. Revisar también los enlaces legales contextuales de la guía del demostrador y conectar el gate a cualquier flujo real de publicación. No habilitar contacto por este informe. |
| Revisión integrada | En PT5.1 reconciliar manifiesto, configuración acumulativa, enlaces y paridad ES/EN, seguridad, SEO y rendimiento de producción según lo exigible; conservar reservas de F1/F3/F4. Determinar evidencia faltante y aplicar solo comprobaciones focalizadas cuando sean necesarias, aprovechando los resultados previos. |
| Accesibilidad | QA automatizada y revisión humana histórica no equivalen a certificación WCAG; conservar reservas de tecnologías asistivas, contraste y dispositivos físicos. |
| Alcance científico/editorial | Distinguir resultados sintéticos, evidencia empírica, hipótesis y creación de valor; no certificación científica ni traducción integral; fuentes externas susceptibles de cambios. Mejora de notación de transformaciones no bloqueante. |

## 5. Propuesta a Dirección

Aceptar PT2.8 y cerrar F2/SP2 con reservas delimitadas, conservando las aceptaciones anteriores e incorporando Lecturas al alcance. Tras decisión expresa, persistir acta de cierre y actualizar TRACK conforme a DEC-WEB-TRACK-007 (los cuatro productos, comprobación remota). Quedará PT5.1 como único WP pendiente, sin que ese hecho suponga autorización de publicación. El alcance de PT5.1 comprende la candidata privada, manifiesto y acta integrada; las puertas de promoción, publicación, contacto y conformidad jurídica siguen siendo decisiones separadas.

**Resultado de este informe:** favorable para aceptación del alcance de desarrollo y previsualización, sujeto al dictamen de Dirección. Sin cambios técnicos ni ejecución de pruebas nuevas. No es acta final PT5.1.


## 6. Reconciliación final y aceptación expresa · 2026-12-22

Este apartado actualiza la configuración de referencia de las secciones anteriores; sus SHA, métricas y comprobaciones históricas se conservan como evidencia y no se atribuyen al nuevo corte. Tras la ampliación de arquitectura documental, el candidato acumulativo final es [862830e9b881dc13767c33edb1509bf907423f94](https://github.com/jcarmonabastida-pixel/TGCV/commit/862830e9b881dc13767c33edb1509bf907423f94), en web/integration-current-001, fast-forward verificado desde 38f31802, un commit y cinco archivos de navegación. [DEC-WEB-STARLIGHT-COR-001](PT2.8-STARLIGHT-COR-001.md): 6/6 contratos unitarios, build local de 108 páginas, Pagefind, MOI PASS y confirmación de Dirección de navegación y espacio legal. No se alteran rutas/corpus, dependencias, gates ni Lecturas; las reservas plenarias de la sección 4 permanecen. No se atribuye al nuevo SHA la batería acumulativa histórica. Añadir a PT5.1 revisión de avisos de compilación y npm audit, sin actualización forzada. Dirección responde «Autorizado» al cierre conjunto. **PT2.8 aceptado y cerrado con reservas; F2/SP2 cerrado.** [Acta PT2.8-CLOSE-001](PT2.8-CLOSE-001.md). Sin autorización de publicación ni de promoción. TRACK se sincroniza conforme al mandato permanente; único WP pendiente PT5.1.
