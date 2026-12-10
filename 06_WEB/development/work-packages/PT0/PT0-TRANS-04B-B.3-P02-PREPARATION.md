# PT0-TRANS-04B · B.3-P02 — Preparación controlada del workflow hospedado

**Estado: AUTORIZADO por Dirección el 2026-12-10 exclusivamente para preflight técnico y preparación aislada, sin commit, push ni GitHub Actions.** 2026-12-10. Preparación posterior a B.3-P01, con B.2 abierto.

## Propósito y referencias inmutables

Preparar el único commit de activación en la rama técnica `web/pt0-feedback-poc`, respetando la identidad de la implementación B.2.7-A reconstruida. Esta ficha no ordena hacerlo.
- Base remota técnica comprobada: `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`.
- Candidato reconstruido en Codex Cloud **reportado**: árbol Git `509374cd09987647f1310f229cc21c78944b508b`, SHA-256 de `E01-candidate.patch` `07e63907f510b70cd8912dac053f311e80f204a2c02534b918dba3111666936b`. La identidad requiere reproducción y verificación antes de cualquier commit.
- Expediente exacto `TGCV-Exchange/main`, commit `02e57da1137cef32e868df194978e2bda52680d5`; SHA-256 exterior `06b2b0d2c5acaf40a7e9fbfeadf30d36304536aa4bf5f7be035745459c84c75e`; revisión independiente en [B.2.7-B](PT0-TRANS-04B-B.2.7-B-INDEPENDENT-REVIEW.md) y reporte [P01](PT0-TRANS-04B-B.3-P01.md).
- Plantilla a revisar: `web/feedback-poc/templates/feedback.yml` del candidato reconstruido.
- Ruta de activación prevista, existente en rama técnica: `.github/workflows/tgcv-web-feedback-linux-002.yml`; su contenido histórico debe compararse antes de reemplazarlo.
- Registro manual inerte en `main` (SHA `b77a2f8e169aa7adc503778dd464888b600fd81b`): misma ruta, blob `709b25d9aedc79526586e6cea9e5262bdfce5ca3`, `workflow_dispatch` con un input obligatorio `reviewed_control_sha`. No modificar `main`, su rama por defecto ni su registro.

## Secuencia de preparación propuesta

1. **Preflight de identidad.** Checkout limpio de la base exacta. Recuperar y verificar el expediente E01–E07 y reaplicar el parche completo. Comparar árbol Git con `509374cd09987647f1310f229cc21c78944b508b`, diff SHA-256 `07e63907f510b70cd8912dac053f311e80f204a2c02534b918dba3111666936b`, inventario, allowlist, hashes y archivos protegidos. STOP si discrepancia.
2. **Revisión aislada de la ruta de activación.** En un checkout separado, cotejar el workflow histórico de la rama técnica, el registro manual de `main`, y la plantilla final. Revisar forma YAML, disparadores, inputs, condiciones, permisos mínimos por job, acciones fijadas por SHA, runners, límites temporales, evidencia, limpieza y fail closed. No sustituir ni escribir el archivo todavía.
3. **Compatibilidad de despacho.** Demostrar que el registro en `main` permite seleccionar la rama técnica y pasar los inputs que esta acepta; el registro sólo admite `reviewed_control_sha` mientras la plantilla candidata define `case`. No presumir que GitHub transforma/une inputs de versiones distintas. Diseñar y documentar resolución conservando `main` sin cambios. No llamar al endpoint de dispatch.
4. **Control de árbol y único delta.** Establecer el árbol del candidato reconstruido como referencia. Preparar diff cuyo **único cambio respecto de ese árbol** sea la sustitución de `.github/workflows/tgcv-web-feedback-linux-002.yml`. No autorizar cambios extra al candidato, otros workflows, dependencias, AGENTS ni rutas protegidas. Fijar SHA, árbol y autoría del hipotético commit antes de solicitar autorización.
5. **Ficha de ejecución futura.** Especificar ambas trayectorias `correction` (FAIL → J02 → J03 → J04 PASS) e `initial-pass` (J02/J03 omitidos), con `ubuntu-24.04`, 30 min por ejecución como **propuesta pendiente**, intento 1, sin reintentos, cuatro jobs previstos, J02 máximo 180 s, caso sintético único, cero API del circuito, cero push Git, cero cambios en main, evidencias B01–B12 y LINUX-002 CF01–CF04, tres navegadores, custodia, controles externos, run links, aceptación humana.
6. **Dictamen de preparación y puerta de autorización.** Emitir APTO/NO APTO para solicitar commit de activación y, después, autorización separada para cada despacho. No inferir funcionamiento hospedado de pruebas locales; no usar `Run workflow` antes de autorización expresa de Dirección.

