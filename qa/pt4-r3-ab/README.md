# Recepción técnica · R2-FID-003 v0.1

Rama candidata `web/pt4-demostrador-integrado-r3-ab`. SHA técnico `6e2b6b29d2ecbcc67ac9ffa8771d3f0c1fe6b068`. Árbol web `e7eb293137b8714102517cd060383cd3985f304b`. La entrega documental corresponde al commit que contiene este expediente. La base autorizada fue `30ec83a77cab9d5d15118a2b466a45935c2e43a4`. Los criterios y las fuentes de admisión se consignan con sus cortes. [Admisión y presupuesto](ADMISION.md) · [Control A](CONTROL-A.md) · [Commits](evidencias/commits.txt) · [Diff de producto y validación](evidencias/diff-web.txt)

## Alcance entregado

| Hito | Resultado y mecanismo reutilizado |
|---|---|
| A · Diseño y espacio de trabajo | Banda de sesión y orientación VALUE compactas, herramientas separadas y tres composiciones. A1–A8 abre su editor existente en el área principal con retorno de foco y conservación de borradores por artefacto. Detalle técnico con JSON, archivos y formalización. Etiquetas públicas ES/EN, etapas computacionales y procedencia técnica sin hipervínculo interno. Estados vacíos con orientación y operaciones dependientes de datos indisponibles deshabilitadas. |
| B · Representación e inspección | Grafos con dimensiones calculadas para los nombres, etiquetas de aristas separadas y flechas direccionales recortadas al contorno. Zoom y alternativa estructurada. Cinco vistas VSM tipadas, selector VSM/Sistema/TGCV y lectura contextual. Comparador actual/deseada con posiciones estables en elementos comunes y diferencias del modelo. Comparador de escenarios y resultados visuales de acceso local, alcance exhaustivo y candidatas con la semántica del motor existente. |

La identidad de los blobs del Store y el coordinador y la del árbol computacional coincide con la base. También coinciden las fuentes de casos, los contratos, los módulos de replay y el lockfile. Las nuevas pruebas reutilizan los oráculos ya versionados, las operaciones existentes y la compilación reproducible del sitio. FC10 sigue diferida. CLINIC conserva su procedencia ficticia y su formalización pendiente. C+D siguen reservados para un mandato posterior. [Paridad y recuperación de casos](evidencias/paridad-y-copias.json) · [Vigencia y consulta asíncrona](evidencias/vigencia.json)

## Evidencias y matrices

Actions concluyó correctamente sobre el SHA técnico. Pasaron 132 pruebas de navegador en Chromium, 108 en Firefox y 108 en WebKit. Vitest registró 61 pruebas, incluidas las 32 focalizadas del demostrador, y pasaron 122 pruebas MOI y 36 del generador del libro. La concordancia O01–O07 y las pruebas de replay de navegador pasaron. El barrido Q27 cubrió sus 24 configuraciones. Las comprobaciones inconclusas de axe siguen en el resumen y en el informe original.

El ZIP comparativo de AB conserva 52 capturas. Las 16 de control A están en su propio corte. También se conservan ocho PNG de Q27 correspondientes a 320 y 1024 px, y las huellas de las 24 combinaciones del informe Chromium. En CLINIC ES claro a 1440 px, el inicio del grafo de Modelizar/Esencial pasó de 975 a 735 px. Las 12 entidades comunes de Actual y Deseada conservaron la posición en ES y EN. Las seis muestras VSM de cada idioma en el candidato conservaron los nombres dentro de sus nodos y no registraron colisiones de rótulo con nodo en la comprobación geométrica. El desbordamiento de texto se midió sobre las etiquetas nuevas del candidato. Las capturas base conservan el estado equivalente y, cuando se abrió el inspector mediante el teclado en el candidato, ese paso adicional se registra como tarea.

- [GitHub Actions del SHA de recepción](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50628602768) · [Oráculos focalizados](ORACULOS.md) · [Libro PREVIEW_ONLY](evidencias/libro.json)
- [Capturas e índice de configuraciones](indice-capturas.csv) · [Mediciones AB](evidencias/AB/comparacion.json) · [Estadísticas A](evidencias/A/comparacion.json) · [Q28 Chromium](evidencias/q28-axe-resumen.json)
- [113 observaciones HV con sus FID de origen](HV-FID.csv) · [63 FID y delta A+B](FID-delta.csv) · [Recuento de cobertura diferencial](evidencias/cobertura.json)
- [Recepción R2 y matrices históricas](../pt4-r2/README.md) · [254 requisitos](../pt4-r2/requisitos.csv) · [40 FC](../pt4-r2/capacidades.csv) · [Q01–32](../pt4-r2/grupos-qa.csv) · [CAS](../pt4-r2/CAS.csv) · [VIS](../pt4-r2/VIS.csv) · [ACC-D](../pt4-r2/ACC-D.csv) · [Controles humanos](../pt4-r2/ACC-humana.csv)

La matriz histórica conserva sus siete FID PASS técnico. El delta distingue PASS con evidencia del criterio ejecutado, PARTIAL si la prueba focalizada cubre solo parte del criterio y NOT RUN cuando el alcance carece de ejecución diferencial. Las imágenes de Dirección permanecen referidas por su índice original. Las capturas nuevas proceden de Chromium con fixtures sintéticos o ficticios.

## Revisión humana y custodia

Ejecutar el build integrado en WSL con la Parte I ES/EN en PREVIEW_ONLY. La lista de tareas cubre composición, navegación, lenguaje, cinco mapas, grafos, actual/deseada, modos, profundidad y accesibilidad. La revisión de densidad y legibilidad gráfica con ampliación, lector de pantalla y táctil sigue pendiente. La aceptación corresponde a PT4.11. [Guía WSL](WSL.md) · [Tareas de revisión humana](REVISION-HUMANA.md) · [Custodia reproducible](custodia.md)
