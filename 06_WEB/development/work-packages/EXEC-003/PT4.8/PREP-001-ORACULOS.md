# Oráculos independientes — fixture temporal
Fixture PREP-001-FIXTURE-TEMPORAL.json @ 53e8e6adc6172dc70573c81d82649d169f310f37. Contrato y código Python histórico @ d717c36831c7a203ec7cdc15c79bc23351f36e63. Resultados esperados deducidos manualmente; NO EJECUTADO contra motor.
| ID | Escenario | Secuencia | Resultado | Estado final | Pasos válidos |
|---|---|---|---|---|---|
| O01 | baseline | T1,T2 | COMPLETED | S3 | 2 |
| O02 | baseline | T3,T4 | BLOCKED: temporal_prerequisite_not_satisfied, T1 | S2 | 1 |
| O03 | baseline | T1,T5,T3,T4 | COMPLETED | S3 | 4 |
| O04 | false_T1 | T1 | BLOCKED | S0 | 0 |
| O05 | unknown_T1 | T1 | BLOCKED | S0 | 0 |
| O06 | disable_T2 | T1,T2 | BLOCKED | S1 | 1 |
| O07 | disable_T2 | T1,T5,T3,T4 | COMPLETED | S3 | 4 |
Q03/Q05/Q06/Q07/Q08/Q29: alcanzables baseline S0,S1,S2,S3; false_T1 y unknown_T1 S0,S2; disable_T2 S0,S1,S2,S3. Reducir max_depth a 1 no altera alcanzabilidad exhaustiva; enumeración acotada debe indicar truncamiento. No reutilizar historial entre ejecuciones. Q04: candidato propuesto/rechazado no modifica semántica. Q12: ausencia valoración NOT_ASSESSED. Q15: decisión sin autorización no habilita realización efectiva. Q19: intervención no muta baseline. Q20: respuesta obsoleta no sobrescribe revisión vigente. Q23: rechazar outcome vinculado a traza BLOCKED. Q24: preservar equivalencia semántica y perfiles/paquetes históricos. Q29: comparar ambos runtimes con estos oráculos, no solo entre sí.
Este fixture no sustituye Diamond histórico ni acredita ciencia. Los restantes casos Q01–Q32 conservan plan QA y necesitan materialización. No se ha ejecutado el motor.
