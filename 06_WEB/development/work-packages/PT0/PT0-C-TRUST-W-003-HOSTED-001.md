# PT0-C-TRUST-W-003 · Ensayo hospedado autorizado

Autorización [DEC-PT0-C-TRUST-W-003 en c90e0b70](https://github.com/jcarmonabastida-pixel/TGCV/commit/c90e0b705f806495139a33e4f44e3dcb1e3fea22). Se aplicó DEC-DEV-ADMIN-CONTINUITY-001. Fuentes: [paquete revisado](PT0-C-TRUST-W-003/README.md), [dictamen independiente previo](PT0-C-TRUST-W-003-INDEPENDENT-REVIEW-001.md), [W-001](PT0-C-TRUST-W-001.md) y [W-002](PT0-C-TRUST-W-002.md).

## Candidato y preflight

- Reaplicación desde `9b9901e95e2a0e174cb3f4517fab1120fbf95f32`, coincidencia de las 11 rutas del inventario y los cuatro hashes. Árbol exacto `8101214c1bbfac6101afde7462d6a2ae10d8b398`, parche SHA-256 `247283ad6af55e501d26317862e0d7f567f48ea4a0c0332eeb8f3a59f46eacf8`, ancla económica inerte. Sin modificaciones adicionales.
- Workflow 446927310 activo y registrado en la ruta prevista. YAML, sintaxis Bash, inputs, Ubuntu 24.04 estándar y permisos de solo lectura del job terminal verificados. El único entorno de pago corresponde a J02, excluido del modo witness. El repositorio es público y el cómputo estándar previsto cuesta USD 0 según la tarifa aplicable.
- Push fast-forward exclusivo en `web/pt0-c-trust-witness`. Relectura remota del commit [`a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe`](https://github.com/jcarmonabastida-pixel/TGCV/commit/a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe), padre, árbol y bytes del workflow. Antes del único despacho, GitHub solo mostraba los dos runs históricos en la rama, cero checks en el nuevo SHA, cero despliegues y ninguna anomalía visible en eventos. La limitación de lectura de webhooks/Apps quedó cubierta por la regla de continuidad.
- El fixture C03 resultante se reconstruyó por separado en un índice Git. Árbol esperado `4dcad03d6eda1d9d1139270360c96f9b9644b61c`; SHA-256 del lockfile `ffaa80f809daa5b58f1c83402fb18488af12c5f6bbc8eac1424b376acbd68da8`.

## Resultado hospedado

**W-003 FAIL en la preparación del fixture, antes del lanzamiento de J04.** El diagnóstico sanitizado acota el fallo a una fase previa a la reversión del parche, el archivo TAR y Bubblewrap. No identifica cuál comando Git falló dentro de esa fase. El resultado no demuestra una vulneración efectiva de la frontera y no explica retrospectivamente la causa exacta de W-002.

| Evidencia | Resultado |
|---|---|
| Run | [48796482215](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48796482215), workflow 446927310, SHA técnico exacto, modo witness C03, evento `workflow_dispatch`, intento 1, `completed/failure`. El POST único devolvió HTTP 204. |
| Identidad y nonce | `250c48d463ecea342c0ccadd49a47eae` coincide con el input del único despacho y el título registrado por GitHub. Gate PASS. La vinculación del nonce en un recibo de éxito J04 queda sin verificar porque no se produjo ese recibo. |
| Ventana UTC | 13:53:06–13:53:56, **50 s** desde creación hasta conclusión. [Job terminal 150022882274](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48796482215/job/150022882274) 13:53:10–13:53:56, **46 s**. |
| Aprovisionamiento | Checkout, setup de Node 22.23.5/npm 10.9.9 y preparación exterior PASS. Log: 562 paquetes y Chromium 159.0.8154.6/revisión 1255 verificado con perfil AppArmor de ruta exacta. La limpieza confirmó que se retiraron perfil y directorio. |
| Diagnóstico | A las 13:53:52.8935655 UTC el log del job exacto emitió `PT0-J04 phase=WITNESS_FIXTURE error=SUBPROCESS rc=128`. El wrapper del paso salió con código 1. No se imprimieron argumentos ni stderr del subprocess causante en ese registro. |
| Artefactos y coste | Cero artefactos en la lista remota; publicación omitida. J01, J02 y C04_negative omitidos. Cómputo estimado de USD 0 según tarifa del runner estándar público; sin extracto de facturación independiente. API real USD 0. |

SHA-256 de las respuestas REST recuperadas: run `a1a29f1db1b014533c0521f44598fe5f09f49ca823729ca31ea86a95e37865b4`, jobs `8b23b8f9a521ff2110e9cbfd6a95fc8d1ff37972f744b228a5242140d9c28817`, artefactos `244563f989470892c537c9a4622920af0d228ee4528f7d00c64a06d6cd95856c`. Log recuperado mediante el conector GitHub para el job exacto, contrastado con el estado REST.

## Matriz de puertas

| Puerta | Estado |
|---|---|
| R01 | Ancla inerte. Pendientes implantación de custodia y cotejo de huella. |
| R02 | Identidad, título, nonce de despacho y Gate W comprobados. Falta prueba de nonce en el recibo positivo J04 y consumidor terminal de productores. |
| R03 | Aprovisionamiento exterior PASS y diagnóstico de fase confirmado. Sin evidencia positiva de J04: ejecución aislada, instalación offline, namespaces, AppArmor efectivo, egreso, ausencia de credenciales, montajes de solo lectura y filtros seccomp Chromium siguen pendientes. |
| R04 | Publicación auxiliar del árbol exacto verificada. Rama operativa ausente y publicación protegida STOP. |
| R05 | API productiva STOP. Sin invocación ni acceso al entorno de pago. |

Para una actuación posterior, el diagnóstico puede distinguir con subfases fijas los comandos Git de preparación del fixture, especialmente inicialización, fetch local, checkout y creación del commit sintético. Cualquier cambio técnico o nuevo ensayo queda fuera del mandato consumido por W-003. **6/10 despachos consumidos, cuatro productores reservados, cero reintentos, PT0 abierto y Fase 1 sin iniciar.** C01–C04 y publicación operativa en STOP. Plus preferente y límite API USD 10. No hubo cambios de main, permisos, secretos ni rulesets.
