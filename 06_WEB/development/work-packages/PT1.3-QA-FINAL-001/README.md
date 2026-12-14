# PT1.3-QA-FINAL-001 · Solicitud de autorización

**Estado NOT RUN.** Dirección acepta el correctivo PT1.3-COR-001 mediante [DEC-WEB-PT1.3-COR-002](../../TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md). PT1.3 permanece pendiente de aceptación integral. Esta preparación no autoriza despacho, reintento, modificación del candidato, publicación, despliegue, integración ni cierre.

[Expediente humano con 18 capturas](REVISION.md) · [Ficha de revisión](revision.csv) · [Inventario por proyecto](cobertura.csv) · [Contrato PT0](../../technical/TGCV_WEB_BROWSER_VALIDATION_CONTRACT.md)

## Decisión solicitada

Autorizar, si procede, **un solo despacho manual en modo full**, sin reintentos, para el candidato y la revisión de infraestructura siguientes. El operador debe detenerse si difieren las referencias, no se acredita acceso y coste, se reducen protecciones o no se puede custodiar el resultado.

| Campo | Valor verificado o propuesto |
|---|---|
| Repositorio y workflow | jcarmonabastida-pixel/TGCV · [TGCV Web Browser Validation](https://github.com/jcarmonabastida-pixel/TGCV/actions/workflows/tgcv-web-browser-validation.yml) · ID 445678261 · activo en la consulta de preparación |
| Definición existente | [.github/workflows/tgcv-web-browser-validation.yml](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/.github/workflows/tgcv-web-browser-validation.yml) |
| Evento y ref del workflow | workflow_dispatch · refs/heads/main como referencia de lectura de la definición existente. No se escribe en main |
| SHA esperado del workflow | d717c36831c7a203ec7cdc15c79bc23351f36e63 |
| Blob Git y SHA-256 del YAML | 29a1e220082fc8131916c68f241b215b72f16c30 · 1a734df9a70484e5811f48f8d1974861c2e1b4de162bb90850856a25c565543d |
| candidate_branch | web/pt1-3-investiga |
| candidate_sha | [9a19809774dcf6d35ccd01e0b5216b15d0dfcaeb](https://github.com/jcarmonabastida-pixel/TGCV/commit/9a19809774dcf6d35ccd01e0b5216b15d0dfcaeb) |
| Árbol del candidato | 5603f705bf9e8623a47ce271bc39adf367a7e27c |
| mode | full |
| Run / intento / resultado | Sin asignar. No se ha despachado |

La rama candidata aporta código, pruebas y scripts de sandbox. No contiene el YAML permanente. El workflow obtiene la rama por nombre y exige que HEAD sea exactamente candidate_sha antes de ejecutar su código. El árbol debe comprobarse por separado. El SHA del run identifica la infraestructura, no sustituye al SHA de la aplicación.

## Recuperación de PT0 y viabilidad

El [run histórico 48833531571, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1) consta como success sobre b77a2f8e169aa7adc503778dd464888b600fd81b. El blob de su workflow es idéntico al actual. La [línea base](../../TGCV_WEB_TECHNICAL_BASELINE.md) acredita 330 E2E y 51 de accesibilidad favorables y 42 exclusiones sobre 8f7ced8950c7d56b567f3ddc253e2acece273ddc. Se comprobó igualdad Git entre aquel candidato y el actual en .github/scripts, web/package.json, web/package-lock.json y web/playwright.config.ts. La aplicación y la suite han evolucionado. No se extrapola el resultado de PT0.

- Ubuntu 24.04 hospedado, un job browser de 30 minutos, contents: read, acciones fijadas por SHA, checkout sin persistir credenciales. Node 22.23.5, npm 10.9.9, npm ci estricto con opcionales, Playwright 1.65.2, axe 4.14.1. Lockfile SHA-256 ffaa80f809daa5b58f1c83402fb18488af12c5f6bbc8eac1424b376acbd68da8.
- Instalación oficial de los tres motores con dependencias. Chromium 159.0.8154.6, revisión 1255, acorde con el manifiesto. Script [.github/scripts/tgcv-chromium-sandbox.sh](https://github.com/jcarmonabastida-pixel/TGCV/blob/9a19809774dcf6d35ccd01e0b5216b15d0dfcaeb/.github/scripts/tgcv-chromium-sandbox.sh) blob 8f8e443048db008cd23f3f713d5598bd865b119c. Verifica hashes, perfil temporal AppArmor de ruta exacta y limpieza. Mantener chromiumSandbox, ejecutable verificado y setpriv --no-new-privs. La sonda de recalificación existe y no es una etapa automática del modo full.
- Comprobar antes del futuro despacho el permiso del operador para Actions, políticas vigentes, ausencia de ejecución duplicada, disponibilidad y coste autorizados, acceso a dependencias, subida y recuperación de artefactos. El endpoint administrativo de permisos de Actions respondió 403. El estado activo del workflow no acredita permiso para despachar. Revalidar SHA, árbol, blob, entradas y contrato justo antes y después del despacho. Ante deriva de main detener y elevar aunque el nombre coincida.
- El presupuesto de 30 minutos incluye instalación, compilaciones, ambas suites, carga y limpieza. Hay 801 casos enumerados frente a 423 históricos. No se garantiza que quepan. Si hay timeout, conservar lo recuperable, registrar cobertura parcial y solicitar nueva decisión antes de dividir en e2e y a11y o reintentar. No aumentar el límite ni cambiar el workflow.

## Cobertura prevista

Se enumeraron las suites con Playwright --list en el checkout limpio, sin iniciar navegador, servidor ni Actions. Configuración de un trabajador, cero reintentos, 30 s por defecto por prueba, excepciones declaradas en cada spec y preview local en 127.0.0.1:4322. Funcional y responsive se ejecutan juntos. El modo full intenta accesibilidad también tras fallos E2E si se preparó el sandbox y no se canceló el job.

| Motor | E2E | Accesibilidad | Exclusiones previstas E2E / a11y | Aplicables previstos | Resultado |
|---|---:|---:|---:|---:|---|
| Chromium | 225 | 42 | 17 / 1 | 249 | NOT RUN |
| Firefox | 225 | 42 | 17 / 1 | 249 | NOT RUN |
| WebKit | 225 | 42 | 17 / 1 | 249 | NOT RUN |
| Total | 675 | 126 | 51 / 3 | 747 | Sin ejecución |

Cada motor combina 1440 × 900, 768 × 1024 y 390 × 844. Por proyecto se enumeran 75 E2E y 14 a11y. En escritorio no aplican nueve casos del menú compacto F18–F26 ni A04. En tableta y móvil F33–F34 de Home ES/EN se omiten porque sus secuencias dinámicas ya recorren anchos una vez por motor. Conciliar cada exclusión con el título y el proyecto. Ninguna omisión equivale a PASS.

| Control | Alcance efectivo y límite |
|---|---|
| Home ES/EN | Carga, acciones, menú, teclado, cambio de idioma, Playground, axe, control positivo y restauración en fixture. Los casos específicos de Home ES se complementan con la suite bilingüe. F34 recorre de 320 a 1440 px, incluidos 639/640/641 y 1023/1024/1025 |
| Explora ES/EN | Entrada desde Home, títulos, imagen, figuras, controles, ancla, ausencia de desbordamiento, selector, retorno L1 y axe. La inspección del contenido de figuras y la comparación visual siguen siendo humanas |
| Investiga ES/EN | Entradas desde Home y Explora, estado activo, siete títulos, hoja, figuras, ancla y alternancia. Se comprueban 320, 390, 639, 640, 641, 767, 768, 769, 1023, 1024, 1025 y 1440 px, incluidos los dos tríos centrados |
| Literalidad | investigate-copy.spec.ts compara SHA-256 de 54 unidades y 11 textos gráficos por idioma con [Copy v1.0](https://github.com/jcarmonabastida-pixel/TGCV/blob/d122286f0bbda34a65517da5a5ad3d7c6f05ab84/06_WEB/TGCV_WEB_INVESTIGATE_COPY_v1.0.md). Se exige un único enlace en el cuerpo y ninguna interacción simulada en artículos |
| Salto y navegación | keyboard.spec.ts cubre las seis rutas en nueve proyectos. Tab, indicador visible, Enter al main y Tab al primer enlace. Verificar además retorno al monograma, idiomas, foco y menú compacto |
| Footer transversal | footer.spec.ts mide geometría relativa antes de aislar el pie y compara PNG normalizados de Explora e Investiga contra Home del mismo idioma, motor y ventana. No sustituye a la comparación contra la referencia histórica ni a la inspección de la página completa |
| Accesibilidad | axe y verificaciones funcionales existentes. Examinar también resultados incompletos y evidencias manuales. La suite no certifica WCAG 2.2 AA ni genera una galería de éxitos |

**Dependencias de navegación.** Métodos y evidencia quedan vinculados a la futura arquitectura científica y expedientes Starlight. Aprende y Experimenta dependen de destinos propios. Conecta requiere una guía con cuestiones abiertas, estándares y canal operativo. No se habilita ninguna ruta por inferencia. Verificar pertinencia, equivalencia ES/EN y autorización antes de activar. Mantener separadas profundización y contribución.

## Custodia y decisión posterior

1. Registrar repositorio, workflow ID, ref y SHA reales, blob, rama, SHA y árbol del candidato, inputs, autorización, operador, tiempos UTC, runner, versiones, run_id, run_attempt y URL del intento. Cruzar el resumen de checkout, logs y API. Si se ejecutó otra revisión, no atribuir los resultados al candidato.
2. Recuperar sin demora los artefactos **playwright-e2e-RUN_ID-RUN_ATTEMPT** y **playwright-a11y-RUN_ID-RUN_ATTEMPT**. Sustituir los dos sufijos por los números reales. Retención configurada de siete días. La carga está condicionada a ejecución de cada suite y ausencia de cancelación. Conservar ZIP originales, HTML, test-results, trazas y capturas de fallo, logs, resumen y prueba de retirada del perfil. Comprobar informes legibles, ID, tamaño, SHA-256 de cada ZIP frente al digest de GitHub y manifiesto interno. Registrar ausencias sin reconstruir datos ficticios.
3. Asociar resultados, exclusiones y acta humana al mismo par run/intento. Identificar las capturas previas por su SHA y origen local. Conservar incluso fallos y resultados parciales por separado. Custodia privada autorizada en TGCV-Evidence, ruta propuesta PT1.3-QA-FINAL-001/9a19809774dcf6d35ccd01e0b5216b15d0dfcaeb/RUN_ID/RUN_ATTEMPT/. Verificar permisos de transferencia, acceso restringido y recuperación independiente antes de considerar custodiado. Sin transferencia en esta preparación. No exponer trazas, credenciales ni datos de usuarios en el repositorio público.
4. Informar PASS, FAIL, BLOCKED o NOT RUN por motor, suite y vista. No aceptar omisiones imprevistas, discrepancias de identidad, fallos de seguridad, informes incompletos ni regresiones sin resolución. Elevar el expediente a Dirección. No se inicia corrección autónoma ni reintento. AJ-01 a AJ-05 siguen aprobados. A8, A9, A10 y A13 permanecen abiertas.
