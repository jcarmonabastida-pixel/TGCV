# MOI-PROTO-08 · Auditoría de evidencias del 18 de diciembre de 2026

**Dictamen favorable con reservas para la aceptación funcional por Dirección.** Complementa [RESULT-001](MOI-PROTO-08-RESULT-001.md) y [RECON-001](MOI-PROTO-08-RECON-001.md). [Ejecución 50184050758](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50184050758), intento 1, modo moi, f81c125c1268813c1bddc37675ff15a5fb209042.

Se descargaron los seis ZIP y se comprobó su integridad CRC y SHA-256 frente a GitHub. Copia privada en archivos de Dirección, MOI-50184050758.zip con SHA256SUMS. Queda pendiente el depósito en TGCV-Evidence. Huellas de los originales renombrados sin cambiar sus bytes.

```
e5034c2e92e259fde30153f96c293f72c24f81dbb032a9696abb4de3e6f74ba5  axe-chromium.zip
996cc69ed57f6ea9f0df490d158e990ba4d7b6256c9f27d24915a076a0bce0b5  axe-firefox.zip
d72716125df4a2173da2ea16b9b341d64e49e822fb7c031d02d9057b59a9f28d  axe-webkit.zip
051e5f924d08bc98328ab97a75077e341060130a77913e4e345ba9fd0593cd98  e2e-chromium.zip
7e1f931dea50639698db10dd189d7b89cdc81f63b69b42bdb0e585edef2b328a  e2e-firefox.zip
9f99989a5d78d6ca189ece0120c3621441a0b50e2931463de3164e6c1279e635  e2e-webkit.zip
```

Los seis report.json internos confirman 10 E2E y 4 de accesibilidad en cada cruce de Chromium, Firefox y WebKit con escritorio, tableta y móvil. 90 + 36 = 126 superadas, cero inesperadas, inestables u omitidas. Revisión panorámica de 108 PNG en miniatura, sin anomalías evidentes a esa escala.

## Contraste

Los 144 JSON de axe 4.14.1 contienen cero violaciones y una regla color-contrast incompleta por análisis. Las 528 apariciones incluyen repeticiones entre estados y motores. Hay 216 flechas aria-hidden (nonBmp), 144 textos centrales con SVG de fondo (imgNode) y 168 botones moi-node (elmPartiallyObscuring). La clasificación serious corresponde a la regla pendiente. No implica 528 defectos confirmados.

Contraste calculado por luminancia relativa de pares de colores de referencia del componente y capturas. Blanco sobre #9C542F 5,64:1. #176B78 sobre blanco 6,16:1 y sobre #EFF5F6 5,59:1. Sobre #20262C, #83C9D0 8,17:1, #70BDC7 7,12:1 y #E1A17F 6,99:1. Los pares superan 4,5:1. Falta descartar localmente interferencias de líneas SVG con los textos y botones en los estados afectados. La revisión de paleta y miniaturas no certifica WCAG.

Se mantienen las reservas de RECON-001 y los 99 fallos externos al MOI del full previo. Propuesta de aceptación limitada al funcionamiento del prototipo, sin cierre del catálogo, integración, publicación ni PASS global.
