# PT3.4 v0.1 · Inventario y verificación material de originales

**Propuesta pendiente de autorización de Dirección.** F3 abierta · SP3 · L2 · Codex Cloud. La preparación de esta ficha no habilita accesos ni inicia el paquete.

## Admisión propuesta

Dirección fijará la revisión y SHA-256 de esta ficha, base exacta de strategy/tgcv-web-master, rama local propuesta web/pt3-4-verificacion-originales, intento, vigencia, fuentes y operaciones autorizadas. Registrar sesión, acuse, estimaciones y permisos antes de actuar. Aplicar AGENTS raíz y web, plan, catálogo, criterios de aceptación, mapa e inventario de fuentes, contrato operativo y TRACK-007. Confirmar checkout limpio, LB0, cambios concurrentes, integraciones y huellas de [EV-01](DEC-WEB-PT3.1-001.md), [auditoría documental](DEC-WEB-PT3.2-001.md) y [ST/EV](DEC-WEB-PT3.3-001.md). Comprobar puntero y alias frente a matriz v1.51 de main d717c36831c7a203ec7cdc15c79bc23351f36e63. Escalar cambios antes de consumirlos.

## Unidades y alcance

1. Partir de los 16 ID y 96 campos. Conservar con multiplicidad las 226 relaciones entre afirmaciones y registros, incluida su función. Cotejar 44 registros (31 secciones y 13 menciones) y 71 rutas literales (65 presentes al corte y seis ausentes). B551 y BT12 permanecen sin asignación. Conservar las cinco composiciones y las reservas científicas del acta.
2. Distinguir expediente y revisión declarada, referencia documental (incluidas las que carecen de ruta), ubicación candidata y original identificado en una versión concreta. Un expediente puede agrupar varios originales. Una referencia puede quedar sin resolución o abarcar varios objetos y un objeto puede servir a varias referencias. Enumerar también referencias externas y nombres sueltos. Contar separadamente expedientes, revisiones, menciones, rutas, objetos identificados, material verificado y pendientes.
3. Asignar clave local estable por objeto y revisión documentados. Registrar alias, versiones y componentes por separado. Igualdad de SHA-256 acredita igualdad de bytes, sin fusionar procedencias o licencias. No deduplicar por nombre. Si falta identidad, conservar la referencia pendiente sin inventar un original. Determinar el número de originales únicos solo al conciliar.
4. Por objeto permitido registrar custodio, procedencia, versión, identificador persistente o commit y ruta, fecha UTC, tamaño, SHA-256 observado, huella esperada y autoridad de comparación. Recuperar en lectura aislada y comprobar recuperabilidad con una segunda lectura autorizada por referencia fija. Distinguir integridad contrastada, mera repetibilidad sin patrón independiente, discrepancia, acceso parcial y falta de acceso. Contrastar título, revisión, contenido identificativo y relación citada. Distinguir puntero, índice, contenedor, datos y resultados. No ejecutar archivos, experimentos ni recálculos.
5. Conservar cita, localización, verificación y permiso independientes. Por operación (consultar, descargar, almacenar, citar, reproducir, transformar, enlazar y redistribuir) registrar titular, licencia y versión, prueba, alcance, condiciones, vigencia y decisión permitida, denegada o desconocida. Desconocida o vencida impide operar. No generar enlaces públicos ni copiar material restringido al repositorio.

## Casos y escalado

