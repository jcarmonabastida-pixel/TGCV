# PT2.6-AUDIT-004 · Integridad acumulativa

Fecha 2026-12-19. Estado: primera pasada de ascendencia verificada; equivalencia de contenido pendiente. Base d828da84458d50fe493e7ea980727aba5fe25280, web/integration-current-001.

| Referencia | Resultado | Commits detrás |
|---|---|---:|
| 1681a66245285c8986d2c1c0aca7bb46357a3634 PT1.5 | Ancestro | 68 |
| 83e44905f52563cae8ac7c6f92c8417a3479df55 CTA | Ancestro | 9 |
| 87f72ce820c13250579e1ffb3c4acbaa9920f1ed PT2.3 final | Ancestro | 183 |
| df62fced7b1b48f1cb3ba0bc81266ab5831e740a PT2.4 | Ancestro | 83 |
| web/pt2-4-f2-f3-integrated | Ancestro | 72 |
| web/pt3-6-integration | Ancestro | 169 |
| web/moi-prototype-001 | Ancestro | 23 |
| b34891fcf06b29f32d3cc5ca3718ad8fdde203bc MOI | Ancestro | 23 |
| da0bd825df0569191341c118d7c602ac85b03403 Starlight | Ancestro | 328 |
| 33298f5fb3429af48699f4ab27467a8cac171de4 Starlight correctivo | Ancestro | 53 |
| web/pt2-5-contribution-001 | Idéntico | 0 |
| web/pt3-5-lot-04-starlight / 04f14de554ba375c7782974e406df8c1c020a5a6 | Divergente, 15 commits propios, 267 archivos en comparación | 326 |
| web/pt2-3-search-001; web/pt3-7-validation | 404 | No determinado |

Ascendencia no garantiza ausencia de regresiones posteriores. Contrastar TRACK y expedientes de aceptación, resolver divergencia por equivalencia editorial/funcional y recuperar SHA de PT3.7. No fusionar ramas históricas automáticamente. No modificar implementación, TRACK ni main. Demostrador F4: auditoría prospectiva separada pendiente.

## Reconciliación documental F3

TRACK confirma PT3.5, PT3.6 y PT3.7 aceptados y cerrados. PT3.5-CLOSE-001 (d37dc4842afd859e55748846555f604986f10d5a) identifica candidato definitivo bd2703f56eef731f6259af50137cf8b320cf0239, no el lote 04; alcance cinco fichas nucleares, siete síntesis, dos índices, 26 Copy ES/EN, 156 variantes SVG; QA 49964669647. Comparación con integrado: diverged, ahead=24, behind=326. F3-CLOSE-001 (c7041ae05ed964dab6f52f0fac9668db523bdccf) identifica candidato conjunto PT3.6/PT3.7 11dc2104de137a3dfe1b372f34c4f799add5b995, ancestro a 169 commits; QA 49973357754 y 49973357738 success según expediente. No es necesaria rama independiente PT3.7. Reservas ADMISSION-001 y FINAL-REVIEW-001, derechos de terceros y exclusión S07 de Pagefind vigentes. Pendiente cotejo de manifiesto selectivo y archivos finales, ausencia de regresiones; no declarar integridad total aún.

## Contraste de dictamen final y cambios posteriores

FINAL-REVIEW-001 f9ae7345904b740db05e6642b8d8485a05a249d2 acredita integración PT3.6 de 26 rutas y 156 variantes SVG, COR-001 Copy 24/24 y COR-002 KGFS ES/EN. Comparación 11dc2104de137a3dfe1b372f34c4f799add5b995..d828da84458d50fe493e7ea980727aba5fe25280: ahead 169, 144 archivos; coincidencias por nombres research/investig/evidence/evidencia/pt3: guías, índices, oportunidades ES/EN, investigate-content, página Investiga, pruebas y scripts book-sync. No se detectan en ese filtro fichas nucleares o síntesis directamente modificadas; no equivale a cotejo exhaustivo de manifiesto ni de SVG. REL-AUDIT-v0.6: 226 disposiciones editoriales (181 alcance editorial incluyendo reservas, 20 excluidas, 14 custodia, 11 retenidas). Originales y derechos de terceros no autorizados para redistribución; preservar reservas. Pendiente cotejo directo de árboles y manifiesto, sin repetir QA general.

## Resultado del cotejo directo de árboles · 2026-12-19

Informe PT26-AUDIT-004.txt recibido y leído íntegramente, SHA256 a9f289654e7ed489c5ea39800a7122372db3453cc1b803ee80607d7f6ffc747f. SHA PT3.5, PT3.6 e integración coinciden con referencias aceptadas. PT3.5→PT3.6: 159 idénticos, 50 añadidos, 252 eliminados, 26 modificados en filtro de investigación. Las 156 variantes SVG de research/editorial son idénticas en ambas transiciones. PT3.6→integración: 229 idénticos, 6 modificados (guide.md, index.md, opportunities.md ES/EN), cero añadidos/eliminados en filtro. El diff completo de web/src/content y web/public confirma ausencia de cambios en fichas y SVG de investigación tras PT3.6. Dictamen favorable de conservación del corpus F3 aceptado; divergencia histórica no justifica merge. No se ha cotejado cada eliminación histórica contra manifiesto individual ni contenido semántico de las seis modificaciones; no afirmar integridad exhaustiva de toda la web ni ausencia universal de regresiones. Conservar reservas F3. Próximo: inventario de licencias y especificación F4; pendiente JSON dinámico completo. Sin cambios de implementación, TRACK ni main.