## Diagrama de controles

```mermaid
flowchart TD
    A["Base técnica exacta · e3c9c84"] --> B["Reconstrucción E01 · árbol 509374c (por acreditar de nuevo)"]
    B --> C{"Coincide árbol, diff e inventario"}
    C -->|No| X["STOP · no activar"]
    C -->|Sí| D["Comparar plantilla, workflow técnico histórico y registro main"]
    D --> E{"Inputs y despacho compatibles sin modificar main"}
    E -->|No| X
    E -->|Sí| F["Diseñar único delta sobre ruta workflow técnico"]
    F --> G["Revisión independiente del diff"]
    G --> H["Solicitar autorización de commit de activación"]
    H --> I["Solicitar autorización separada B.3.1 y B.3.2"]
    I --> J["Ejecución hospedada, custodia y revisión B.4"]
```

## Exclusiones y estado

**No autorizado en esta ficha:** modificar `main`, cambiar rama por defecto, instalar plantilla, crear commit técnico, push, PR, activar workflow, despachar Actions, extender permisos, consumir API, escribir Git remotamente, ejecutar F1 ni cerrar B.2. El estado P01 es reconstrucción local reportada con corrección puntual B12 tras completar checkout superficial, no acreditación hospedada.

**Siguiente actuación:** ejecutar el preflight y preparación aislada autorizados. Presentar resultados y solicitar autorización separada para cualquier commit de activación. No realizar despacho de Actions ni modificar main. El delta de activación podrá prepararse en memoria o como diff local, sin instalar la plantilla en la ruta activa.

## Resultado recibido P02 (2026-12-10)
Codex reporta APTO para solicitar autorización de commit; revisión documental condicionada, no ejecución independiente. Base e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f; candidato 509374cd09987647f1310f229cc21c78944b508b; delta único respecto al candidato en .github/workflows/tgcv-web-feedback-linux-002.yml, blob afc7513a7f208dd85218bf05eb8f17d7dd6808f8, 29254 bytes de diff SHA256 133360f2a814cbc9589449e9fe54d43a1b0ce762424084d3cf4c4b2c3a729742; árbol activado cd8eaf80d3750c4db15606e137cb0ac80fccd2e1. Commit hipotético 6f886b9e0826d2b233c7b707cfe08e989cb34630, padre base exacta, incluye 13 rutas del candidato y workflow. Autoría/metadatos propuestos no ratificados; usar identidad real del ejecutor y verificar SHA efectivo antes de despacho. Input único reviewed_control_sha con formato SHA:correction o SHA:initial-pass; 13/13 casos locales, YAML/bash/actionlint PASS reportados. J04 omitido también en initial-pass. Límites propuestos 30 min por run, jobs 10/3/3/10 min, J02 180s; vigilancia externa necesaria. Negativas no ejercitadas NOT RUN; no cerrar B sin cobertura B01–B12. Diff íntegro no recibido independientemente, conservado en Cloud; exigir reconstrucción y verificación material previa a publicación. No commit/push ni Actions autorizados. No atribuir autoría al usuario sin ratificación.
