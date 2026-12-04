# TGCV-EXT-RP-001 — Research Prospectus v0.3

**Programa:** TGCV — Teoría de Construcción de Valor de Sistemas Generativos  
**Clase:** Prospecto de investigación científico  
**Estado:** CURRENT / CONTROLLED  
**RMA ID:** TGCV-EXT-RP-001  
**Fecha:** 2026-12-04  
**Predecesor:** v0.2  
**Base canónica:** RMA v3.42 + Evidence→Claim Matrix v1.51 + TCP v0.5 + ARM v0.3 + Vision Paper v0.4

## 1. Propósito y problema de investigación

El programa investiga si puede establecerse una capa analítica transversal que permita representar cómo las condiciones de un sistema determinan qué transformaciones son accesibles, cómo cambia esa estructura a lo largo del tiempo y bajo qué condiciones explícitas esas modificaciones pueden relacionarse con Reach, Trajectory, Outcome y Value.

La pregunta no presupone una teoría transversal ya establecida. TGCV se mantiene como programa de investigación integrador propuesto y falsable. Tampoco presupone que una modificación de accesibilidad produzca causalmente un efecto positivo, genere valor o sea superior a alternativas existentes.

## 2. Objeto científico y arquitectura mínima

El objeto de estudio es la estructura y evolución de las transformaciones accesibles de un sistema.

La arquitectura actual distingue:

- `S`: sistema/estado relevante;
- `C`: contexto y condiciones relevantes;
- `L`: restricciones, recursos y condiciones de legalidad/admisibilidad;
- `Uτ`: universo candidato de transformaciones;
- `τ`: transformación canónica;
- `Pτ(S,C,L)`: predicado de accesibilidad;
- `T_acc = {τ ∈ Uτ | Pτ(S,C,L)=1}`;
- `ΔT_acc`: cambio de la estructura accesible entre estados;
- `Reach`: estados/configuraciones alcanzables bajo una semántica declarada;
- `Trajectory`: secuencia o estructura temporal de estados/alcances bajo una semántica declarada;
- `Outcome`: resultado observado;
- `Value`: consecuencia valorativa dependiente del contexto y de una definición explícita.

La ontología mínima mantiene `S` como Core. `T_acc` es un objeto analítico indispensable para representar y comparar cambios de accesibilidad, pero no un primitivo ontológico independiente de `S`. `I` permanece como mecanismo explicativo posible, no como primitivo del Core.

## 3. Dinámica y separación de capas

La arquitectura de trabajo es:

`mecanismo → (S_t,C_t) → (S_{t+1},C_{t+1}) → ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value`

Esta cadena es una arquitectura analítica y no una afirmación causal completa. Cada relación requiere definición, operacionalización y evidencia propias.

El programa debe preservar las distinciones entre accesibilidad, Reach, Trajectory, Outcome y Value. En particular, la ejecución u observación de una transformación no debe utilizarse retrospectivamente para definir su accesibilidad.

## 4. Consecuencia metodológica actual

La enumeración completa ex ante de toda `T_acc(S_t)` **no es un requisito universal**. La operacionalización debe concentrarse, según el caso, en:

1. una transformación o conjunto candidato concreto;
2. el estado/contexto relevante `(S_t,C_t)`;
3. una regla de accesibilidad/admisibilidad independiente del resultado;
4. condiciones congeladas en el momento de decisión;
5. una transición de estado reconstruible.

El conocimiento parcial de alternativas no constituye por sí mismo un criterio de rechazo. La accesibilidad debe permanecer separada de la observación del Outcome. El cierre operativo de accesibilidad es dependiente del caso.

## 5. Estado actual de la evidencia

La evidencia acumulada tiene distintos niveles de respaldo y alcance. La [matriz v1.51](../../00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_v1.51.md) conserva los expedientes, resultados y límites.

### Evidencia estructural y metodológica

RUST-DYN-1 analizó 516.061 pares temporales adyacentes, de los que 438.203 (84,91%) fueron no persistentes. RUST-DYN-2 distingue accesibilidad y Reach potencial H=1: ND-1=159.921, ND-2=278.282 y ND-4=266.201. No establece comportamiento runtime Cargo.

TR-131, SWIM, VisitAll, PRISM V007, VIATRA V002, MT4, MT5, TSTC y EV–Grid aportan evidencia acotada de representación, instrumentación, reconstrucción, reproducibilidad y adecuación a dominios. IT-G1 documenta recuperación funcional en un caso AWS, no utilidad industrial general. IT-NOSD-010 y Class-II AWS conservan sus alcances metodológicos y fixture.

