# Informe de preparación · 13 de diciembre de 2026

**PT1.1-COR-QA-COMP-001 · intento preparatorio 1.** Acuse del mandato directo de Dirección. No existe ficha con número de versión adicional. Sin run, intento hospedado, jobs, resultados de navegador, trazas ni certificación. No se ha modificado el contrato de aceptación.

## Verificaciones realizadas

- Candidato, padre y árbol comprobados. Dos exportaciones aisladas, instalación local sin red desde caché y descubrimiento sin abrir un navegador. 55 archivos de web cotejados con sus blobs y modos antes y después. El checkout conserva HEAD y estado limpio. Una mutación de Brand.astro exclusivamente en una tercera copia produjo STOP.
- Node 24.22.3 y npm 11.19.1 en Cloud. 560 paquetes instalados. En el segundo montaje se ejecutó prepare.sh con npm en modo offline y opciones estrictas. La versión hospedada prevista es distinta. Se debe repetir el cotejo antes de abrir navegadores en el runner. No se ha probado el perfil AppArmor ni el entorno Ubuntu hospedado en este encargo.
- Sintaxis de JS y shell, carga de Playwright y axe, pruebas sintéticas con Python y Pillow. La puerta de hosted.sh rechazó ejecución local. El colector aceptó un inventario sintético completo y rechazó motor falso y ausencia de un caso. El contraste detectó un desplazamiento artificial de 14 px y una alteración de un píxel. Estos ensayos no demuestran el comportamiento del navegador ni el formato real de los artefactos futuros.
- Igualdad de listados entre montajes y con CI=true. Playwright enumeró 531 casos históricos en 8 archivos y 234 complementarios en 1 archivo. El listado histórico coincide por proyecto, archivo, título y multiplicidad con la recepción de QA-002. Se contrastaron 477 resultados anteriores aprobados, 54 exclusiones con motivo y 51 entradas axe. Se verificaron los 18 PNG originales contra el ZIP aprobado y su anchura. Las nuevas capturas y comparaciones reales siguen pendientes.
- El preflight encontró el workflow manual activo y su blob esperado. No se crearon ramas de implementación ni coordinación. Sin cambios en .github, main o el producto. Las ocho reglas push de la revisión documental se limitan a otras ramas o rutas. No había PR abierto desde esa rama. Lectura de hooks HTTP 403 y consulta de instalación HTTP 401 por requerir JWT. Sin ampliación de permisos. No se garantiza aún la ausencia de eventos sobre una variante de workflow inexistente.
- Clasificación pública del procedimiento, fuentes QA, matriz y huellas. Los originales, listados detallados derivados y referencias visuales permanecen privados. Consulta de tracking por el corte remoto. No se acredita revisión humana del visor.

## Huellas reproducibles

| Evidencia | SHA-256 |
|---|---|
| Playwright --list histórico | 3aa869b4453d53ee638b3127f38d1f20b5b73b645aa4aaf404ccab1a9a6f915f |
| Playwright --list complemento | 2e879e60c8b8088522497760aa198104a183cf11df0f15b0980bf9df979bb358 |
| history.csv derivado privado por baseline.py | dc23ae40262109389ef3c0fb284ec942a0fcf3c0069efd704f221387c7ee6ebd |

## Decisión pendiente

Resolver el diferimiento de Starlight ES, el plan humano para zoom, lector de pantalla e iOS y la autorización específica de la variante manual aislada. Someter el diff de infraestructura a revisión y verificarlo antes de liberar el intento. El STOP sigue vigente. La referencia y la variante no se han creado. No se solicitan permisos permanentes. Sin API de pago. Tiempo activo y humano sin telemetría separada. Estimación restante de preparación de infraestructura y revisión de artefactos, 1–2 h de agente y 1–2 h humanas, más cola, ejecución, acceso a dispositivos y decisión de Dirección. No se revisa el plan base.

## Revalidación de preparación · 13 de diciembre

Se reprodujeron las huellas de los listados y del histórico desde el anexo bcd36cc238ffb51384f6aed02a5dfd7132b77e1d. La preparación del sandbox requiere leer el manifiesto Playwright desde la exportación web. Se precisó el procedimiento y se añadió una comprobación preventiva de directorio, script y versión. Otro montaje limpio con CI=true confirmó 55 blobs, 531 y 234 identificadores y la pareja 1255 / 159.0.8154.6. El control rechazó el directorio incorrecto. Sin instalación de motores ni activación del perfil. Sin cambios en escenarios, expectativas, referencias o alcance del STOP.
