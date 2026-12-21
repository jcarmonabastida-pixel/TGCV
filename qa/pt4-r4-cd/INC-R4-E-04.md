# INC-R4-E-04 · Identidad de casos guardados y selector JSON

Dirección comunicó cinco entradas Diamond y dos CLINIC-001 sin distinción visual y volvió a observar desbordamiento al elegir un archivo JSON. Los binarios y el almacén IndexedDB de esa sesión de WSL no están en el expediente. Su correspondencia exacta con las siete entradas observadas sigue pendiente de revisión en ese perfil.

## Identidad y origen

Cada apertura deliberada de Diamond o CLINIC-001 crea una copia de trabajo con UUID propio mediante `newCase` y `addCase`. El Store guarda cada expediente bajo su ID y rechaza colisiones al crear. La confirmación de importación con un ID ya presente también abre una copia independiente y conserva `importedFrom`. El selector anterior mostraba únicamente el nombre. La prueba reproduce cinco aperturas Diamond, dos CLINIC-001 y un caso propio con el mismo nombre que Diamond. Comprueba ocho IDs y etiquetas distintos y la estabilidad tras recargar y recuperar un caso. La recuperación no incrementa el número de registros.

El catálogo de entrada conserva las referencias originales. El selector usa un ordinal del catálogo local y distingue `Copia` de `Caso propio`; el nombre y la etiqueta completa del expediente seleccionado son visibles en el panel. Las identidades originales siguen siendo las del expediente y se conservan en su exportación. No hay migración, deduplicación, fusión, borrado ni cambio de nombres persistidos.

PT4.8 §60, CAS04/CAS05, FID-05-C11 y R2-FID-004 §5 gobiernan las referencias inmutables, copias de trabajo, creación, importación y recuperación. El contraste con esas fuentes no identifica comandos de renombrado o eliminación para este corte. Ambos quedan registrados como capacidades pendientes de definición y autorización, incluida la conservación del historial para una futura gestión de expedientes.

## Selector JSON

El ajuste lateral anterior contenía el campo nativo según las mediciones de Chromium, Firefox y WebKit, pero la revisión informó que el desbordamiento persistía. El candidato conserva el campo nativo etiquetado y su operación por teclado. Su superficie de activación ocupa el ancho de su columna. La etiqueta de selección y el nombre del archivo se dibujan como texto envolvente separado del widget nativo, tanto en el panel lateral como al recuperar desde la entrada.

El primer control focalizado conservó las etiquetas e IDs pero detectó pérdida del archivo seleccionado durante un redibujo en escritorio. El correctivo mantiene el mismo campo de archivo al redibujar el mismo caso y restituye su nombre visible. La repetición fuerza el redibujo al cruzar el punto de corte de 1280 px y confirma el archivo seleccionado tras volver a la anchura inicial. La validación acumulativa conserva capturas por motor y comprueba la exportación, la revisión y la confirmación del expediente. La revisión humana deberá repetir la operación en el perfil WSL que presentó la incidencia. [Resultados por perfil](evidencias/E/incidencias-por-perfil.json) · [Capturas](indice-capturas.csv)
