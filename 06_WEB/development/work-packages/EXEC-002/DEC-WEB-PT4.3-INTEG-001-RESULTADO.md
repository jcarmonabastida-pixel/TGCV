# DEC-WEB-PT4.3-INTEG-001 · Control de ejecución

[Mandato registrado](https://github.com/jcarmonabastida-pixel/TGCV/commit/267dc570caf22cf1e5cf506695a97142c5f47497) · 14 de diciembre de 2026 UTC. [Antecedentes, admisión y custodia](PT4.3-QA-001-REV-001-RETORNO.md). [Ficha de revisión humana ES/EN](DEC-WEB-PT4.3-INTEG-001-HUMANA.md).

## Corte previo a publicación

- F1 remota web/pt1-1-continuidad sigue en d82330cd8b396030c664c5fea8a5e271dba83463. Sujeto local limpio 412b1810be43c91d1d34dab1d7b900c5414b9862, árbol b18d938f2c99155406f125515bf89b9ea76e1a72. 13 rutas. Sin cambio en el Playground. No hace falta componer con otro árbol mientras F1 permanezca idéntica.
- Coordinador local 662f882fd274c133d60701da973a6ff83710a2c9, árbol f2823a74af29fb213b63d89b487ac0a5e83710c6, base 005a19ee16af7e9aa8ffd091fb589f01fa7f393e. 14 rutas. Se comparó cada elemento con el ZIP recibido y se verificó SHA256SUMS. Plantilla idéntica en la ruta registrada. Actionlint conforme. Sin incorporar el ZIP ni pruebas privadas. Dos paquetes Git incrementales locales verificados, independientes de los árboles de trabajo.
- Diffs de ambos objetos revisados para difusión técnica. Sin secretos detectados ni datos de participantes. Coinciden interfaz de despacho y preparación del control histórico. Comprobados los filtros push de ambos árboles definitivos, sin coincidencias con las referencias y cambios previstos. No hay eventos create ni workflow_run en esos árboles. El resultado no cubre automatismos externos.
- El workflow 445678261 está activo. La consulta de reglas efectivas para ambos nombres dio listas vacías. La solicitud única de protección específica sin bypass, prohibiendo actualizaciones, borrado y force push, recibió HTTP 403 Resource not accessible by integration. GitHub indicó administration=write. No se repitió la escritura. La respuesta se refiere a esta credencial. No invalida los permisos generales del propietario. Las lecturas de política de Actions y hooks también devolvieron 403. No se ha derivado autorización de esos errores.
- STOP antes de publicar, reservar o despachar. La autorización existe. Falta protección efectiva y acreditación residual de política, operador, automatismos, capacidad y coste. El propietario puede actuar con su sesión sin transferir credenciales. Solicitud única cursada. La regla debe permitir creación inicial controlada y bloquear cambios posteriores. Confirmar en ambos nombres y verificar de nuevo tras la creación. No sustituir por ejecución sobre main.
- Contador 0/1. Sin run, resultado hospedado, originales de ejecución, custodia ni promoción remota de Home en este corte. Se comprobó localmente el fraccionamiento autorizado con un fichero de prueba de 50 331 651 bytes, recomposición exacta de dos volúmenes y rechazo de alteración. No constituye custodia real. El destino necesita confirmación de Actions deshabilitado independiente de la de Exchange.

## A1–A13 · Alcance del dictamen

Se conserva la [matriz completa de controles](PT4.3-QA-001-PREFLIGHT-RETORNO.md). Ningún resultado previo se transforma en resultado hospedado.

| Criterios | Evidencia previa conservada | Dictamen actual |
|---|---|---|
| A1, A2 | Apertura, retorno, veto, permiso e integridad estructural | Favorable en Cloud, pendiente hospedada |
| A3, A4 | Comparación triple y mecanismos de realización | Favorable en el alcance ensayado, pendiente hospedada y revisión editorial y científica aplicable |
| A5 | Nueve perfiles, seis contrastes y 45 magnitudes | Cotejo conforme, pendiente regresión hospedada |
| A6, A7 | Abstención, integridad, H3, contingencia y recuperación | OBS-01 y OBS-02 aceptadas, pendiente batería hospedada |
| A8, A9 | Teclado, axe, motores y anchos | Parcial, pendiente hospedada y revisión humana de accesibilidad y dispositivos |
| A10 | Explicaciones y estados | Reserva de comprensión humana |
| A11 | Mediciones incrementales de laboratorio | Favorable en laboratorio previo, pendiente nueva medición hospedada |
| A12 | Montaje Astro bilingüe sobre F1 | Regresión global y promoción aislada pendientes |
| A13 | Protocolo bilingüe | Sin resultados humanos en esta actuación |

## Visualización

Las capturas del expediente COR de 1280 y 360 píxeles en ambos idiomas corresponden al candidato conservado. Se cotejaron con el objeto de transferencia anterior. Para revisar el candidato construido en Cloud, servir localmente web/dist del checkout verificado, con enlace exclusivo a 127.0.0.1. Abrir / y /en/ y seguir Cuatro conceptos → Nuevas posibilidades → Áreas de oportunidad. Conmutar idioma tras comparar perfiles. Conservar Hero independiente. Tras QA favorable, promover el objeto exacto en rama aislada si F1 sigue igual o identificar y validar las diferencias del compuesto, sin esperar al cierre de las reservas humanas.

## Protección efectiva acreditada · 14 de diciembre de 2026 UTC

Dirección acredita la creación por el propietario del [ruleset 29440002](https://github.com/jcarmonabastida-pixel/TGCV/rules/29440002), activo y limitado a las dos referencias de evaluación, sin actores exentos. Resuelto el impedimento de protección del corte anterior. La denegación de escritura al conector se conserva como antecedente. No se repitió la creación.

Comprobación independiente antes de publicar mediante GET /repos/jcarmonabastida-pixel/TGCV/rules/branches/{branch}. Ambas consultas devolvieron exclusivamente las tres reglas del repositorio con ID 29440002.

| Referencia | Actualización | Borrado | Force push | Creación |
|---|---|---|---|---|
| web/pt4-3-cor-001 | update | deletion | non_fast_forward | sin restricción de creación |
| qa/pt4-3-preflight-001 | update | deletion | non_fast_forward | sin restricción de creación |

Las dos ramas todavía no existían al consultar. La protección previa queda acreditada. Tras publicar habrá que verificar ambas puntas y la marca de protección sobre los objetos creados. La autorización agrupada sigue vigente. La intervención del propietario para la protección ha terminado.

Continúan pendientes únicamente las condiciones administrativas no visibles, incluidos política de Actions y retención, automatismos externos, operación efectiva, coste adicional cero y configuración del destino de custodia. La API devolvió 403 en las consultas de Actions de TGCV y del destino, hooks y consumo. La interfaz de Cloud requiere autenticación. No se infieren resultados de los 403. Sin publicación técnica, reserva ni despacho en este corte. PT1.2 avanza por separado y su última actualización documental se conserva.
