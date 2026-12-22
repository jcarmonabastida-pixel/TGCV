# PT2.8 · Lecturas iniciales ES/EN

Fecha: 2026-12-22. Estado: candidato editorial para revisión de Dirección; no aceptación ni integración final. Dirección propone dos o tres lecturas iniciales en Aprende antes del cierre final y solicita una sección separada de Starlight, similar a un blog, si es sencilla de implementar. Se mantiene la WBS existente de 46 WP.

## Diseño

- Web principal y SiteLayout existentes (cabecera, pie, tema claro/oscuro, selector ES/EN y tokens TGCV); no nuevo motor de blog, no dependencia nueva, no cambios de Starlight, sin menú global nuevo.
- Índice ES `/aprende/lecturas/`, EN `/en/learn/readings/`; tres artículos independientes por idioma, rutas localizadas y correspondencia directa al cambiar de lengua.
- Aprende presenta las tres lecturas con enlaces y activa el CTA de índice ya previsto. Los artículos enlazan a fundamentos o demostrador/guía cuando procede; navegación de retorno y otras lecturas.
- Primera colección sin fechas de publicación ni atribuciones inventadas; sin comentarios, suscripciones, RSS ni CMS. Las lecturas son textos originales divulgativos, no publicaciones científicas ni evidencia empírica.

## Primer lote propuesto

1. Más allá de optimizar: transformar sistemas / Beyond optimisation: transforming systems.
2. El espacio de lo posible / The space of possibilities.
3. Construir valor en sistemas cambiantes / Building value in changing systems.

Los ejemplos de organización, Diamond y formación son hipotéticos. Separar transformación, accesibilidad, trayectoria, ejecución y valor contextual; la Inteligencia Transformacional es hipótesis de investigación y VALUE un marco en desarrollo. Enlaces a conceptos canónicos existentes. Revisión humana editorial ES/EN pendiente.

## Candidato y validación

Base consolidada `cc7a619746626fa142627fc7774f57032315dd12`; candidato `web/pt2-readings-001` en `34d86d81d5975785d823502b1581a3adee21785e`. Prueba focalizada `tests/e2e/readings.spec.ts`, modo `readings`, Chromium escritorio y móvil en ambos idiomas, compilación con libro PREVIEW_ONLY, rutas, selector de idioma por artículo, enlaces, foco, desbordamiento y axe del contenido. Sin ejecutar todavía. No repetir pruebas de R6 ni batería general. Revisar visualmente tableta y modo oscuro en revisión humana. Integración y aceptación final requieren conformidad. PT2.8 y PT5.1 permanecen pendientes.


## Refinamiento de Lecturas · 2026-12-22

El run [51069794047](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51069794047) concluyó PASS para el candidato anterior 34d86d81. Dirección considera favorables los textos y el estilo; solicita metadatos de blog y una introducción más amplia para admitir casos de uso, aplicaciones, experimentos y novedades. Correctivo focalizado en 5901363ae43ab8fa5c08b7f8f540394496aa4126: tipo, fecha de edición real, minutos estimados por idioma, autor y publicación opcionales solo si acreditados; metadatos en teasers y artículo. No se reescriben los cuerpos de las lecturas ni se altera la ruta. Pendiente revalidación focalizada y confirmación de los cambios; no integración ni aceptación final del candidato aún.

Candidato [5901363a](https://github.com/jcarmonabastida-pixel/TGCV/commit/5901363ae43ab8fa5c08b7f8f540394496aa4126); pendiente de revisión final e integración; no publicación.


## DEC-WEB-LECTURAS-CLOSE-001 · 2026-12-22

Dirección considera conformes las lecturas, el estilo, la navegación y los metadatos, y condiciona la conformidad definitiva de la página a que la introducción de la portada aproveche el ancho útil de página. Se ejecuta exclusivamente ese cambio en [38f31802](https://github.com/jcarmonabastida-pixel/TGCV/commit/38f3180258319b301594fc4e8bcec35776d30b35): se elimina `max-width: 48rem` de `.index-heading` sin cambiar el límite de ancho de los artículos, el texto, las rutas, tarjetas, metadatos ni el resto de la web. Cotejo de diff: un archivo, una línea eliminada y sustituida por una, 0 commits divergentes. Condición documental satisfecha; Dirección autoriza integración definitiva. PASS de las cuatro pruebas de Lecturas ES/EN escritorio/móvil [run 51074994193](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51074994193) corresponde al SHA 5901363ae43ab8fa5c08b7f8f540394496aa4126; no se atribuye ese PASS al ajuste CSS posterior ni se repiten pruebas automatizadas por el cambio tipográfico. Sin publicación ni main.

Dictamen de Dirección: «Hecho ese cambio, daríamos por buena la página de Lecturas, procederíamos a actualizar la documentación canónica para que no haya regresiones y realizaríamos su integración.» Se satisface el cambio prescrito, se reconcilian maestros y se autoriza fast-forward a la rama consolidada desde cc7a619746626fa142627fc7774f57032315dd12. Verificación remota de integración a registrar en retorno.


### Integración definitiva ejecutada y verificada

Rama receptora `web/integration-current-001`: antes `cc7a619746626fa142627fc7774f57032315dd12`; después `38f3180258319b301594fc4e8bcec35776d30b35`. Comparación previa: 3 commits por delante, 0 por detrás, únicamente 11 archivos del alcance Lecturas y su comprobación focalizada. Fast-forward sin force; comparación posterior idéntica (0/0). Rama `main` conserva `d717c36831c7a203ec7cdc15c79bc23351f36e63`. Lecturas aceptada e integrada; estados pendientes anteriores se consideran históricos. [Maestros reconciliados](https://github.com/jcarmonabastida-pixel/TGCV/commit/e72694b363f67dcf671556cdf53d57eb360d3e76). PT2.8 permanece pendiente de informe integrado de aceptación de SP2; PT5.1 pendiente. Sin ejecución de pruebas nuevas ni publicación.
