# DEC-WEB-PT3.2-001 · Aceptación documental con reservas

El 13 de diciembre de 2026 Dirección acepta y cierra PT3.2 y su revisión PT3.2-REV-001. El alcance es documental. Quedan fuera la validación científica exhaustiva, la comprobación material y los permisos de difusión. F3 sigue abierta. Los estados de entrega pendientes del informe original son históricos.

## Procedencia

Intento 1, sesión L2-20261212-151631, candidato 7b3819d638878ba622da28f5341b8c21e14a088b sobre 5710f6577f8979a5c7c600268dc10e1ea7db6b6c. El commit e4b0e319d5c2803882f4514302e8f5bf8e3d3761 incorpora el candidato como segundo padre sobre ef7fe245a0afeac26f0e5b6e7595185a4942400d. Solo añade [expedientes](../PT3/pt3.2-expedientes.csv), [reconciliación](../PT3/pt3.2-reconciliacion.csv) e [informe](../PT3/pt3.2-informe.md). Los tres blobs y el diff completo coinciden con la entrega a1119c8c67a5c23f0c70e80f20563db48dce8c4f de Exchange, ZIP SHA-256 411849c64b69d3fe96bb3a8cda58a7969cf71fcc29cd90d55f2f4bad38a601bb. EV-01 v0.1 permanece intacto.

## Dictamen de Dirección

| Control | Resultado | Alcance |
|---|---|---|
| RS01 | PASS | 96/96 igualdades textuales en las seis celdas de cada una de 16 afirmaciones |
| RS02 | Favorable con reservas | 226 anclajes, con la aclaración de literalidad siguiente |
| RS03 | PASS documental | 31 secciones, 44 registros y 71 rutas examinadas |
| RS04 | Favorable con reservas | Atribuciones, equivalencias y localizaciones pendientes |
| RS05 | Favorable | Preservación de estados, límites y dependencias |

## Aclaración de literalidad sin alterar el CSV

En la [matriz v1.51](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_v1.51.md#L24-L39), 221 valores de texto_fuente son subcadenas continuas de su línea. Otros cinco se reproducen tomando por separado las columnas cuarta y quinta, retirando los espacios exteriores y uniéndolas con un espacio a cada lado de la barra vertical. En el siguiente cuadro ␠ representa un espacio.

| Brecha | Afirmación | Línea | Separador original |
|---|---|---:|---|
| B614 | C01 | 24 | barra + ␠ |
| B614 | C02 | 25 | barra + ␠ |
| B614 | C08 | 31 | barra + ␠ |
| B614 | C16 | 39 | barra + ␠␠ |
| B668 | C16 | 39 | barra + ␠␠ |

Son cinco composiciones de dos celdas en cuatro líneas. Se conserva el contenido de cada celda. No citar la composición como transcripción continua. RS01 compara celdas individuales. Esta salvedad de RS02 es independiente del recuento por función.

## Reservas que permanecen vigentes

De 226 vínculos, 204 son coherentes en su función documental, incluidas exclusiones. Persisten 19 menciones sin asignación segura, dos atribuciones ambiguas de TSTC/VSL (L988 y L990) y una ausencia comparativa explícita. B551 y BT12 permanecen sin claim. Conservar los límites de C-01, I-01 y las referencias D-OPS y SWIM sin resolver.

De 71 rutas, 65 figuran literalmente. Las dos alternativas de Marruecos B787 sin prefijo TGCV_ son probables y requieren ratificación. Las cuatro rutas ausentes de TR-131 V007 B1253 y los dos nombres E2 adicionales siguen sin localizar. No sustituir por V006. NEXT2 conserva MI secundaria NOT_EXECUTED. La referencia C10-S recuperada en el inventario histórico 7f95a725 §12.1 no acredita recálculo.

[PT3.3](PT3.3.md) deberá representar estas reservas y las de [PT3.1](DEC-WEB-PT3.1-001.md). PT3.4 conserva la comprobación de versiones, integridad, licencias y permisos, incluida la adquisición controlada B727, los externos de MT5 y los confirmatorios C10-S. No se autoriza ningún sucesor.

## SHA-256 desde este directorio

```text
3d29e309a17bc57c9a7331af97ec4f48541e4d00bc0b0cd2c1d0ce4519fadbd5  ../PT3/pt3.2-expedientes.csv
b8a48d54630cbd0866f40c0ba1bf5b3d43223a0a75ee7c671bbb46724bb2ef26  ../PT3/pt3.2-informe.md
383f7b0b89a1d324daca281f3e8ca156081b74ab074af86008fa08320327e3a6  ../PT3/pt3.2-reconciliacion.csv
```
