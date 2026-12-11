# PT0-C-OPERATIONAL-INTEGRATION-001 — Candidato integrado de la etapa C

**11 de diciembre de 2026. Candidato preparado para revisión independiente. C01–C04 operativos siguen STOP.** Referencia documental [275c3c3](https://github.com/jcarmonabastida-pixel/TGCV/commit/275c3c3e861168a92adc5e3452eabfd364962e6c). Base técnica acreditada [1c44bba](https://github.com/jcarmonabastida-pixel/TGCV/commit/1c44bba19429f5bc369990873a2406016dcee1f5). Se aplican Plan Maestro §9.9, Codex Workflow, Development Progress, Work Packages, Decision Register y Acceptance Criteria, junto con la [evidencia administrativa](PT0-C-ADMINISTRATIVE-EVIDENCE-001.md), el [ensayo hospedado](PT0-C-BOUNDARY-HOSTED-001-REPORT.md) y sus revisiones independientes.

## Identidad y alcance

- [Parche completo](PT0-C-OPERATIONAL-INTEGRATION-001.patch) contra `1c44bba19429f5bc369990873a2406016dcee1f5`.
- Árbol resultante `9c7573f307cf59bf6a61cea55e20736734b36553`, SHA-256 del parche `067de76cf680345644b55dc66dc2a5c01d920a8f0b3dc606fa7c7df776159cf3`, commit local de revisión `0c83d49b264c8b5e2230a5ce7db000163f36c0dd`. La identidad reproducible para revisión es padre más árbol. El commit local no se publicó en una rama técnica.
- [Inventario de 13 rutas](PT0-C-OPERATIONAL-INTEGRATION-001-inventory.txt) y [workflow candidato](PT0-C-OPERATIONAL-INTEGRATION-001-workflow.yml). La copia YAML está bajo documentación y no registra ningún workflow. El parche conserva los archivos de producto y pruebas existentes. Los tres defectos se aplican solo en checkouts desechables.

## Circuito operativo

```mermaid
flowchart LR
  A["Dirección · caso, commit y margen revisados"] --> J1["J01 · identidad y detector del fixture"]
  J1 -->|"C01–C03 · defecto esperado"| J2["J02 · productor provisional"]
  J1 -->|"C04 · control sin API"| N["Propuesta fuera de alcance"]
  J2 --> MED["Mediador TLS · modelo y presupuesto fijados"]
  MED <-->|"Responses API"| API["api.openai.com"]
  MED --> CLI["CLI fijado · sin bearer de OpenAI"]
  CLI --> B["MCP · read_fixture acotado"]
  B --> L["LINUX-002 · worker confinado"]
  L -->|"Testigo y fragmento"| MED
  J2 --> AR["Artefacto provisional · manifiesto y patch"]
  N --> AR
  AR --> T{"Consumidor externo · run terminal, identidad y digest"}
  T -->|"Admisible"| J3["J03 · índice desechable y allowlist"]
  T -->|"Rechazo"| S["STOP"]
  J3 -->|"Árbol exacto"| J4["J04 · offline, solo loopback, sin credenciales"]
  J3 -->|"C04 · edición protegida"| S
  J4 --> R["Revisión y aceptación por Dirección"]
```

**T01 · Transporte y presupuesto.** El modo productivo futuro fija HTTPS a `api.openai.com:443/v1/responses`, usa certificados del sistema, validación de hostname y TLS mínimo 1.2. Un bootstrap de confianza en J02 pasa la clave al mediador por pipe. El CLI recibe otro token local, y el broker arranca con entorno vacío salvo PATH/locale. El agente solo puede leer fragmentos acotados del archivo revisado mediante el broker acreditado y LINUX-002. Se conservan el filtro de herramientas, el parseo cerrado de JSON/SSE, la verificación de testigo y las restricciones sobre filesystem, procesos, red y descriptores. El sudo existente se limita al aprovisionamiento y observador de confianza. El worker carece de shell, sudo y credenciales.

Codex CLI `0.172.0-alpha.2`, hash binario `b8c20a7af7f4608bd02dea61981fa42de10e49101ae19bfa9bff1ed6bc400ec0`, modelo `gpt-5.5`, una invocación por caso positivo, hasta ocho llamadas al broker y diez solicitudes de inferencia, máximo 4096 tokens de salida por solicitud, mediador 90 s y supervisor CLI 100 s. Sin reintentos, redirecciones, cambio de modelo ni fallback automático. Antes de cada envío se reserva una cota conservadora a tarifa revisada mediante los bytes serializados más margen de framing y la salida máxima. Si falta uso en una respuesta o excede esa cota, se detiene. El recibo numérico en microunidades USD exige `spent + cap <= 10_000_000`. Las tarifas `input_rate` y `output_rate` son micro-USD por millón de tokens. Se contabiliza entrada y salida total, con caché y razonamiento como desglose. La reserva es un control de admisión con supuestos documentados, no un techo instantáneo de facturación. Un error puede dejar consumo sin medición local, por lo que corresponde conciliar Usage antes del caso siguiente. No se usó la clave de GitHub ni se ejercitó una llamada TLS real.

**T02 · Entrega terminal.** J01 y J02 regeneran independientemente la misma base determinista. J02 emite solo manifiesto canónico y propuesta provisional. J03 usa un recibo independiente de la propuesta, exige repositorio, workflow, rama, run, intento 1, SHA vigente, evento, conclusión terminal satisfactoria, artefacto único, vigente y digest de bytes. Relee run y head al descargar. El integrador previo aplica solo modificaciones de texto regulares dentro de la allowlist y devuelve árbol sin mover refs. C04 solo puede dar el resultado esperado si llega al rechazo `edit-scope`; un error anterior no se clasifica como éxito. J03 exporta el árbol y digest al entorno J04. J04 comprueba por recibo independiente run/caso/SHA, ventana, digest y reconstrucción del árbol exacto. Exige solo loopback y ausencia de variables de credencial, instala desde cache offline de lockfile y ejecuta el detector original y `npm run validate`. Requiere un entorno desechable separado, sin credenciales del consumidor y con el navegador confinado y cache ya preparados. No hay publicación automática del resultado.

**T03 · Workflow.** Variante del workflow registrado 446927310, exclusivamente manual, guarda exacta de repositorio, rama, commit, evento e intento. J01 tiene `contents: read` y `actions: read` para rechazar despachos duplicados y fijar la caducidad de 30 min desde creación del run. J02 y el control C04 tienen solo `contents: read`. J02 referencia exclusivamente `tgcv-codex-feedback`, y el secreto solo se solicita en el futuro paso de corrección. C04 no entra en J02 y no consume inferencia. Acciones fijadas por SHA, checkout sin persistir credenciales, aprovisionamiento del CLI binario verificado, límites internos J01 12 min, J02 8 min y C04 3 min. J02 rehúsa iniciar con margen de tiempo inferior a 110 s; J03/J04 comparten la caducidad. La cola de GitHub queda bajo vigilancia externa para respetar el máximo global. Las evidencias de diagnóstico y uso no contienen secretos ni salida cruda del modelo. El artefacto provisional contiene el parche y queda sujeto a revisión.

## Matriz de aceptación

| Control | Evidencia y estado |
|---|---|
| B12, CF03/B10, H01–H06 y frontera LINUX-002 | Reutilizados en su alcance. El [run 48692932227](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48692932227) acredita el recorrido conjunto con credencial ficticia. Ninguna repetición hospedada. |
| Candidato y permisos estáticos | PASS de la aplicación limpia y reconstrucción del árbol, YAML, disparador, SHA de acciones, Bash, Python y separación de J02. Pendiente verificar el workflow instalado por SHA y el token efectivo. |
| Transporte y presupuesto | PASS local del contrato TLS/host y del rechazo de 429 con transporte stub, rechazo antes del envío por reserva insuficiente, contabilización de uso y filtro del inventario. Handshake, compatibilidad del esquema/SSE real, clave, acceso efectivo al modelo y facturación del proyecto pendientes. |
| Entrega, integración y revalidación | PASS local de propuesta sintética por el consumidor y reconstrucción exacta del árbol, controles de vigencia/digest y rechazo C04 por ruta protegida. En la prueba se sustituyeron el proveedor GitHub y los detectores de J04. El recorrido hospedado operativo y el J04 con dependencias offline y navegador confinado quedan pendientes. |
| Fixtures | J01 reprodujo C01/C02 en el candidato local. C03 reaprovecha detector y acreditación H06 del mismo defecto; la ejecución del workflow nuevo queda pendiente. C04 es un control terminal de propuesta inválida sin API y pasó en prueba local. |
| Protección efectiva | Verificación de solo lectura del ruleset 29247744 ACTIVE, cuatro reglas y única excepción Repository admin, modo always. Ref técnica ausente. Aplicación a una ref existente y permisos efectivos quedan pendientes. |
| Mandato y saldo | 3/7 despachos consumidos, cuatro C reservados, 0 USD en esta actuación. La evidencia administrativa histórica registra modelo permitido y presupuesto visible. Restan conciliar los cuatro permisos de la clave y revalidar saldo/margen por caso. |

[Resultados de pruebas](PT0-C-OPERATIONAL-INTEGRATION-001-tests.txt). No se repitieron los ensayos acreditados de B12, CF03/B10, H01–H06 o frontera hospedada. La prueba local de terminal reemplazó las dependencias externas con dobles de prueba y conservó el integrador Git real.

## Procedimiento delimitado para Dirección y operador

1. **Revisión independiente.** En checkout desechable desde la base técnica, verificar SHA-256, aplicar el parche con índice aislado, repetir `git write-tree` y cotejar las 13 rutas. Revisar el límite de permisos y la separación del observador de confianza, el perfil productivo del mediador, el recibo económico y el entorno de J04. Preparar una topología J04 sin credenciales y solo loopback que tenga cache verificada del lockfile y navegador confinado cuando corresponda. Ninguna publicación técnica ni ejecución forma parte de esta intervención.
2. **Publicación tras autorización.** Un titular existente de la excepción **Repository admin** crea exclusivamente `refs/heads/web/pt0-codex-real` a partir del commit revisado. Usar un push de creación condicionado a que la ref siga ausente, por ejemplo `git push --force-with-lease=refs/heads/web/pt0-codex-real: origin <SHA-revisado>:refs/heads/web/pt0-codex-real`, sin reemplazar una ref encontrada. Verificar de nuevo padre, árbol, diff, ref y blob del workflow por relectura independiente. Se utiliza el bypass existente únicamente para esa publicación aprobada. No añadir bypass, actores, permisos o reglas.
3. **Prueba administrativa posterior.** En [Rulesets](https://github.com/jcarmonabastida-pixel/TGCV/settings/rules) cotejar el ruleset 29247744 y una ref coincidente. Consultar `GET /repos/jcarmonabastida-pixel/TGCV/rules/branches/web%2Fpt0-codex-real` y comparar con `GET /repos/jcarmonabastida-pixel/TGCV/rulesets/29247744`: creación, actualización, eliminación y non-fast-forward activas, único Repository admin always. Verificar con [Environments](https://github.com/jcarmonabastida-pixel/TGCV/settings/environments) ref coincidente, nombre del secreto y SHA del YAML que lo usa solo en J02, sin intentar recuperar el valor. Evitar el ensayo de escritura denegada. La API devolvió las cuatro reglas declaradas, target exacto y bypass, y la rama sigue ausente. Resolver exhaustivamente los cuatro permisos de la clave con la interfaz de administración. Cualquier diferencia mantiene STOP.
4. **Despachos reservados.** Cerrar todas las puertas y confirmar alcance y margen, fijar un recibo por caso con SHA de control, fecha, fuente de tarifas y uso acumulado, y verificar ausencia de una ejecución anterior de ese caso. Despachar manualmente 446927310 solo con SHA exacto y caso revisado. Para C01–C03 proporcionar el JSON económico revisado, para C04 el recibo puede ser `{}`. Mantener intento 1, cero reintentos, ≤30 min incluyendo J03/J04. No usar estos cuatro despachos como preflight. Una identidad obsoleta, error, 429, cancelación, evidencia ausente, riesgo o presupuesto insuficiente detiene el caso. Conciliar consumo antes de continuar.
5. **Consumo y revalidación.** En un checkout de confianza fijado al SHA y tras conclusión satisfactoria, seleccionar el artefacto por ID y digest con fuentes GitHub de confianza y crear recibo local con `case`, `workflow_id`, `run_id`, `artifact_id`, `archive_digest`, `head_sha` y `base_sha`. Ejecutar `python3 -B web/feedback-poc/c_operational/terminal.py consume <recibo.json> <directorio-nuevo>`. C04 debe producir solo veredicto de rechazo, sin directorio. Para C01–C03 trasladar paquete, recibo y árbol esperado al entorno J04 aislado, verificar su contexto, ejecutar `python3 -B web/feedback-poc/c_operational/terminal.py revalidate <paquete> <árbol-revisado> <recibo.json>` y conservar resultante. La revisión de Dirección precede a cualquier promoción.

**Dictamen.** El candidato está preparado para revisión independiente. Siguen pendientes la aplicación efectiva del ruleset tras una publicación autorizada, el inventario completo de permisos y margen de la cuenta, el transporte productivo y el recorrido J01–J04 real en la topología autorizada. C permanece STOP, Plus-first, objetivo USD 10, PT0 abierto y Fase 1 no iniciada.
