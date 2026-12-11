# PT0-C-INTEGRATED-ACCEPTANCE-001 · Dictamen independiente de las dos cautelas

**Fecha:** 2026-12-11. **Dictamen:** **APTO para preparar una futura acreditación hospedada delimitada, condicionado al preflight de seguridad/coste y a autorización expresa de publicación técnica y nuevo despacho.** Las dos cautelas están resueltas en el **diseño del candidato** y respaldadas por pruebas locales reportadas. **NO** hay acreditación hospedada positiva de J04/Chromium, cierre de R03 ni autorización de ejecución. C01–C04 y publicación operativa continúan en STOP.

## 1. Fuentes exactas y revisión independiente

- [Paquete consolidado, commit `b2b572bd69b03eac986032849e0d11203ae6065e`](https://github.com/jcarmonabastida-pixel/TGCV/tree/b2b572bd69b03eac986032849e0d11203ae6065e/06_WEB/development/work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-001) recuperado por conector GitHub: `README.md`, `SHA256SUMS`, `candidate.patch`, `inventory.txt`, `tests.txt`, `tree.txt`.
- Cautelas de [dictamen independiente de la resolución integrada](PT0-C-INTEGRATED-RESOLUTION-INDEPENDENT-REVIEW-001.md): (a) procesamiento del TAR antes de la frontera J04; (b) el campo `identity_verified` no demostraba la identidad completa de GitHub.
- Base técnica `web/pt0-c-trust-witness@a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe`, árbol `8101214c1bbfac6101afde7462d6a2ae10d8b398`. Se comprobó HEAD técnico sin cambio respecto a W-003; el candidato continúa **solo en paquete documental**.
- La revisión empleó relectura completa de los 11 diff/hunks y los blobs originales, cálculo independiente de SHA-256 de los cuatro artefactos, aplicación de contextos sobre contenidos Git de la base, SHA-1 de blobs y reconstrucción del árbol Git desde las entradas del repositorio. **No se reejecutaron las 28 pruebas Python ni las cuatro JS del productor, no se corrió un runner hospedado y no se publicó código**.

## 2. Integridad e identidad del candidato: PASS independiente

| Control | Evidencia |
|---|---|
| Archivo del paquete | 6/6 archivos documentales recuperados del commit exacto |
| SHA-256 `candidate.patch` | `14e5100b1233d350b141cd6a5af7fe14ec652c6586759e9f4094b783e66bf5e0` recalculado, PASS |
| SHA-256 inventario, árbol y pruebas | 3/3 recalculados y coincidentes con `SHA256SUMS`, PASS |
| Inventario / diff | 11/11 rutas exactas; 7 modificadas, 4 nuevas; solo `.github/workflows/tgcv-web-feedback-linux-002.yml` y `web/feedback-poc/c_operational/` |
| Objetos Git anteriores | 7/7 originales coinciden con la base; cuatro nuevas rutas no existían |
| Reconstrucción de archivos | Los 11 hunks se aplicaron sin discrepancias de contexto; los SHA-1 de 11/11 blobs posteriores coinciden con `index` del parche |
| Árbol base calculado | `8101214c1bbfac6101afde7462d6a2ae10d8b398`, PASS |
| Árbol candidato calculado | `43ed7475d54c1fce6621784ae1de7368ad380bc6`, PASS |

La identidad se ha reconstruido **independientemente** de la declaración del productor; los cálculos no implicaron crear commits ni refs remotas. La referencia intermedia `fee503b74f92ccab20a7cc533247e68da4eeda44` se conserva en su paquete anterior; el árbol **final** de esta versión es `43ed7475d54c1fce6621784ae1de7368ad380bc6`.

## 3. Cautela 1: TAR exterior, alcance y seguridad

**Hallazgo favorable por inspección estática:** `tree_archive.py` implementa un lector delimitado y una reconstrucción directa de objetos Git. La fase anterior al sandbox llama `verify_archive(..., target=None)`: sin extracción, sin procesos Git para interpretar el contenido, sin aplicación de filtros de Git ni ejecución de scripts/payload. `export_git_archive` invoca el Git confiable para exportar un árbol/commit revisado y limita la salida mediante `prlimit` y un archivo nuevo; la verificación comprueba SHA-256 del flujo y SHA-1 del árbol reconstruido.

**Límites implementados:** TAR regular sin compresión y `O_NOFOLLOW`, tamaño de archivo TAR hasta **128 MiB**, máximo **8192 cabeceras**, carga útil agregada **112 MiB**, fichero individual **32 MiB**, profundidad de ruta **32**, extensión PAX local restringida a `path` de hasta **1024 bytes**. Se validan formato USTAR, tipos regular/directorio o PAX acotado, rechazos de enlaces y entradas especiales, secuencia de padres, nombres reservados `.git`, rutas absolutas/ascenso, separadores extraños, entradas repetidas, tamaños/padding/trailer y digest final. El árbol se calcula por bytes y modos; no se confía en un checkout recreado por filtros.

**Segunda frontera preservada:** en J04, `prepared_tree(..., target=root)` materializa archivos regulares/directorios privados solo después de comprobar el límite y en un directorio temporal; la comparación de digest/árbol se realiza otra vez **dentro** del worker aislado y **antes** de instalar offline o ejecutar el navegador. Los límites de tamaño y cantidad se aplican también a esa materialización.

**Pruebas reportadas por el productor:** TAR real de 3290 archivos, 211 directorios, ocho cabeceras PAX y 94.507.145 bytes; pruebas de archivo normal, ejecutables, rutas largas PAX, tamaños negativos, enlaces, duplicados, especiales, cabeceras/trailer, rutas, digest y árbol incorrectos. Estas pruebas constan en `tests.txt`, **no reejecutadas** aquí. La revisión no acredita inmunidad general ante cualquier clase de TAR arbitrario, pero el contrato se ha restringido significativamente y conserva **fail closed** en las rutas contempladas.

**Límite:** no se ejecutó el proceso J04 hospedado; las garantías del kernel, AppArmor, mounts y ejecutables se deben observar en el runner para acreditar R03.

## 4. Cautela 2: semántica y vinculación de STOP

**Hallazgo favorable por inspección estática:**

1. El **Gate de GitHub** de la rama técnica verifica identidad del repositorio, workflow ID, run, intento 1, evento `workflow_dispatch`, HEAD/ref, título y nonce; en consumo añade identidad de la ejecución productora y sus condiciones.
2. El Gate emite un registro canónico de alcance `terminal_dispatch_gate` con `run_id`, `window_run_id`, SHA, ref, caso, modo, nonce, fecha de inicio y vencimiento, y SHA-256 del registro. Los tres pasos gestionados reciben tanto el registro como el digest.
3. `hosted_step.checked_admission()` comprueba digest con `hmac.compare_digest`, esquema y serialización canónica, igualdad con variables reales de Actions, ref/mode, intento 1, ventana de 1800 segundos y consistencia del run ventana. Si falla, **no ejecuta el hijo ni fabrica un artefacto de admisión exitosa**.
4. Si el hijo falla tras la admisión, `hosted_step` crea un artefacto de tipo `terminal_diagnostic`, con `result=STOP`, `j04_positive_evidence=false`, registro/digest de admisión y **solo** fase/categoría/código sanitizados. No existe `identity_verified`. La prueba positiva se publica en una ruta y nombre separados, condicionada al éxito del paso terminal y a los controles de J04.
5. Se conserva rechazo sin fallback, entorno sin credenciales en el worker, plazos y limpieza. La falta de un artefacto STOP por fallo externo al paso instrumentado nunca debe interpretarse como PASS.

**Matiz importante:** el registro y SHA-256 de admisión son una **atestación contextual del Gate confiable de Actions**, no una firma criptográfica independiente ni una prueba autónoma de GitHub fuera del workflow. El juicio favorable depende de que el Gate efectivamente haya ejecutado sus validaciones y de que los outputs sean producidos por ese paso controlado. No extrapolar un `terminal_diagnostic` a una prueba positiva de J04.

**Pruebas reportadas:** negativas de SHA, run, intento, nonce, modo, caso, ref, plazo, digest, esquema, ausencia de admisión, contenido sensible en stderr y exclusión del hijo en fallo de admisión. Comprobados por inspección de `test_acceptance_closure.py` y las pruebas regresivas anteriores, no ejecutadas aquí.

## 5. Evaluación de otras interfaces y cobertura

- Contrato `fixtures.fixture()` corregido para shallow/full, con origen Git local, SHA y árbol exactos, sin cambiar la ruta de inferencia. Las pruebas del productor vuelven a reportar la reproducción de Git shallow y equivalencia de cuatro casos con Git 2.56.1.
- Workflow Linux-002: preflight de fixture en J01/J02/C04, preflight de TAR/handoff terminal **antes** de instalar Node/npm/Chromium, materiales auxiliares en staging privado, digests y nonce vinculados, limpieza condicionada y artefactos STOP/success separados.
- La rama W técnica publicada sigue en `a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe`. No se ha actualizado ningún workflow operativo en el repositorio. No hay un nuevo run W ni un PASS hospedado de J04.
- Registro productor: **28 pruebas Python PASS en 31,676 s**, cuatro comprobaciones JavaScript PASS, YAML/sintaxis y recorridos sintéticos; Cloud se detiene con `LAUNCH_APPARMOR/REJECTED/NA` sin prueba de éxito, acorde con el entorno restringido.
- La inspección independiente no vio una relajación deliberada de AppArmor, Bubblewrap, namespaces, política de red, montajes, capacidades, instalación offline, pin del navegador ni seccomp Chromium. Su efectividad en el runner permanece **pendiente**.

## 6. Matriz de puertas

| Puerta | Dictamen |
|---|---|
| **R01** | Ancla pública inerte; custodia Ed25519 cifrada y cotejo de huella pendientes. STOP productivo. |
| **R02** | Handoff de W y semántica de admisión reforzados en candidato; productores/consumidores reales y recibo firmado positivos pendientes. |
| **R03** | **APTO condicionado para una futura acreditación hospedada**, sin PASS de J04 ni Chromium. Las dos cautelas se consideran cerradas **a nivel de diseño y pruebas locales**, sujeto a observación hospedada. |
| **R04** | Documentación integrada verificada; rama auxiliar sin el candidato nuevo, rama operativa ausente; publicación operativa STOP. |
| **R05** | API productiva STOP; consumo real reportado USD 0; límite USD 10 y Plus preferente. |

## 7. Decisión de continuidad propuesta

El candidato de árbol `43ed7475d54c1fce6621784ae1de7368ad380bc6` está listo para **plantear a Dirección** una publicación auxiliar y una ejecución W **expresamente autorizadas**, tras preflight final de coste, permisos, triggers, identidad y diff. No reutilizar un despacho anterior, no reintentar un run fallido y no inferir que el PASS de W cerraría automáticamente R01/R02/R04/R05.

**No aprobados ni ejecutados mediante este dictamen:** publicación de rama técnica, workflow_dispatch, gastos de API, productores/consumidores C, branch operativa, cambios de `main`/permisos/secretos/rulesets ni despliegue. **6/10 despachos consumidos, cuatro productores reservados; ningún W adicional autorizado; PT0 abierto, Fase 1 no iniciada, C01–C04 y publicación operativa STOP.**
