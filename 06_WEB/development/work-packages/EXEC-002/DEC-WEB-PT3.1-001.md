# DEC-WEB-PT3.1-001 · Aceptación con reservas y cierre

Dirección aprueba PT3.1-INTEGRATION-001 el 12 de diciembre de 2026. Quedan cerrados PT3.1 y PT3.1-REV-001. F3 sigue abierta. Esta decisión actualiza el estado de los informes históricos sin modificar sus bytes.

## Identidad e integridad

El candidato de web/pt3-1-inventario-evidencias `f4b1e7b061f030177c8acbed8b5e20de6553082b` tiene por padre `4f897140a159d470b68b2ae61a1aae659bf56f1b`. La integración `a7b508c478b1101afb674c4207745100f12f615d` preserva la base efectiva de strategy/tgcv-web-master `9a0228c8ee3b30013a742c5a6ef00767b32cfba4` y añade solo los cuatro derivados. El diff y los cuatro blobs coinciden con la [transferencia](PT3.1-REV-001.md) de TGCV-Exchange `caad1d51bfad13155fa29664f41057ab9e0a785c`, ZIP SHA-256 `39e4c327570539de8f1f50b421a8dc406b9864fef45dcabad9ef488e52e02de3`.

## Dictamen comunicado por Dirección

| Control | Resultado |
|---|---|
| Recepción independiente e integridad | PASS |
| RS01 · Fidelidad | Favorable |
| RS02 · Estados científicos | PASS |
| RS03 · Delimitación causal | PASS |
| RS04 · Trazabilidad | Favorable con reservas |
| RS05 · Brechas | Favorable con reservas |

La revisión independiente no acredita comparación textual directa de los 96 campos ni contraste semántico exhaustivo de los 226 anclajes. Las comprobaciones técnicas del productor no sustituyen esa revisión. No se declara un PASS científico exhaustivo.

## EV-01 v0.1 y continuidad

Se consolida el [contrato](../PT3/pt3.1-informe.md) como inventario documental inicial de la matriz v1.51 en main `d717c36831c7a203ec7cdc15c79bc23351f36e63`. Las [16 afirmaciones](../PT3/pt3.1-matriz-evidencias.csv) se unen por ID a [226 relaciones](../PT3/pt3.1-vinculos-evidencias.csv) y por clave de brecha a [44 registros](../PT3/pt3.1-brechas.csv). Se conservan B551 y BT12 sin asignación. Hay 31 secciones y 65 de 71 rutas literales localizadas. Ni la localización ni la integridad del inventario verifican los originales.

- [PT3.2](PT3.2.md) recibe las excepciones de rutas, atribuciones y trazabilidad, incluidas las limitaciones de RS04 y RS05.
- PT3.3 mantendrá la distinción entre cita, localización, verificación y permiso. Separará hipótesis, exclusiones y demostraciones de apoyo causal. C09 se limita al resultado empírico KGFS D5-A y C10 al componente sintético de generación de V_CONT. C16 permanece H. No inferir predicción ni generalización.
- PT3.4 comprobará materialmente originales, versiones, hashes y permisos, incluidos los activos externos de MT5 y el ZIP confirmatorio C10-S. No importar ni difundir material restringido sin autorización.

No se concede autorización a sucesores ni se cierra F3.

## SHA-256 de los derivados y de la propuesta sin autorizar

```text
f2b4cbdbbd8d447a05cae6db8257687dc2c65cef294889e3b26e72e10114f988  ../PT3/pt3.1-brechas.csv
113a9bbb187289e78477d8d7765ce426d360c4b4e485b4f6e5fee32b6125b83d  ../PT3/pt3.1-informe.md
f98e73fb40efff23ff1676888fbe2088e0d9536f8bfb1370ac608c73dc08e496  ../PT3/pt3.1-matriz-evidencias.csv
85b02a1bc11ca2f99941d9ffcb08d6197b3fbe8dbd9553693940695d6adfdccb  ../PT3/pt3.1-vinculos-evidencias.csv
a5fd9f67a0872d80fe1c57dcf8b0c3ba367c75b14a7d2b1dd4c0376a5a58e588  PT3.2.md
```
