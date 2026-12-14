# DEC-WEB-DESIGN-REF-001-COR-001 · Home

[Comparación ES](ES.md) · [Comparación EN](EN.md) · [Matriz](matriz.csv) · [Barrido](barrido.csv) · [QA](QA.txt) · [Huellas](SHA256SUMS)

Base [ff73b0b1](https://github.com/jcarmonabastida-pixel/TGCV/commit/ff73b0b120c86f88f8871cf22ca1b75bffbdcda5). Decisión c4fab529. Candidato [159b177f9438c742e297cf45b60be25d7cc4191a](https://github.com/jcarmonabastida-pixel/TGCV/commit/159b177f9438c742e297cf45b60be25d7cc4191a) en web/design-ref-001, descendiente directo. Solo se modifican home.css y responsive.spec.ts.

## Diagnóstico

Con raíz de 16px, la regla previa exigía 1200px interiores. El contenedor común descuenta 40px por lado en escritorio y limita el ancho a 1240px. A 1152 y 1200 quedan 1072 y 1120. El navegador aplica 3+2 porque no se cumple la consulta. A 1280 y 1440 ya aparecía 5×1. La especificidad de la variante vence a la regla general cuando la consulta se activa. Desarrollo y producción coinciden en los puntos contrastados. No se conoce el ancho CSS, zoom o raíz exactos de la sesión de Dirección. [Observaciones originales](base.txt) y [contraste final](servidores.txt) muestran puerto, ruta, ventana y pares de ancho útil y número de filas.

## Criterio y composición

Se forzó 5×1 en memoria sobre la base de producción de 945 a 1200px útiles en pasos de 1px. Con 12px por separación y lado interior, se midieron las líneas de cada título, párrafo y enlace en ambos idiomas. Como criterio editorial local se eligieron máximos de tres, seis y dos líneas, respectivamente, con igual altura dentro de la fila y sin exceso. La última descripción inglesa de Práctica necesita siete líneas a 1065px y seis a 1066. Este último es el mínimo estable del ensayo para los dos grupos. Se revisó visualmente el límite y la distribución a 1152px. Es una decisión para estos textos, fuentes y motor.

El corte de 66,625rem equivale a 1146px de ventana en las condiciones medidas. Cada ficha mide (ancho útil − cuatro separaciones) / 5. Entre 1080 y 1200px útiles la separación crece de 12 a 18px y el relleno lateral de 12 a 16px. Se equilibran las etiquetas de enlace en la nueva franja. Sin cambios de tamaño, interletrado, copia ni jerarquía. Se retiene 3+2 de 1025 a 1145, 2+2+1 de 641 a 1024 y una columna hasta 640px. Las mediciones por ficha incluyen bordes y rellenos. El redondeo subpíxel puede variar entre columnas.

## Validación sobre 159b177f

52 vistas por versión, 26 anchos por idioma y 104 capturas de las secciones. Se midieron ancho, alto, filas, líneas, destinos, contenido, tipografía y reflujo. Sin exceso de página a escala normal ni con raíz CSS al 200 %. Sin palabras alfabéticas de cuatro o más letras partidas según rangos DOM a tamaño normal. A 1025px con raíz al 200 % persiste en ambas versiones exceso interno en algunos grupos del pie de hasta 21px ES y 6px EN, sin desbordamiento de página. Footer fuera del alcance. La extensión de imagen móvil de Home cubre el margen aprobado.

npm run validate correcto. Chromium local con sandbox, Playwright a 1152, 768 y 390px, navegación ES/EN, axe, filas, transiciones y Playground. Las cuatro omisiones son F34 en tablet y móvil porque las secuencias redimensionan desde escritorio. Sin certificación multimotor, de accesibilidad humana ni visual. AJ-01, AJ-04, AJ-05 y Explora permanecen intactos. Pendientes Dirección y A8, A9, A10 y A13.
