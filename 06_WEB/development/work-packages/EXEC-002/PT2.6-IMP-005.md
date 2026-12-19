# PT2.6-IMP-005 · Infraestructura de cumplimiento
2026-12-19. Implementación parcial en web/pt2-6-legal-001. Basada en AUDIT-006 y DEC-02. THIRD-PARTY-NOTICES.md 9ceffeb48dd9796506d33d97f16fb8bf9ff85500; LICENSES/README.md 6b8ade7b01efaac1e69d8bd652b18bed7bd688ac; licensing/inventory.json 0a8c45794837fde952b4177b602ca17bfe0576ea; licensing/check-release.mjs ed60b7bccdfe02a1360ccc8a7b09fe87831f893d. Verificados por lectura remota. Inventario inicial cuatro componentes, no exhaustivo. Control ejecutable node licensing/check-release.mjs desde web; previsto fallo mientras pendientes. No ejecutado ni integrado en Actions. Recuperar avisos exactos de node_modules y upstream, clasificar bundles y activos, incorporar F4, aprobar derechos, enlazar avisos definitivos y conectar gate al workflow de publicación. No licencias globales ni concesión efectiva. IMP-005 en curso. No main, TRACK, contacto ni publicación.

## Recuperación de avisos
Script web/licensing/collect-notices.mjs, commit fed8e92ed195f4b7bf4ea1345c143edba47d6798, verificado remotamente. Lee lockfile y avisos originales de raíz de paquetes instalados, conserva bytes y SHA256, genera manifest. No ejecutado; no cubre avisos anidados ni atribución de bundles. Ejecutar en clon aislado con npm ci y devolver ZIP de evidencia para revisión. No publicar automáticamente.

## Recepción de evidencia
PT26-NOTICE-EVIDENCE.zip SHA256 5107107df295165977ebd3033098c984c5606968f94eb96467861348551ce37c. Lock SHA256 declarado f9f80a37b12b8446ddd5a6e39ec4dc2f0edc060b26f970fd4d15136a4ca6d7be, pendiente cotejo remoto. 653 entradas, 571 instaladas, 541 con avisos, 30 instaladas sin avisos, 82 no instaladas, 224 textos únicos; hashes de todos los avisos referenciados comprobados sin discrepancias. KaTeX 0.16.22 LICENSE MIT, Khan Academy y otros contribuyentes 2013-2020, SHA256 766ccc1f306c885aa45542a9846bbd0a505b27a0374f146778171c2254ce18e3. Fontsource IBM Plex Sans 5.3.0 LICENSE OFL-1.1, IBM Corp 2019, SHA256 d0283623ef57e722fd0eb688a8041589670c608ab780cd3612d06ba6f153d3fd. Pagefind 1.6.0 y @pagefind/default-ui y linux-x64 sin aviso raíz; mark.js no entrada independiente. Recuperar avisos upstream y bundle, clasificar distribución. ZIP recibido y analizado localmente, no custodiado en GitHub; textos íntegros aún no incorporados a LICENSES. Sin declaración de cumplimiento. IMP-005 en curso.

## Incorporación de avisos originales
ZIP reabierto y hash confirmado. KaTeX 1107 bytes, blob 37c6433e3bedca7a97e08fe35d98582a5f7bac0c, commit 5f6206788afe8e865fbd6266cbeaedd3a9c468f5; IBM Plex Sans 4429 bytes, blob 2ae8ef3cc4a742c2ac6046175e04704fc5e2b58e, commit 940c1eb9ca317ed67b43f24cea4c8104d1e3d403. Ambos blobs Git calculados sobre bytes originales del ZIP coinciden con blobs remotos. Inventario 3cd26ae040380a46cf5977db67d95d5fdead614f, avisos b12906dfbcbec4cac800edab82d57043753e56a3, README 64055541bb0de0e04f7383ebc10a87148b359dc7 actualizados y verificados. Revisión distribución sigue pendiente, Pagefind/mark.js pendientes, sin aprobación de publicación. IMP-005 en curso.

