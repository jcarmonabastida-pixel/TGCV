# PT0-C-ADMINISTRATIVE-EVIDENCE-001 — Recepción administrativa

Fecha: 2026-12-11. Fuente: capturas de Dirección revisadas en conversación. Registro textual de observaciones, no copia de capturas ni verificación independiente mediante API administrativa.

| Control | Observación | Dictamen |
|---|---|---|
| Ruleset | TGCV Web - Codex real branch protection, Active, objetivo exacto web/pt0-codex-real, cuatro reglas: creación, actualización, eliminación y force push restringidos | Configuración visible PASS; 0 ramas coincidentes, efectividad pendiente |
| Excepciones | Repository admin, Always allow; sin otras excepciones visibles | Excepción administrativa explícita, no garantía contra administrador |
| Colaboradores | 0 directos; repositorio público | Inventario visible |
| Actions | Token predeterminado lectura contents/packages; creación y aprobación PR desactivadas | PASS de configuración por defecto; YAML efectivo pendiente |
| Actions global | Todas las actions permitidas; pin SHA global no exigido | No ampliar permisos; exigir pin y permisos mínimos en candidato |
| Entorno | tgcv-codex-feedback, regla de rama previamente verificada, 0 ramas coincidentes, OPENAI_API_KEY presente; sin reviewers ni temporizador, bypass administrativo desmarcado | Configuración visible; asociación efectiva de clave y job J02 pendiente |
| App | ChatGPT Codex Connector, acceso a todos los repositorios, escritura actions/code/issues/PR/workflows | Privilegios amplios preexistentes; no excepción ruleset ni exposición al worker; no cambiar alcance global sin autorización |
| Cuenta API | tgcv-web-codex, Member, clave activa asociada a TGCV-Web, Restricted | Identidad administrativa acreditada |
| Modelo | gpt-5.5 permitido en proyecto | PASS administrativo, acceso efectivo pendiente |
| Clave | List models Read, Responses Write, demás capacidades de modelo visibles None; interfaz indica cuatro permisos seleccionados | Parcial: no se identifican exhaustivamente cuatro permisos; no ampliar |
| Economía | Proyecto 0/10 USD, límite enforced; clave límite estricto mensual 10 USD visible; alertas 8/10 USD; saldo 10,79 USD, autorecarga OFF | PASS de configuración visible; verificar margen antes de cada caso |

No publicar capturas originales, identificadores de clave, datos personales ni secretos en repositorio público. No se acredita correspondencia criptográfica entre secreto GitHub y clave API mediante estas capturas.

## Continuidad

C01–C04 STOP. Preparar candidato sin API: transporte productivo restringido, conexión consumidor terminal externo J03/J04, identidad y permisos efectivos del workflow, verificación de ruleset tras creación administrativa autorizada de rama desde candidato exacto. No crear rama ni modificar main, permisos, secretos o reglas en este registro. No repetir B12, CF03/B10, H01–H06 ni ensayo de frontera ficticia. 3/7 despachos consumidos, cuatro reservados C, USD 10, Plus-first. PT0 abierto, F1 no iniciada. No autoriza despacho ni gasto.
