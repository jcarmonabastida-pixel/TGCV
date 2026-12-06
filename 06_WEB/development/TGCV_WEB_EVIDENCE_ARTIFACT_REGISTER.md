# TGCV — Registro de artefactos científicos

## 1. Propósito y alcance

Conectar cada expediente científico con sus artefactos originales independientemente de almacenamiento. GitHub conserva gobernanza, manuscritos, decisiones, matriz y trazabilidad; los datos históricos pueden permanecer en local y los artefactos Actions sujetos a retención. No subir todos los datos originales: conservar registro y manifiestos en GitHub.

## 2. Esquema obligatorio de cada registro

| Campo | Descripción |
|---|---|
| Identificador | Evidencia y experimento asociados |
| Afirmación científica | Relación con matriz vigente |
| Manuscrito | Ruta y versión Git |
| Código | Rama, commit y ruta |
| Artefacto | Nombre del archivo o paquete |
| Almacenamiento | Local, GitHub o Actions |
| Localizador | Ruta relativa o identificador |
| Integridad | SHA-256 cuando disponible |
| Verificación | Localizado, verificado o pendiente |
| Publicación | Autorizado, restringido o pendiente |

Interpretar los estados sin confundir localización con verificación: localizado acredita una ubicación candidata; verificado exige comprobar procedencia, identidad, integridad y correspondencia con el expediente; pendiente identifica comprobaciones o carencias no resueltas. Si SHA-256 no está disponible, registrar explícitamente la carencia y las comprobaciones realizadas, sin inventar valores ni dar por acreditada la integridad. La autorización de publicación del artefacto no sustituye la autorización general de publicación de la web.

## 3. Registro operativo

| Identificador | Afirmación científica | Manuscrito | Código | Artefacto | Almacenamiento | Localizador | Integridad | Verificación | Publicación |
|---|---|---|---|---|---|---|---|---|---|

Sin entradas verificadas individualmente en este punto. Incorporar registros durante localización y comprobación; no inventar hashes ni localizadores. Las ubicaciones candidatas se detallan en Source Inventory, sección 11, y Local Sources Configuration Guide. PT0.3 acredita ubicación, no identidad, integridad o correspondencia científica. SP3 vinculará cada artefacto con la matriz y expediente; no repetir experimentos ni calcular masivamente hashes en F0.

## 4. Circuito de preparación de cada evidencia

1. Matriz vigente: identificar evidencia y alcance científico.
2. Manuscrito y protocolo: recuperar descripción y condiciones experimentales.
3. Localización: consultar GitHub, almacenamiento local y Actions.
4. Integridad: comprobar procedencia, identidad y correspondencia.
5. Selección pública: determinar qué resultados y archivos pueden publicarse.
6. Expediente Starlight: presentar resultados, límites y trazabilidad.

No repetir experimentos cerrados. Si falta un artefacto, registrar limitación y estudiar recuperación antes de otra actuación. Comprobar disponibilidad y retención de artefactos Actions antes de afirmar que son recuperables. Consultar únicamente fuentes habilitadas conforme a Authorized Source Map y Local Sources Configuration Guide; la localización histórica no concede permisos efectivos. Los artefactos locales tienen igual valor probatorio cuando se acreditan procedencia, identidad e integridad.

## 5. Reglas permanentes

- Acceso de solo lectura a los datos experimentales originales.
- No modificar, eliminar ni reorganizar artefactos históricos.
- No incorporar masivamente datos locales al repositorio Git.
- No ejecutar nuevamente experimentos sin autorización.
- No inventar resultados, hashes, referencias ni enlaces de descarga.
- No publicar datos o artefactos sin verificar sus permisos.
- Registrar las discrepancias entre manuscritos y resultados materiales.
- Mantener separados los activos científicos y los activos divulgativos.