- Marruecos B787 mantiene dos alternativas sin prefijo sujetas a ratificación. B1253 conserva cuatro rutas ausentes y dos nombres E2 adicionales. Nunca sustituir TR-131 V007 por V006. Documentar la búsqueda permitida y solicitar referencia inequívoca al custodio.
- NEXT2 B196 mantiene MI secundaria NOT_EXECUTED. TSTC/VSL B939 y B1111 requieren atribución científica. C10-S B1635 exige revisar por separado candidato, versión liberada y huella de archivo. El inventario histórico no prueba recálculo. Mantener 19 menciones inciertas, dos atribuciones ambiguas y la ausencia comparativa BT13.
- MT5 B1554 necesita confirmar versión congelada y derecho de acceso a Dataverse. B727 exige adquisición controlada. Requieren autorización expresa adicional las fuentes fuera del perímetro aprobado, credenciales o ampliaciones de acceso, depósitos privados, equipos locales, licencias condicionadas, descargas externas, extracción o retención de material restringido, costes y transferencias. Solicitarla antes de la operación afectada. Nunca incluir secretos ni datos personales en el retorno.
- STOP del objeto ante permiso insuficiente, cambio de versión, identidad contradictoria, fallo de integridad, riesgo de exposición o necesidad de decidir una atribución. Registrar causa, evidencia saneada, responsable y condición de reanudación. Continuar solo actuaciones independientes autorizadas. STOP general ante base incorrecta, conflicto transversal de interfaz o imposibilidad de aislar material. Dirección decide alcance y accesos. El revisor científico decide interpretación. La comprobación material no altera la matriz.

## Salidas locales propuestas y aceptación

En 06_WEB/development/work-packages/PT3/ únicamente derivados aptos para revisión, bajo custodia L2.

| Salida | Control para el retorno |
|---|---|
| pt3.4-referencias.csv | Unión reversible con brecha, expediente, revisión y ocurrencia. Toda referencia con objeto o motivo de pendiente. Comprobar duplicados, ausencias, alternativas y huérfanos. |
| pt3.4-originales.csv | Una fila por clave de objeto y revisión. Trazar procedencia, integridad, correspondencia y recuperación. Conciliar totales por estado y detectar alias. |
| pt3.4-permisos.csv | Una decisión trazable por objeto, revisión y operación. Probar denegación ante falta de licencia, caducidad o restricción y evitar propagación entre versiones. |
| pt3.4-informe.md | Coberturas, excepciones por caso, destinos, pruebas positivas y negativas, carencias y decisiones requeridas. Separar cobertura de inventario y éxito de verificación. |

Exigir claves resolubles en ambas direcciones salvo pendientes explícitos, cero sustituciones silenciosas, cero descargas ofrecidas sin autorización y ninguna elevación del estado científico. Probar referencia múltiple, objeto compartido, versión discrepante, hash sin patrón, acceso externo no concedido y permiso de lectura sin redistribución. Revisar difusión y diff completo. Retornar PASS/FAIL/BLOCKED/NOT RUN, comandos, candidato, tamaños y huellas, clasificación, esfuerzo humano y agente, duración, esperas, costes y estimación restante. La aceptación corresponde a Dirección.

Estimación preliminar de planificación de 4–8 h de agente y 2–4 h humanas para inventario y primer cotejo de fuentes accesibles. Reestimar tras identificar objetos únicos, volumen y licencias. Esperas externas y revisión jurídica sin cuantificar. Sin gasto previsto. No altera la línea base.

PT3.5 consumirá solo resultados revisados para redactar pares ES/EN y manifiesto con reservas. PT3.6 resolverá rutas del mismo idioma sobre destinos aprobados y comprobará integración. Sin inicio de sucesores, cambios de fuentes, web o contratos compartidos, escrituras remotas de candidato, publicación, Actions, TinyFish, corrector ni API de pago.


### DEC-WEB-SCI-001 (2026-12-16)

Dirección aprueba comunicación científica mediante contenidos de Investigación y fichas resumen F3 ES/EN, sin enlaces ni exposición de artefactos internos. Mantener referencias externas, fuentes originales de datos, trazabilidad interna y reservas científicas. No se exige acceso público a originales; STOP materiales y permisos siguen vigentes. Cierre administrativo PT3.4 sujeto a contraste de criterios restantes y TRACK; no equivale a verificación material integral.


### Cierre PT3.4-CLOSE-001

Aceptado y cerrado con reservas en alcance web revisado el 2026-12-16. Véase [acta de cierre](PT3.4-CLOSE-001.md). No certifica originales afectados por STOP. TRACK pendiente de aplicación canónica.
