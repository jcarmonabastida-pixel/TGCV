# TGCV — Recuperación excepcional de fuentes auxiliares

## 1. Cuándo utilizar este procedimiento

La ingeniería web se realiza en Codex Cloud a partir de fuentes remotas autorizadas. El equipo local no es requisito ordinario de desarrollo ni de validación. Solo se recuperan archivos locales cuando una necesidad concreta del paquete no pueda resolverse desde los repositorios o destinos autorizados.

![Recuperación de fuentes auxiliares](figures/recuperacion-fuentes-auxiliares.svg)

La recuperación es supervisada, de alcance mínimo y en modo de lectura. No se montan carpetas personales, no se modifican originales ni se convierten rutas locales en permisos de acceso del agente.

## 2. Seleccionar una fuente

Antes de buscar en local se consulta el [Mapa de fuentes](TGCV_WEB_AUTHORIZED_SOURCE_MAP.md) y el [Inventario](TGCV_WEB_SOURCE_INVENTORY.md). La ficha identifica qué activo necesita, para qué se utilizará y qué resultado se espera.

Se comprueban alternativas remotas, vigencia, procedencia y derechos de uso. Si la fuente remota es adecuada, se emplea esa referencia y se prescinde de recuperar archivos locales.

## 3. Recuperar y verificar

Cuando la recuperación local esté autorizada, se seleccionan únicamente los archivos necesarios. Los originales permanecen intactos y se crea una copia de trabajo, separada y verificada. La copia registra fuente, revisión o fecha, tamaño, SHA-256 cuando corresponda, licencia, confidencialidad y destino.

No se realiza una importación masiva. La información privada o restringida no se transfiere al repositorio público. La ausencia de permisos o de integridad verificable suspende la transferencia del activo concreto.

## 4. Transferir a un destino autorizado

TGCV conserva documentos y código públicos; TGCV-Evidence recibe las evidencias privadas autorizadas y TGCV-Exchange permite el intercambio temporal acotado. Cada transferencia requiere permiso específico, identidad de destino y comprobación posterior de los bytes o manifiestos.

Un canal privado de intercambio no es una publicación. Los enlaces temporales no se presentan al público como disponibilidad permanente; los originales de investigación no se sustituyen por copias de la web.

## 5. Registrar la recuperación

Al terminar se actualiza el registro de activos o evidencias indicando qué se recuperó, qué no pudo verificarse y qué trabajos dependen de ello. Si el activo es científico, su interpretación sigue sometida a la gobernanza y la matriz vigentes.

Las rutas locales históricas se conservan en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development) para una recuperación autorizada, pero no forman parte del contrato de ejecución normal de Codex.
