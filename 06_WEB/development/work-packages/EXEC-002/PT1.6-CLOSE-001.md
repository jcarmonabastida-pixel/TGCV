# PT1.6-CLOSE-001 · Aceptación y cierre de Conecta ES/EN

**Fecha:** 2026-12-19. Dirección declara «Revisado. Conforme» (18 de diciembre, preview integrada) y confirma «pass» tras la revalidación; responde «Sí» a la aceptación definitiva, fast-forward de la rama de integración, reconciliación documental y sincronización de TRACK. No autoriza main, publicación o activación del contacto.

**Candidato aceptado e integrado:** [e7c7c3337795b68ace61e879ecf942b4b6499bc7](https://github.com/jcarmonabastida-pixel/TGCV/commit/e7c7c3337795b68ace61e879ecf942b4b6499bc7) (`web/pt1-6-conecta-001`, `web/integration-current-001`). Base previa `1b1b848eaf6f4e06351708eec7837afca5ce30df`: tres commits, cero divergencia, 21 archivos. Fast-forward efectuado y comprobado en GitHub sin nuevas Actions. El candidato conserva idéntica implementación visual a `0eb4b77bc59e775d823fcbb309ec447e342d004e` y a `0ea1d0c0fc186d77f92b2ed9725d222ba45e028b`, salvo la corrección de una prueba y ampliación focalizada del workflow. No se altera Libro, MOI, Playground, contenidos científicos ni dependencias/lockfile.

## Alcance aceptado

- Conecta `/conecta/` y `/en/connect/`, cinco bloques, Hero custodiado, cuatro iconos, equivalencia ES/EN y navegación localizada. Header, footer, Home, Investiga y Aprende enlazan correctamente. Reutilización de WEB-01 y Starlight en la única aplicación Astro.
- [Copy v0.1](../../../TGCV_WEB_CONECTA_COPY_v0.1.md) y [Experience v0.2](../../../TGCV_WEB_CONECTA_EXPERIENCE_v0.2.md), diseño y revisión humana conforme. La guía PT2.5 está anunciada sin enlace activo. Contacto exclusivamente visual, controles deshabilitados, sin formulario operativo ni recogida/envío. La activación exige canal monitorizado, condiciones de tratamiento PT2.6 y autorización específica.

## Evidencia técnica y dictamen

[Run 50374253147, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50374253147/attempts/1), modo conecta, SHA `0ea1d0c0fc186d77f92b2ed9725d222ba45e028b`: FAILURE por una aserción de test sobre fieldset disabled (18 casos). [Run 50412233496, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50412233496/attempts/1), modo conecta-limites, SHA aceptado: SUCCESS, seis casos por motor, español e inglés × tres resoluciones. Los logs de cada job acreditan modo, SHA, título, 18 PASS, 0 FAIL, 0 SKIP; el correctivo comprueba la propiedad nativa disabled y preserva todos los controles individuales de formulario, Hero, iconografía y navegación que seguían. No reescribir el resultado histórico FAIL. [Ficha y retornos](PT1.6.md).

| Cobertura | PASS previo | PASS revalidado | PASS consolidado | Pendientes | Omisiones previstas |
|---|---:|---:|---:|---:|---:|
| Unitarias | 6 | 0 | 6 | 0 | 0 |
| E2E | 402 | 18 | 420 | 0 | 21 |
| Accesibilidad | 180 | 0 | 180 | 0 | 0 |
| Total | 588 | 18 | 606 | 0 | 21 |

Consolidación legítima por identidad de implementación y demás pruebas (solo test y workflow cambiaron entre candidatos). Omisiones previstas del menú compacto en escritorio. Los tres motores y nueve configuraciones usan Libro ES/EN generado determinísticamente en preview aislada, instalación con lockfile, build, sandbox y evidencia de generación/informes. Inventarios remotos: nueve artefactos del run original y seis del complementario, disponibles al consultar; custodia privada independiente y descarga íntegra no acreditadas. No se ha repetido la regresión de 1.512 pruebas del corte histórico `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5` ni se certifica conformidad WCAG integral o promoción del Libro. Conservar reservas anteriores, sin reapertura de paquetes. Coste medido y esfuerzo real no disponibles; no se han usado créditos adicionales Codex Cloud.

**Dictamen:** PT1.6 aceptado definitivamente y cerrado, integrado por fast-forward verificado. TRACK debe pasar a Aceptado y cerrado, aceptación Sí, cierre WP, integración Integrada; recuperar también transiciones acreditadas omitidas en el corte anterior. No modifica main ni implica publicación. Siguiente actuación: PT2.5, guía bilingüe de contribución, seguida de PT2.6 corpus legal y mapa de enlaces, cada una previa admisión y autorización. PT1.7/F1 y regresión integral en su respectivo hito. Contacto no operativo.