### C09 — contribución causal a trayectorias

KGFS D5-A utiliza la asignación aleatoria de apertura temprana de sucursales bancarias para identificar una contribución causal acotada a trayectorias posteriores; auditoría longitudinal 74/74 archivos. C09 Bundle 003 aporta evidencia metodológica sintética complementaria; FOS conserva su estimador no reportable.

**PASS — BOUNDED EMPIRICAL CAUSAL SUPPORT.** No establece suficiencia general de trayectorias ni causalidad sobre Value.

### C10 — contribución causal a valor

VSL Synthetic Minimum separa Outcome y Value; Paired E1/E2 muestra que mayor accesibilidad puede coexistir con valor construido inalterado. C10-S Direct Z_T evalúa el efecto de una intervención estructural directa de accesibilidad sobre V_CONT (continuidad de admisión). Calibración: 6.400 asignaciones primarias y replay exacto. Confirmación: nueve celdas, 20 mundos por celda, 744 unidades y 186 clústeres por mundo, diez asignaciones por mundo; 1.800 registros primarios y replay exacto de otros 1.800, no agrupados para inferencia.

Referencia favorable: +17,6013 puntos porcentuales, intervalo simultáneo condicional del 95% [14,0434; 21,1591]. Tres celdas positivas, dos adversas y cuatro inciertas; cinco de seis contrastes direccionales. H1 apoyada, H2 parcialmente apoyada y H3 limitada a controles deterministas. La atribución exige contraste efectivo de accesibilidad, condiciones pre-Z comunes, exclusión de vías alternativas no resueltas, aislamiento de interferencia y medición S3 completa.

**PASS — BOUNDED SYNTHETIC CAUSAL SUPPORT**, exclusivamente para el componente de generación causal de V_CONT en la construcción especificada. El mecanismo favorable está estipulado por el generador; su recuperación respalda la operacionalización causal, no una ley material independiente. La inferencia se limita al banco finito de mundos y a la incertidumbre de asignación. La validación empírica, predictiva y la generalización permanecen abiertas. [Evidencia confirmatoria conservada](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-confirmatory-evidence).

### Resultados negativos y fronteras

IUT-A-01 U2-NULL, EXT-UPD-4.8 O3 (INDETERMINATE / H-B / HS-AC01), C10C-001/003 (límites de identificación), C10C-002 (resultado causal negativo intervención → accesibilidad, no valor) y C10C-004 (reconstrucción operacional) delimitan la aplicabilidad. TI-001 V011 y V012 NEXT/NEXT2–NEXT4 aportan evidencia experimental, de trazabilidad y potencia de diseño acotadas, no validación general de inteligencia transformacional.

## 6. Frontera de contribución

D-OPS-21 identificó antecedentes cercanos y alta redundancia local. D-OPS-22 dejó abierta una posible no-redundancia residual en la traducción transversal sin demostrar superioridad. D-OPS-23 congeló invariantes mínimos para preservar las distinciones entre estado, universo candidato, accesibilidad, `T_acc`, `ΔT_acc`, Reach, Trajectory, Outcome y Value.

La contribución candidata se formula por tanto de manera prudente como una **arquitectura analítica de traducción transversal** que permita comparar cómo dominios heterogéneos representan y modifican estructuras de transformaciones accesibles y cómo, bajo condiciones explícitas, esas modificaciones pueden conectarse con estructuras downstream.

Esta formulación sigue siendo una hipótesis de contribución y no una afirmación de originalidad o superioridad.

## 7. Preguntas de investigación

### RQ1 — Estructura mínima
¿Qué representación mínima permite distinguir sistema, transformaciones candidatas, accesibilidad y cambio de accesibilidad sin redundancia conceptual injustificada?

### RQ2 — Dinámica
¿Bajo qué condiciones puede identificarse `ΔT_acc` independientemente del Outcome y distinguirse de cambios de estado, Reach o Trajectory?

### RQ3 — Traducción transversal
¿Puede TGCV traducir constructos de dominios heterogéneos conservando sus diferencias semánticas sin reducirlos a simples renombramientos?

### RQ4 — Reach y Trajectory
¿En qué condiciones se replica y generaliza la contribución causal acotada a trayectorias identificada en KGFS? ¿Qué horizontes y criterios de suficiencia de Reach y Trajectory pueden establecerse independientemente?

### RQ5 — Outcome y Value
¿En qué condiciones puede extenderse el respaldo causal sintético de C10-S a endpoints de valor empíricos medidos independientemente? ¿Puede establecerse capacidad predictiva mediante pruebas separadas? ¿Cómo preservar la separación Outcome–Value y evitar circularidad?

