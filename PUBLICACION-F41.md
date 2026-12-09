# PT0-FEEDBACK-LINUX-002 · F.4.1

El usuario autorizó expresamente la transferencia de R03 y su documentación mediante la rama temporal `web/pt0-linux002-r03-review` del repositorio público `jcarmonabastida-pixel/TGCV`. Este commit contiene la publicación de revisión; no integra R03 ni autoriza su ejecución.

El expediente en `deliverables/` se copió del paquete R03 con SHA-256 `279dab58350c5c89bef2425d88a0a2563b04e63bee5daf428b7afc3bb55aaa3c`. Incluye los archivos íntegros, dos diffs, manifiesto, identificadores Git, dictamen y resultados de pruebas. Los YAML técnicos son material inactivo: su ruta bajo `deliverables/technical/` preserva el nombre original sin registrar un workflow en la raíz del repositorio. La custodia privada de R02 queda excluida.

Se aplicaron ambos diffs en índices temporales y se cotejaron los archivos completos:

| Candidato | Base | Árbol reproducido |
|---|---|---|
| Técnico | `c833cd0555876dbea88fa883b8f37281c4e34452` | `56c2a0f0f43315c6f9f7c3f6d5cee7e594e3dbc9` |
| Documental | `0257ab151dbd252ffa2b9686fcd8ba80762d978b` | `d46bb221da57f38bd60f0753678b84db62802875` |

Publicación mediante un solo commit raíz con `[skip ci]`. La revisión previa encontró los eventos `push`, `pull_request` y `workflow_dispatch` en las referencias auditadas, sin disparador `create`. La rama de revisión carece de workflows activos. No hay reglas aplicables ni PR abiertas para esa rama. Se mantienen los tres destinos fuera de alcance: `main`, `web/pt0-feedback-poc` y `strategy/tgcv-web-master`. DIAG-003 sigue suspendido. Siguiente punto de control: revisión independiente F.4.2.
