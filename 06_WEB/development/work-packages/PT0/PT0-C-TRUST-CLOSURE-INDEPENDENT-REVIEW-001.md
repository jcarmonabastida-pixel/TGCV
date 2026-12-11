# PT0-C-TRUST-CLOSURE-INDEPENDENT-REVIEW-001 — Dictamen independiente

**Fecha:** 2026-12-11. **Resultado:** **APTO para decisión escalonada de Dirección sobre un único ensayo hospedado J04; NO APTO para aprobar sin condiciones los cinco despachos adicionales ni para activar C01–C04.** PT0 abierto; Fase 1 no iniciada.

## Alcance e integridad

Se consultó con GitHub el [commit documental exacto `b0c2bd435a6cd9bc459308b8cea522a02fc054b5`](https://github.com/jcarmonabastida-pixel/TGCV/commit/b0c2bd435a6cd9bc459308b8cea522a02fc054b5) y los seis archivos del [paquete integrado](PT0-C-TRUST-CLOSURE-001/README.md): README, SHA256SUMS, candidate.patch, inventory.txt, tests.txt, tree.txt. El commit contiene siete documentos maestros y seis archivos del paquete (13 archivos). La rama documental apuntaba a ese commit antes de registrar el dictamen.

**SHA-256 recalculado independientemente** sobre contenido UTF-8 recuperado por el conector, con algoritmo contrastado mediante vector conocido `abc`: `candidate.patch` = `89ca09ea4de647a3247a4f916582534665b9a6de294aceb4971277cea147c5e4`; `inventory.txt` = `bf61fdb0236fe6f0db528287c7182f3dccbb718d6b9e51656d04aed6419e59af`; `tree.txt` = `205ff8da47e830c04f61bd4c7dc798845ca0015fdf451c5482ba6294ca672791`. Los tres coinciden con SHA256SUMS. Se compararon las **23 rutas** del diff con las del inventario y coinciden. Árbol declarado `bb9d1ef30fe4d533c28eb6a3145e3d9fad5c09b1`, reconstruido por el productor mediante un índice independiente, **no reconstruido en esta revisión**.

Las **4/4 pruebas focalizadas** figuran PASS en tests.txt; se inspeccionó su código, pero **no se ejecutaron independientemente**. No hubo ejecución hospedada J04, despacho ni API en esta revisión.

## Análisis de las puertas

| Puerta | Hallazgo independiente | Estado |
|---|---|---|
| R01 — custodia y ancla | `finance.py` implementa generación cifrada Ed25519, huella SPKI DER SHA-256, importes decimales exactos, emisión y verificación; clave privada no se traslada al workflow. La clave pública productiva sigue siendo marcador inerte deliberado. Las pruebas utilizan clave de prueba sin cifrar y **no prueban el procedimiento interactivo real de generación cifrada, recuperación y custodia**, ni cotejo independiente de huella ni aprobación de clasificación del recibo público. | **Preparación favorable; productivo STOP** |
| R02 — consumidor | `hosted_terminal.py` inspecciona el run productor terminado y artefacto con identidad GitHub; el job consumidor separado reclama recepción canónica y digest independiente, solo permisos de lectura y sin entorno de pago. La prueba local de relevo usa mocks, no confirma que la ruta de workflow y metadatos de Actions funcionen en runner real. | **Preparación favorable; hospedado pendiente** |
| R03 — J04 | Lanzador fuerza Bubblewrap `--unshare-all`, limpieza del entorno y montajes de solo lectura. El testigo exige AppArmor, `CapEff=0`, `NoNewPrivs=1`, namespaces distintos, aislamiento localhost y rutas IPv4/IPv6 rechazadas. Para C03 incluye testigo Chromium que busca flags de bypass y comprueba seccomp de renderers; `hosted_prepare.sh` prevé caché npm offline. El ensayo positivo aún no existe y los tests locales solo revisan parámetros/mocks. | **NO PASS hospedado** |
| R04 — publicación | Se propone branch `web/pt0-c-trust-witness` para testigo y `web/pt0-codex-real` protegida para productores/consumidores. La rama operativa y la del testigo no han sido publicadas según reporte. Mantener `main` y rulesets sin cambios y verificar efectividad antes de despachar. | **STOP de publicación hasta autorización concreta** |
| R05 — API | Ninguna prueba usó credencial real ni ejecutó transporte productivo. El presupuesto 10 USD se mantiene separado de la posible facturación/coste de runner, que requiere comprobación. | **STOP de API real** |

## Evaluación de la propuesta de 5 despachos

La topología exige **un run nuevo por cada consumidor terminal**, posterior al run productor, porque la conclusión terminal del productor no puede demostrarse dentro de ese mismo run. Se justifican funcionalmente 1 despacho `witness` + 4 despachos `consume`, adicionales a los 4 productores previamente reservados: máximo propuesto 12 = 3 históricos + 4 productores + 1 witness + 4 consumidores. **No existe autorización actual para incrementar 7 a 12**. Los nuevos runs no invocan la API, pero sus minutos/retenciones en GitHub necesitan comprobarse independientemente del límite API 10 USD.

**Recomendación de gobernanza:** admitir **como excepción de PT0** un relevo humano verificado entre la conclusión del productor y el despacho del consumidor; **no declararlo equivalente al feedback íntegramente desatendido**. La ventana total de 30 minutos comprende cola del productor, su ejecución y cierre, revisión humana, segundo despacho, cola del consumidor, aprovisionamiento y J03/J04: no existe garantía de tiempo; vencimiento detiene el caso sin reintento.

## Propuesta de autorización escalonada y única decisión de principio

**Etapa W, si Dirección la aprueba:** autorización delimitada para preparar/publicar solo el candidato `witness` en la rama auxiliar exacta, un único despacho hospedado sin API, intento 1, cero reintentos, máximo 30 minutos y coste de runner previamente comprobado; preflight del workflow registrado, disparadores, SHA, límites y AppArmor. Ningún acceso al entorno con secreto ni instalación en main. Si testigo falla, caduca o falta evidencia: STOP, sin despachos de consumidores ni productores.

**Etapa C, condicionada y no consumible anticipadamente:** reservar conceptualmente hasta cuatro consumidores adicionales, uno tras cada productor previamente autorizado, sin elevarlos automáticamente a ejecución. Su habilitación exige testigo W PASS independiente, revisión del árbol definitivo y del ancla pública, publicación protegida y preflight de seguridad, permisos, margen y ventana. El relevo humano es temporal, supervisado, con operador disponible desde antes de los despachos y doble relectura terminal. La aceptación final queda reservada a Dirección.

## Decisiones aún necesarias de Dirección

1. Confirmar **puesto privado y custodia** para generar y conservar clave Ed25519 cifrada, emisor/revisor y cotejo autenticado de huella; nunca pedir ni publicar clave privada, frase de paso ni expediente Usage.
2. Decidir si se **acepta el relevo humano supervisado solo en PT0** como excepción explícita al objetivo de automatización end-to-end.
3. Decidir si se **autoriza la etapa W** con un despacho adicional sin API y publicación auxiliar exacta, más reserva condicional no ejecutable de cuatro consumidores; dejar el máximo de siete inalterado hasta la autorización presupuestaria expresa del aumento, que podría darse condicionalmente de una vez si Dirección lo especifica.

**Estado:** C01–C04 STOP; 3/7 despachos consumidos, 4 productores reservados; Plus-first, objetivo API USD 10; ninguna modificación de `main`, reglas, credenciales o rama operativa por esta revisión.
