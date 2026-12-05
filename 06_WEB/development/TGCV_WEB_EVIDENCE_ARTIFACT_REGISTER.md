# Registro inicial de evidencias y artefactos
Inventario de candidatos, no certificación de integridad ni permiso de publicación.
Campos por entrada: ID, claim/matriz, protocolo/manuscrito versión, código ref/ruta, artefacto, almacenamiento, localizador relativo o ID, SHA256, estado de verificación, autorización publicación.
| Familia | Candidatos | Almacenamiento | Estado |
|---|---|---|---|
| C10-S | protocolo, resultados, dictamen, preservación, harness | GitHub / Actions | cierre científico aceptado; artefactos individuales pendientes |
| C10C001–004 | datasets, auditorías, backups | local / GitHub | candidatos localizados, hashes pendientes |
| MT4/MT5 | datasets, manifiestos, auditorías | local / GitHub | pendientes |
| EXT Rust | base y zip | local | pendientes |
| TR131/SWIM | instancias y fuentes | local / GitHub | pendientes |
| Full Chain | paquetes ejecutables históricos, fixtures, tests | local / GitHub | equivalencia pendiente, no evidencia causal |
| Otros experimentos | según matriz vigente | por determinar | pendientes |
Flujo: matriz → protocolo/manuscrito → artefactos → integridad → autorización → dosier. No reruns, no alterar originales, no inventar hashes, no subir datos por defecto. Localizadores personales en configuración privada no versionada. Retención Actions a verificar.

## B05 — Especificación original (p.24)
Registro conecta expedientes y artefactos originales independientemente de almacenamiento. Diez campos obligatorios de esquema: identificador (evidencia/experimento); afirmación científica (matriz vigente); manuscrito (ruta/versión Git); código (rama/commit/ruta); artefacto (nombre archivo/paquete); almacenamiento (local/GitHub/Actions); localizador (ruta relativa/ID); integridad (SHA-256 cuando disponible); verificación (localizado/verificado/pendiente); publicación (autorizado/restringido/pendiente). No inventar valores ausentes. GitHub conserva registro/manifiestos, originales pueden permanecer donde están; Actions retención/preservación.
Circuito por evidencia: 1 matriz vigente, identificar alcance; 2 manuscrito/protocolo, descripción/condiciones; 3 localizar GitHub/local/Actions; 4 verificar procedencia/identidad/correspondencia/integridad; 5 seleccionar material público autorizado; 6 expediente Starlight resultados/límites/trazabilidad. No repetir experimentos cerrados; registrar faltantes y estudiar recuperación antes de otras actuaciones. Acceso solo lectura a originales; no modificar/eliminar/reorganizar históricos, no carga masiva, no reruns sin autorización, no inventar resultados/hashes/referencias/enlaces, verificar permisos antes publicación, registrar discrepancias manuscrito/material, separar ciencia/divulgación.

## B06 — Candidatos locales y verificación diferida (pp.25–29)
Inventario de ubicaciones Source Inventory B06, no registros de artefactos verificados. PT0.3 raíces; SP3 vinculación individual matriz→expediente→datos/resultados/artefactos, hashes dirigidos cuando proceda. Backups y manifiestos congelación C10C002/MT5 candidatos reconciliación. No inferir identidad de ZIP Full Chain por nombre ni convertir auditoría diagnóstica C10-S en resultado confirmatorio. No repetir experimentos para recuperar información conservada. Rutas relativas/alias, no rutas personales absolutas.