### RQ6 — Límites
¿En qué dominios o condiciones fallan la identificabilidad, la no-redundancia, la traducción o la separación de capas?

### Líneas de investigación derivadas (prioridades propuestas, no autorizaciones)

| Línea | Requisito científico |
|---|---|
| Replicación y generalización C09 | Dominios independientes, intervención identificable y trayectorias preespecificadas |
| C10 empírico | Endpoint de valor independiente, contraste estructural, identificación causal y medición defendibles |
| C10 predictivo | Diseño prospectivo o fuera de muestra, baselines y métricas congeladas; separado de la prueba causal |
| Dinámica y traducción | Universo candidato, admisibilidad y semánticas de dominio explícitas; pruebas de suficiencia y no redundancia |
| Inteligencia transformacional | Discriminar seguimiento del espacio futuro de preferencias estables de acción |

El orden operativo de estas líneas requiere decisión de gobernanza; no constituye un calendario aprobado.

## 8. Programa metodológico y falsabilidad

El programa sigue una secuencia gobernada por evidencia:

`Problema → Preguntas → Evidencia → Síntesis → Modelo → Operacionalización → Validación → Traducción → Arquitectura/Transferencia → Aprendizaje`

Cada prueba debe congelar previamente unidades de análisis, transformaciones candidatas, regla de accesibilidad, condiciones de decisión, reglas temporales, controles y límites de inferencia.

TGCV permanece falsable. Son resultados admisibles: falta de identificabilidad; redundancia con representaciones existentes; ausencia de información útil en `ΔT_acc`; falta de relación defendible con Reach o Trajectory; imposibilidad de vincular Outcome/Value sin supuestos adicionales; o absorción de la arquitectura por antecedentes existentes.

## 9. Estado de operaciones metodológicas

D-OPS-24 y EXT-UPD-4.8 están **cerrados dentro de sus respectivos alcances autorizados**. No se presentan como operaciones pendientes ni este prospecto autoriza su reapertura.

KGFS y C10-S Direct Z_T permanecen cerrados dentro de sus alcances aceptados; sus evidencias se propagan sin reabrirlos. G4 dispone de respaldo causal acotado C09/C10 y G5 de respaldo sintético acotado C10; G1 y G3 abiertos, G2/G6/G7 con respaldo parcial o acotado según matriz v1.51.

Toda futura operación metodológica o experimental requiere su propio diseño, preflight y autorización. La existencia del Research Prospectus no constituye autorización de ejecución industrial ni científica.

## 10. Orientación de investigación y transferencia

El programa puede alimentar rutas académicas, doctorales, de investigación industrial, demostradores controlados y futuras hipótesis de aplicación. La transferencia no se considera evidencia científica ni validación industrial.

Las oportunidades industriales actuales permanecen en el nivel definido por el MOI y RII vigentes (registro de activos): hipótesis y rutas de descubrimiento sujetas a evidencia adicional. El prospecto no atribuye beneficios a organizaciones concretas ni establece utilidad general, superioridad, causalidad industrial o valor financiero. Los respaldos causales científicos acotados no se trasladan automáticamente a aplicaciones.

## 11. No-claims

Este prospecto no afirma:

- validez universal de TGCV;
- que `T_acc` sea un primitivo ontológico independiente;
- eficacia causal general de cambios de accesibilidad fuera de los alcances C09 y C10;
- generación causal empírica general de Value, predicción de Value o garantía de valor positivo;
- superioridad explicativa o de rendimiento;
- originalidad plena;
- validación transversal completa;
- suficiencia demostrada de trayectorias de profundidad superior a 1;
- utilidad industrial, producción o beneficio financiero demostrado;
- validación por una organización, socio o dominio externo;
- autorización para ejecución industrial.

## 12. Resultado esperado

El programa busca determinar, mediante pruebas independientes y falsables, si la arquitectura mínima y su protocolo de traducción preservan información científicamente útil entre dominios heterogéneos y si permiten establecer relaciones defendibles entre accesibilidad, Reach, Trajectory, Outcome y Value.

El resultado final puede ser una teoría consolidada, una arquitectura parcial, una delimitación de aplicabilidad o un resultado negativo. El prospecto no presupone cuál de estos resultados será obtenido.

## 13. Estado

**CURRENT / CONTROLLED.**

Las versiones v0.1 y v0.2 permanecen preservadas como histórico/inmutable. Las adaptaciones específicas de programa o candidatura no sustituyen el prospecto canónico y deben mantener su propia frontera de alcance.