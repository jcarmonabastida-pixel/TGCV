# MOI-PROTO-08-COR-002 · Geometría y pulsación en el mapa Starlight

Fecha 2026-12-18 (CET). Base `96a270a817156c8bd2ce9ddaf16f54d50cbb8ec2`; candidato `125b58335c14b41d2be82bb9042cda9c5b7eb090`, rama `web/moi-prototype-001`. [Diff verificable](https://github.com/jcarmonabastida-pixel/TGCV/compare/96a270a817156c8bd2ce9ddaf16f54d50cbb8ec2...125b58335c14b41d2be82bb9042cda9c5b7eb090). Diagnóstico basado en [run 50176786046](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50176786046) y [resultado COR-001](MOI-PROTO-08-COR-001.md).

## Correctivo
- `web/src/components/moi/MoiConnectionMap.astro`: flechas decorativas directas del hub centradas y con ancho intrínseco (`justify-self:center;inline-size:max-content;pointer-events:none`). La rotación vertical responsive se mantiene; el área transformada no debe invadir otros controles. Sin cambios de catálogo, matching, selección, copy, Home o páginas no MOI.
- `web/tests/e2e/moi-qa.spec.ts`: el ensayo de geometría en los dos idiomas/temas verifica que las dos flechas permanezcan dentro del hub y no capturen eventos. Se conservan las pulsaciones reales de los 30 contextos: no se fuerza el clic ni se amplían los timeouts.

## Validación
- `node --check tests/e2e/moi-qa.spec.ts`: PASS.
- `npm run moi:check`: PASS.
- `npm run test:moi`: 121 PASS/0 FAIL.
- Integridad y recuperación remota del commit y los dos blobs: PASS.
- Astro check, Vitest completo, build final y Playwright del nuevo candidato: NOT RUN. Chromium local no ejecutable; no se dispone de validación de navegador del parche. COR-002 pendiente de revalidación hospedada.

## Alcance siguiente propuesto (pendiente de autorización de Dirección)
Añadir modalidad `moi` al workflow existente, exclusivamente en la rama candidata: ejecutar `tests/e2e/moi.spec.ts`, `tests/e2e/moi-qa.spec.ts` y `tests/a11y/moi.spec.ts` en Chromium, Firefox y WebKit, escritorio/tablet/móvil, ambos idiomas y temas conforme a los casos existentes. Mantener `full` sin modificación semántica, mismos controles SHA, sandbox, permisos y evidencias. No lanzar nueva ejecución sin autorización/despacho. Los 99 FAIL no MOI permanecen registrados y necesitan reconciliación/validación separada en las ramas vigentes. El resultado focalizado no constituirá PASS global. No se modifica main, no se activa ningún workflow nuevo y no se consumen créditos adicionales Codex.

No se repiten revisiones humanas ya confirmadas salvo regresión; PROTO-08 abierto hasta resultados.

## Autorización y preflight de fuentes — 2026-12-18 CET
Dirección autoriza la modalidad focalizada condicionada a la vigencia de las páginas. [PREFLIGHT-002](MOI-PROTO-08-PREFLIGHT-002.md) acredita por ascendencia las bases integradas F1/F2/F3 y última revisión Starlight, excluyendo material histórico no autorizado. Candidato de ejecución `f81c125c1268813c1bddc37675ff15a5fb209042`, árbol web `153c94647a244b281339738edfa9b68818d83c0f` idéntico a COR-002. Único cambio workflow existente, blob `9ee1e15525abc9a7cd685e108f10775b654f59f5`, modalidad moi preparada, estática y remotamente verificada. Pendiente despacho manual. Sin nueva alteración del código, main ni publicación; global FAIL preservado.
