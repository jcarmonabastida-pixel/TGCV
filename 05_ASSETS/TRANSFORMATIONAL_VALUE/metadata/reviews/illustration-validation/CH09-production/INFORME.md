# TV-CH-09-ILLUSTRATION-PRODUCTION-001 — Producción e inspección de ilustraciones

**Fecha:** 2027-01-02. **Base autorizada:** `f8a86bb23e2a10eef542a4a333d6ad38f06d76c4` (aprobación del texto v0.13 en `68fd8dd6119636f9277be9f0d04f7a0a0ad6ae42`). **Estado:** candidato v0.14 ES/EN, seis parejas inspeccionadas por el productor, pendiente de aceptación de Dirección e integración canónica.

## Alcance

Diseño aprobado §§2.4.2–4 y procedimiento [TV-ILLUSTRATION-VALIDATION-001](../PROCEDURE.md). 105 identificadores diferentes en el registro de base, máximo TV-DIA-105; consulta individual de directorios TV-DIA-106–111 en la base exacta: 404; control carpeta TV-DIA-105 devuelve respuesta distinta. Rangos candidatos, no incorporados a rama canónica. No cambio de metodología, fuentes, definiciones, criterios, datos, obligaciones OPEN o manuscritos ajenos. El contenido aprobado v0.13 se recupera íntegramente al retirar los seis bloques de figura y restaurar el número de versión de cada manuscrito.

## Producción y revisión

Uso de la API nativa de librsvg 2.60.0 y Cairo de salida (no CairoSVG ni CLI rsvg-convert); fuente IBM Plex Sans oficial, archivos reutilizados del CH08 y pesos OS/2 400/500/600 confirmados mediante fontTools y fc-match aislado. 12 SVG XML válidos: título y desc exactos de metadatos, role=img, xml:lang, viewBox y ancho; tipografía 21–32 unidades para texto general y 18 para rótulo corto del subconjunto excluido de la figura 9.4. 12 PNG de 1440 px, 6 láminas bilingües con fondo blanco; iguales dimensiones por pareja. Inspección visual de seis láminas y segunda inspección de las tres parejas corregidas; sin recortes/solapamientos visibles restantes, con control de tamaños en el generador y correspondencia idioma/pie/alt. No se afirma prueba de composición web/móvil/libro ni verificación independiente.

| Figura | Resultado de revisión | Correctivo |
|---|---|---|
| 9.1 | Dos zonas, propósito/función/resultado y pregunta abierta; sin causalidad ni valor observado. | Conserva relación no causal. |
| 9.2 | Vías de igual peso, papeles solapados, seis dimensiones y control de cobertura; retorno punteado. | Se retiró cruce del conector con el rótulo y se situó la leyenda de retorno dentro de cobertura. |
| 9.3 | Dos ramas diferenciadas de definición de indicador y regla, población elegible y evaluable al corte, lectura futura y juicio limitado. | Alt concreta denominador y condición temporal. |
| 9.4 | 20 unidades homogéneas, 12 A + 4 B + 2 C + 2 D; delimitación de 18 y numerador 6; dos desconocidos excluidos, cobertura 90 %. | Se corrigió igualdad a aproximación del 33,3 %/33.3%, se alineó encabezado bilingüe y se mejoró separación de rótulo excluido. Alt precisa corte. |
| 9.5 | Tres paneles no anidados, frontera administrativa seleccionada, contexto transversal, comprensión de interfaz sin permiso. | Se hizo explícita la misma interfaz de reglas de prioridad en los tres paneles. |
| 9.6 | Cinco objetos completos, acuerdo/fundamento/autoridad transversal, tres disposiciones legítimas, bloqueo y revisión selectiva del mismo A1, no permiso de prueba. | Sin cambios conceptuales. |

**Controles aritméticos:** 12+4+2+2=20; 12+4+2=18; 4+2=6; 6/18≈33,3 % de evaluables; 18/20=90 % cobertura. El XML confirma 20 letras en la fila AAAAA...; no imputa desconocidos.

**Evidencia:** [galería](GALERIA.md), [manifiesto de activos](asset-manifest.json), [metadatos](metadata.json), [generador](produce.py), [renderizador](render.py), [manifiesto de render](render-manifest.json). Reproducir con los mismos archivos IBM Plex Sans en fonts/ y fonts.conf de aislamiento apuntando a fonts/ y fontcache/; crear svg/, png/, sheets/. Fuentes no duplicadas en GitHub: hashes en manifiesto.

**Decisión solicitada:** aprobar las seis parejas y su integración definitiva en la rama editorial; no aprobación final del capítulo ni autorización de publicación.
