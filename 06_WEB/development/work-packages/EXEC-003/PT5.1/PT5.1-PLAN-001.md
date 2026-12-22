# PT5.1-PLAN-001 · Candidata privada, manifiesto y acta integrada

Fecha: 2026-12-22. Dirección solicita abordar el último WP y disponer de una única web integrada para comprobar funcionalidad, navegación y experiencia, con Libro, Pagefind, corpus legal pendiente de datos y contacto aún inactivo. Referencia técnica base 862830e9b881dc13767c33edb1509bf907423f94, rama web/integration-current-001. Sin autorización de publicación ni traslado a main.

## Criterio y orden de ejecución

1. **Candidata privada**: derivación local aislada del SHA técnico exacto y fuente editorial ya admitida. PREVIEW_ONLY del Libro; corpus legal borrador visible solo en copia temporal, con aviso ES/EN; Pagefind y navegación integral habilitados. El modo privado exige señal explícita, no se puede confundir con build normal; noindex no es control de acceso, se sirve únicamente en localhost y no se comparte ni despliega dist. No se modifican las fuentes canónicas ni las ramas de código. Contacto inactivo, sin datos personales reales, envíos ni simulación engañosa.
2. **Manifiesto y comprobaciones**: guardar identidad técnica/editorial, parche privado, manifiesto del Libro, SHA256 de cada archivo de distribución, rutas y auditoría local de enlaces/anclas y recursos, avisos de compilación y npm audit completo y sin dev. Los resultados nuevos son solo de la copia privada; no se atribuyen a build ordinario o publicación. Reutilizar QA aceptada; no lanzar matrices masivas. Comprobar paridad ES/EN, navegación global/contextual, búsqueda, Lecturas, guía, MOI, demostrador y legal; revisar escritorio/móvil representativos. Revisión externa de enlaces no exhaustiva, no certificación WCAG.
3. **Recepción**: triage de hallazgos, corregir únicamente fallos materiales, conservar las reservas delimitadas, informe y acta PT5.1 para Dirección. No cerrar hasta autorización expresa. TRACK mantiene de partida 45/46, 193 registros.

## Procedimiento de carga

[Script reproducible PT5.1-PREVIEW-001.sh](PT5.1-PREVIEW-001.sh): se ejecuta en WSL desde un worktree limpio de la candidata integrada; crea un nuevo worktree temporal y manifiesto de revisión, no modifica main ni integración. Los ocho documentos conservan los marcadores de datos pendientes y únicamente se retira temporalmente la condición draft en la derivación. El guard del derivado exige TGCV_PRIVATE_REVIEW=1. La configuración original y los gates legales/editoriales se mantienen. No se carga ningún archivo privado en un servicio externo.

## Puertas posteriores, independientes del cierre de desarrollo

- **Legal y contacto:** completar datos de titular, dominio, proveedor, roles, privacidad/retención, contacto, textos y aprobación jurídica; inventarios, avisos, derechos y reservas R02–R08 conservados según PT2.6. Contacto R09: habilitación independiente, canal monitorizado, gestión segura, información y pruebas. No inventar datos.
- **Libro:** autorización editorial independiente de promoción de Parte I; Partes II/III excluidas. PREVIEW_ONLY actual no autoriza publicación.
- **Infraestructura:** dominio y alojamiento, seguridad, SEO (sitemap), rendimiento efectivo, revisiones pendientes y gate real de despliegue. Evaluar avisos npm y de Astro; no ejecutar npm audit fix --force.
- **Main:** futura decisión expresa de Dirección; contrastar divergencias y estrategia de integración y preservar trazabilidad. Promover código no equivale a permiso de desplegar; mantener bloqueos hasta habilitación expresa.

El objetivo de PT5.1 es cerrar el desarrollo y recepción integrada con reservas delimitadas; el cierre no equivale a afirmar que solo faltan los datos jurídicos ni que la web está lista para publicación. El alcance se ajusta al WP canónico (candidata, manifiesto, enlaces, paridad e independencia organizativa); la infraestructura pendiente bloquea publicación, no desarrollo previo.
