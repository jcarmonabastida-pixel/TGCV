# Recuperar y comprobar la evidencia de R5

El [acta de recepción](README.md) fija la rama, el SHA de QA, la ejecución acumulativa y los dos árboles relevantes. Los archivos custodiados se comprueban desde la raíz de la rama candidata.

```bash
cd qa/pt4-r5-interactive
sha256sum --check manifest.sha256
```

Para recuperar los informes completos con GitHub CLI, utiliza los identificadores de las ejecuciones en el acta.

```bash
gh run view "$run_id" -R jcarmonabastida-pixel/TGCV
gh run download "$run_id" -R jcarmonabastida-pixel/TGCV --dir "$evidence_dir"
```

Los artefactos de Actions se conservan siete días. Los resúmenes por comprobación y las capturas seleccionadas del expediente tienen su propia huella e índice. En `playwright-e2e-*` se incluyen el informe HTML, las capturas, el JSON de Playwright y las trazas de los fallos que generaron archivo. `r5-assertions-*` guarda los CSV por perfil. `r5-r4-comparison-*` conserva la comparación de carga y las carreras. `book-generation-*` contiene los informes del staging editorial. El acta identifica el SHA de cada ejecución, incluidos los intentos de diagnóstico.

La carpeta [Q28 Firefox](evidencia/M4/q28-firefox/) conserva los logs E2E de ambos intentos desde el inicio de Playwright hasta la conclusión del paso. Incluye las siete trazas y sus contextos de error extraídos de los ZIP de Actions. Para abrir una traza desde el checkout técnico con las dependencias de [WSL](WSL.md), ejecutar `npx playwright show-trace /ruta/al/trace.zip` desde `web`. Los originales de Actions están identificados en el [inventario de artefactos](evidencia/M4/artefactos-actions.csv).

Para regenerar las matrices con Python 3, usar `trazabilidad.py --candidato SHA_TECNICO` junto a los resultados por ID. El generador comprueba que las 564 filas históricas de las diez matrices conservan su identidad y comprueba los conteos de las puertas FID, AB-R, CAS y Q. Los 26 deltas adicionales tienen su propia tabla y conservan la fuente y el literal.

La [guía WSL](WSL.md) permite reconstruir la compilación y el libro bilingüe desde las fuentes fijadas. El SHA de entrega puede avanzar con la documentación después de la prueba. Para cotejar ambos árboles desde la raíz Git:

```bash
git diff --exit-code "$sha_tecnico" "$sha_entrega" -- web .github
git rev-parse "$sha_tecnico:web" "$sha_entrega:web" "$sha_tecnico:.github" "$sha_entrega:.github"
```
