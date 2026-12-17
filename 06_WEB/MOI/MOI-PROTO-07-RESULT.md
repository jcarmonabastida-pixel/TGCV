# MOI-PROTO-07 — Integración bilingüe y frontera pública

Fecha: 2026-12-17. Dirección autoriza avanzar al siguiente PROTO tras revisar los correctivos Home. Candidato [fee92bc637d95d59d90ff78dfb130ba0d87ae865](https://github.com/jcarmonabastida-pixel/TGCV/commit/fee92bc637d95d59d90ff78dfb130ba0d87ae865), rama `web/moi-prototype-001`, padre `8d602e780b22f2bcb64bacee577d063158a2576b`. Estado: candidato implementado y revisión funcional humana favorable (cinco comprobaciones confirmadas); pendiente QA integrada PROTO-08 y aceptación definitiva.

## Contrato implementado
- Home conserva necesidad y ámbito mediante parámetros `need` y `area`, restaura el estado al recargar o volver/avanzar, mantiene el enlace hacia Starlight y el selector ES/EN. No se reintroducen contadores ni se cambia el diseño de constelación, acordeón y tarjetas compactas.
- Starlight añade acceso por `op` estable, también combinado con los dos filtros; los títulos de las fichas son enlaces reales a la vista individual con detalle abierto. Retorno explícito al espacio conservando necesidad y ámbito, historial y cambio de idioma. Invalidar una selección de consulta no genera coincidencias. Los estados de despliegue no son parámetros de URL; los enlaces de idioma transmiten únicamente IDs válidos, no parámetros ajenos.
- Un catálogo técnico inalterado (blob `e3e699db1423f15a05b4b1fcd8944488f113b61f`) y una proyección pública generada por lista explícita de campos. La proyección conserva texto ES/EN, identificadores necesarios, familias, relaciones, justificaciones y caracterizaciones exactas. No se incluyen fuentes, commits, rutas, referencias internas de activos, notas de revisión ni reglas de gobierno. Los activos con descripción editorial pública permanecen en su archivo inalterado (`f565ffb00ecf755793c2583b5fb1da5f512ee12a`). Esta es una frontera de distribución del sitio, no confidencialidad del repositorio público.
- Generación reproducible (`npm run moi:prepare`); check de sincronización antes de dev/build. La auditoría postbuild exige detectar el catálogo público en JavaScript y rechaza marcadores técnicos concretos en los activos JS/map. No sustituye inspección del bundle real.

## Evidencia
| Control | Resultado |
|---|---|
| Proyección determinista (npm run moi:check) | PASS |
| 121 pruebas Node 24.24.0 (npm run test:moi) | PASS, 121/121; se repitieron con archivos comprobados contra el commit remoto |
| 30 combinaciones × 2 idiomas; filtros individuales y sin filtros | PASS |
| Oportunidades 16 únicas, relaciones 83 (59 directas, 24 complementarias), 16 caracterizaciones, 67 pendientes | PASS |
| Todos los IDs de oportunidad, combinación contextual compatible/incompatible, IDs inválidos | PASS |
| Ida/vuelta de selección en URL, conservación de parámetros ajenos en la misma ruta y reset | PASS de lógica; prueba DOM pendiente |
| Prueba positiva y negativa de auditoría postbuild con un archivo JS sintético | PASS; no equivale a auditoría del build real |
| Recuperación remota del commit, 13 blobs y catálogo original | PASS |
| Astro check, Vitest completo, build, auditoría de bundle real, Playwright tres motores × tres disposiciones | NOT RUN; entorno auxiliar sin checkout completo ni dependencias. Se prepara suite `web/tests/e2e/moi.spec.ts`. |
| Actividad Actions por push consultada tras consolidación | 0 ejecuciones observadas; no se ha despachado workflow |

Primer intento de prueba Node: 120/121 por falso positivo del comprobador textual (`sources` coincidía dentro de `resources`); se corrigió a comprobación de clave JSON exacta y se volvió a ejecutar 121/121. No se cambió el contenido para hacer pasar el control.

## Revisión funcional de Dirección — 2026-12-17
Tras concretar las cinco comprobaciones, Dirección responde «Comprobado». Resultado declarativo favorable para las cinco comprobaciones funcionales del candidato fijado:

1. Home: necesidad y ámbito seleccionados se conservan al cambiar a inglés, con las mismas oportunidades traducidas. — confirmado
2. CTA Home–Starlight: necesidad y ámbito precargados. — confirmado
3. Starlight: el título de una oportunidad abre su vista individual con detalle desplegado. — confirmado
4. Cambio de idioma o recarga de vista individual: se mantiene oportunidad y contexto. — confirmado
5. Retorno al espacio: se recuperan las oportunidades de la necesidad y ámbito anteriores. — confirmado

No se dispone de logs de check, Vitest, build, auditoría real de bundle ni Playwright en esta revisión; no se convierten en PASS. Se conserva el resto de reservas, incluyendo casos inválidos, pruebas exhaustivas de historial, accesibilidad y regresiones en la QA integrada.

## Puerta de revisión técnica PROTO-08
1. Verificar Home con una necesidad, un ámbito y ambos, cambiar ES/EN, recargar, volver/avanzar, comprobar acordeón previo.
2. Seguir CTA y comprobar selección; abrir título de una ficha, compartir o recargar URL, cambiar idioma, volver al espacio sin perder contexto y limpiar. Probar enlace directo sin filtros `?op=OP-07`, e ID inválido.
3. Ejecutar `npm run check`, `npm run test`, `npm run test:moi`, `npm run build` (incluye la auditoría postbuild); revisión PROTO-08 en Actions autorizado según contrato.
4. Mantener reservas científicas/editoriales previas e inventario de enlaces públicos no verificados. Reconciliar Home Experience, IA, Blueprint y Starlight Experience tras aceptación integrada.

Sin modificación de main, publicación, ciencia, TRACK, ni consumo de créditos Codex adicionales.