## Consolidación avisos prioritarios
Avisos Pagefind y mark.js incorporados (fb452a96, 2be41322). Inventario 296237122663e4c179e15e507cf21ed23ac9c948, notices 4d55452897cae146b9231fb917bfdf81c970f7e1, gate 471e993a07de2d689c5dd278d080bb1d837e1a7a. SHA256 y URLs de evidencia incorporados; gate comprueba hashes al ejecutarse. Pendiente ejecución, integración Actions y clasificación completa. No aprobación de distribución.

## Automatización auditoría licencias
Workflow manual .github/workflows/tgcv-web-license-audit.yml commit 772b9947750ff03843fbdaeb71315f3ded777652; script web/licensing/audit-distribution.mjs commit 8bf1315460846703223aa2292a75487f993d1afe. Lectura remota verificada. Build único, inventario dist, hashes avisos, detección cabecera WASM y candidatos comprimidos, prueba bloqueo esperado y artefacto. No atribuye automáticamente bundles ni dependencias WASM. Pendiente dispatch y revisión; no conectado a publicación. No cierre ni main.

## Recepción técnica run 50441999808
Workflow registrado adaptado en 228fee3da486c3ea99ee637634e734652cb0f3f2, modo license-audit. API GitHub confirma audit success (12 pasos), browser skipped, SHA exacto. Build, comprobación integridad y bloqueo esperado PASS. Artefacto tgcv-license-audit ID 17290997650, 327930 bytes, digest sha256:5f457d39889a56e78799185a7202121319c7dbc4c0df04848c45f5064b8b7ad7. Pendiente descargar e inspeccionar contenido; no cierre ni autorización de publicación.

## Recepción e inspección del artefacto 17290997650
ZIP SHA256 5f457d39889a56e78799185a7202121319c7dbc4c0df04848c45f5064b8b7ad7 coincide con GitHub. Lock SHA256 f9f80a37b12b8446ddd5a6e39ec4dc2f0edc060b26f970fd4d15136a4ca6d7be coincide con auditoría anterior. 851 archivos dist: 563 SVG, 107 fuentes, 74 HTML, 34 JS/CSS, 62 recursos de búsqueda, 11 otros. 224 textos únicos con hash de nombre verificado. Tres candidatos comprimidos Pagefind en/es/unknown, 59758/59538/55386 bytes, sin cabecera WASM directa; artefacto contiene inventario, no binarios, por tanto descompresión y atribución transitiva pendientes. Gate rechaza inventario no aprobado y cinco condiciones pendientes; avisos marcados pendientes de revisión de distribución, no fallo de integridad. No cierre jurídico ni publicación. Pendiente clasificación bundles y reservas F4.

## Matriz de reservas propuesta
Véase [PT2.6-RESERVES-001](PT2.6-RESERVES-001.md). Pendiente aprobación explícita de Dirección; sin cierre ni modificación del gate.

## Diagrama de aceptación progresiva

![Arquitectura de aceptación progresiva PT2.6](PT2.6-PROGRESSIVE-ACCEPTANCE-001.svg)

Fuente canónica: [SVG](PT2.6-PROGRESSIVE-ACCEPTANCE-001.svg). Representa la propuesta de puertas y reservas de PT2.6-RESERVES-001; su custodia no implica aprobación, cierre ni autorización de producción.

## Decisión de Dirección — 2026-12-19
Aprobación expresa de la matriz y arquitectura de aceptación progresiva. IMP-005 aceptado y cerrado técnicamente con reservas R02–R09 trasladadas a sus hitos; R01 resuelta por run 50441999808. Autorizado inicio IMP-006. Sin autorización de publicación, activación de contacto ni modificación de main. TRACK pendiente de reconciliación canónica al cierre correspondiente.
