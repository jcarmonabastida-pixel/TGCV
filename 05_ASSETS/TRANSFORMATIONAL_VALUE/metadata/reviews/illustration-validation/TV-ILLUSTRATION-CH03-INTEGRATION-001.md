# TV-ILLUSTRATION-CH03-INTEGRATION-001

Integración editorial del capítulo 3 en `strategy/transformational-value-learning`. Base editorial `6fcf305af6f670c7df0defeff2888707e30ada5b`. Se incorporaron las figuras 3.1–3.12 en los manuscritos ES y EN. La aprobación final del capítulo sigue pendiente.

## Validación de las correcciones

| Corrección | Resultado |
| --- | --- |
| R01 · 3.7 / TV-DIA-073 | El pie ES/EN indica que la accesibilidad no implica realización. La figura conserva el contraste entre viabilidad técnica y accesibilidad práctica. |
| R02 · 3.12 / TV-DIA-078 | El esquema muestra rutas principal y alternativa, válvulas, red vecina sin conexión, bomba móvil y depósito aislado. Las indicaciones en t₀/t₁ complementan la tabla conservada en ambos manuscritos. El esquema deja la clasificación y la interpretación al lector. |
| R03 · 3.4 / TV-DIA-001 | El texto alternativo descriptivo coincide en cada SVG, manuscrito, inventario y manifiesto. Los únicos cambios en los dos SVG son sus elementos `desc`. Los dos Mermaid y los tres PNG de la pareja coinciden con sus hashes de referencia. |

Se abrieron las dos láminas corregidas y se revisaron las cuatro variantes para comprobar la legibilidad, los márgenes, las etiquetas y la correspondencia ES/EN. Se generaron cuatro PNG de 1440 px de ancho y dos láminas con librsvg 2.60.0 e IBM Plex Sans 400/500/600. Los tres archivos de fuente y el paquete de librsvg coinciden con los hashes de producción. Las imágenes de TV-DIA-073 miden 1440 × 677 px y su lámina 2952 × 773 px. Las imágenes de TV-DIA-078 miden 1440 × 885 px y su lámina 2952 × 981 px.

## Integridad y alcance

- ZIP de producción en TGCV-Exchange, commit `819bce39b6747eafae873f2ff80f53fb080860de`. SHA-256 `8334858f43a2d99c01b46aad130dc2895141300ee9fe50d05a0b448f0a513a81`, 69/69 hashes internos verificados.
- ZIP de corrección adjunto. SHA-256 `b52e2fda6618fc4cc1dce95cdcab290e6f4017e21fe8a22f094230c86b76c6c4`, 70/70 hashes internos verificados. Los cuatro PNG y las dos láminas con fuente de sustitución se regeneraron. Los manifiestos de iteración del ZIP conservan su carácter histórico.
- Diez parejas conservadas. Los 20 PNG individuales y las 10 láminas son idénticos byte a byte a los de producción. Los 18 SVG de las nueve parejas sin correcciones coinciden byte a byte. En la décima, TV-DIA-001, se aplicó R03 exclusivamente al texto alternativo de los SVG.
- Doce anclas únicas por idioma. Al retirar las referencias y pies añadidos se recupera íntegramente el manuscrito de partida. La figura 3.12 quedó entre la tabla del escenario y la lista de tareas en ambos idiomas.
- Once IDs nuevos sin colisiones y reutilización de TV-DIA-001. El registro apunta a los SVG de lectura y conserva ambos Mermaid bajo `conceptual_sources`. TV-DIA-002 conserva su asociación de apoyo previa.

## Evidencias

- [Manuscrito ES](../../../book/es/part-01-understanding-transformation/ch-03-espacio-de-transformaciones-accesibles.md) · [Manuscrito EN](../../../book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md)
- [Manifiesto integrado](TV-ILLUSTRATION-CH03-INTEGRATION-001/manifest.json) · [Inventario](TV-ILLUSTRATION-CH03-INTEGRATION-001/inventory.json) · [SHA256SUMS](TV-ILLUSTRATION-CH03-INTEGRATION-001/SHA256SUMS)
- [Lámina 3.7](TV-ILLUSTRATION-CH03-INTEGRATION-001/pairs/TV-DIA-073.png) · [Lámina 3.12](TV-ILLUSTRATION-CH03-INTEGRATION-001/pairs/TV-DIA-078.png)
- [Registro canónico](../../content-registry.yml) · [Revisión independiente del paquete de producción](TV-ILLUSTRATION-CH03-PRODUCTION-001_INDEPENDENT_REVIEW.md)

Ejecutar `sha256sum -c 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/TV-ILLUSTRATION-CH03-INTEGRATION-001/SHA256SUMS` desde la raíz del repositorio verifica 64 entradas, incluidos los SVG, PNG, láminas, archivos Mermaid y manifiestos. La inspección visual se hizo sobre las láminas estáticas.
