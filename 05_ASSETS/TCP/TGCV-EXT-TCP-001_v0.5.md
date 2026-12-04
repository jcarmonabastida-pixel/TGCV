# TGCV-EXT-TCP-001 — Testable Concept Paper (TCP) v0.5

**Programa:** TGCV — Teoría de Construcción de Valor de Sistemas Generativos  
**Clase:** Externo científico/técnico  
**Estado:** CURRENT / CONTROLLED  
**RMA ID:** TGCV-EXT-TCP-001  
**Fecha:** 2026-12-04  
**Predecesor:** v0.4  
**Base científica:** Evidence→Claim Matrix v1.51; RMA v3.42.

## 1. Propósito

El TCP define la arquitectura mínima y el programa de prueba de TGCV. Mantiene una referencia científica común para los demás activos externos sin convertir hipótesis, resultados acotados u originalidad pendiente en afirmaciones demostradas.

El objeto central es la **estructura y evolución de las transformaciones accesibles de un sistema** y la posibilidad de representar y comparar cambios en esa estructura.

## 2. Arquitectura mínima actual

La ontología mínima actual es:

`Core_ontological = S`

La estructura de transformaciones accesibles es una representación analítica dependiente de las condiciones relevantes:

`T_acc,t = {τ ∈ Uτ | Pτ(S_t,C_t,L)=1}`

con `S` como sistema/estado relevante, `C` como contexto, `L` como restricciones, recursos y condiciones de admisibilidad, `Uτ` como universo candidato, `τ` como transformación canónica y `Pτ` como predicado de accesibilidad.

TR-131 estableció que `T_acc` no es un primitivo ontológico independiente de `S`, aunque es analíticamente indispensable para representar explícitamente su modificación. La interacción `I` permanece fuera del Core y puede utilizarse como mecanismo explicativo cuando un diseño concreto lo justifique.

## 3. Fenómeno central y dinámica

El fenómeno estudiado es el cambio de la estructura de transformaciones accesibles:

`ΔT_acc(t,t+1) = T_acc,t+1 ≄ T_acc,t`

La modificación puede manifestarse como expansión, contracción, persistencia o reconfiguración, según la semántica operacional declarada.

La cadena analítica de trabajo es:

`mecanismo → (S_t,C_t) → (S_{t+1},C_{t+1}) → ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value`

Esta cadena es una arquitectura de análisis, no una afirmación causal general. Cada relación requiere definición y evidencia independientes. C09 y C10 cuentan con respaldo causal acotado en condiciones diferentes; no se infiere la validez causal de toda la cadena.

## 4. Consecuencia metodológica actual

La operacionalización experimental no exige como requisito universal la enumeración exhaustiva ex ante de toda la estructura `T_acc(S_t)`.

El screening y la reconstrucción deben centrarse, según el caso, en:

- una transformación concreta o conjunto candidato explícito;
- el estado/contexto relevante `(S_t,C_t)`;
- una regla de accesibilidad o admisibilidad independiente del outcome;
- condiciones de decisión temporalmente congeladas;
- una transición de estado reconstruible.

La información parcial o desconocida sobre transformaciones alternativas no constituye por sí misma criterio de rechazo. La clausura operacional de accesibilidad es dependiente del caso y debe permanecer separada de la observación del resultado.

Esta frontera metodológica es coherente con TR-131 y TR-132-MOD-1 y ha sido incorporada en la gobernanza industrial. VisitAll y PRISM V007 aportan instrumentación reproducible de transiciones con semánticas específicas de dominio; MT4 y MT5 muestran límites de identificación de la admisibilidad. La reconstrucción del estado o de una transformación realizada no sustituye la identificación de accesibilidad.

## 5. Estado de la evidencia

La evidencia acumulada se organiza por contribución y alcance, no como una validación uniforme de TGCV. La [matriz v1.51](../../00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_v1.51.md) contiene los expedientes materiales, resultados, procedencia y límites de cada caso.

### 5.1. Dinámica y separación estructural

Rust Omega / RUST-DYN-2: 516.061 pares temporales adyacentes, 438.203 no persistentes (84,91%). ND-1=159.921 y ND-2=278.282 distinguen cambios de accesibilidad sin y con cambios de Reach potencial H=1; ND-4=266.201 muestra igualdad de cardinalidad sin identidad de miembros. Respaldo estructural empírico acotado, no ejecución runtime Cargo ni causalidad general.

### 5.2. Operacionalización y traducción

SWIM Reactive-0, Reactive2 y la reconstrucción de trayectorias aportan evidencia metodológica de accesibilidad y transición en software adaptativo. IT-G1 AWSSupport-ExecuteEC2Rescue demuestra recuperación funcional en un caso industrial acotado, sin establecer utilidad industrial general. IT-NOSD-010, EXT-UPD-4.8 y Class-II AWS conservan sus límites de reconstrucción, cierre indeterminado y fixture, respectivamente.

TR-131 VisitAll (20 registros) y PRISM V007 (16 registros) permiten instrumentar y reconstruir estado, transformación realizada y accesibilidad sucesora con semánticas propias de cada dominio. VIATRA V002 añade ejecución y replay independientes acotados. TSTC v004 y C05 EV–Grid aportan evidencia sintética de adecuación de la representación. MT4 y MT5 muestran tanto posibilidades de traducción como límites de identificación completa de Pτ. Ninguno establece superioridad representacional ni transversalidad general.

### 5.3. Contribución causal a trayectorias — C09

KGFS Rural Banking utiliza la asignación aleatoria de apertura temprana de sucursales para identificar una intervención estructural de accesibilidad financiera. El cierre D5-A identifica una contribución causal acotada a trayectorias posteriores; la auditoría de variables longitudinales verificó 74/74 archivos. C09 Bundle 003 aporta operacionalización causal sintética complementaria; FOS conserva su condición metodológica con estimador no reportable.

C09: **PASS — BOUNDED EMPIRICAL CAUSAL SUPPORT**. No implica causalidad universal, suficiencia general de trayectorias ni causalidad sobre Value.

### 5.4. Contribución causal a valor — C10

VSL Synthetic Minimum separa la operacionalización Outcome→Value de la accesibilidad; VSL Paired E1/E2 muestra que ΔT_acc=+1 puede coexistir con ΔV*=0. C10-S Direct Z_T evalúa una intervención estructural directa sobre accesibilidad y su contribución a V_CONT (continuidad de admisión). Tras calibrar 6.400 asignaciones, la confirmatoria congelada utilizó nueve celdas, 20 mundos por celda, 744 unidades y 186 clústeres por mundo, diez asignaciones por mundo: 1.800 registros primarios y replay exacto de otros 1.800, no agrupados para inferencia.

En la referencia favorable P1-F el efecto estimado es +17,6013 puntos porcentuales, con intervalo simultáneo condicional del 95% [14,0434; 21,1591]. Tres celdas tienen dirección positiva y dos adversa; cuatro permanecen inciertas. Cinco de seis contrastes son direccionales; la restricción operacional es inconcluyente. H1 apoyada, H2 parcialmente apoyada y H3 limitada a controles deterministas del contrato de identificación. La atribución exige contraste efectivo de accesibilidad, condiciones preintervención comunes, exclusión de vías alternativas no resueltas, aislamiento de interferencia y medición S3 completa.

C10: **PASS — BOUNDED SYNTHETIC CAUSAL SUPPORT**, únicamente para la generación causal del endpoint V_CONT en la construcción especificada. El mecanismo favorable está estipulado por el generador; la recuperación valida la operacionalización causal, no una ley material independiente. No demuestra predicción de Value, causalidad empírica sobre valor ni una función universal de valor. [Evidencia confirmatoria conservada](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-confirmatory-evidence).

### 5.5. Evidencia negativa, límites e inteligencia transformacional

C10C-002 (México urbano) aporta un resultado causal negativo acotado de intervención sobre ΔT_acc*, no una prueba causal de valor. C10C-001 y C10C-003 muestran que datos estructurales y longitudinales no bastan para identificar accesibilidad; C10C-004 (Marruecos) verifica reconstrucción operacional de un constructo, no una prueba de accesibilidad. IUT-A-01 U2 conserva U2-NULL. TI-001 V011 y V012 NEXT/NEXT2–NEXT4 aportan evidencia experimental, trazabilidad y límites de discriminación del mecanismo de selección; no validan una capacidad general de inteligencia transformacional. FAA AMOC conserva su cierre inconcluyente.

## 6. Frontera de contribución

La revisión comparativa D-OPS-21 mostró antecedentes cercanos y redundancia local. D-OPS-22 identificó un posible residuo de no-redundancia en la traducción transversal sin demostrar superioridad. D-OPS-23 congeló un protocolo mínimo para preservar las distinciones entre estado, universo candidato, accesibilidad, `T_acc`, `ΔT_acc`, Reach, Trajectory, Outcome y Value.

La contribución candidata se formula prudentemente como una **arquitectura analítica de traducción transversal** cuya validez, no-redundancia, utilidad y eventual superioridad permanecen sujetas a prueba.

## 7. Programa de investigación

El programa debe responder progresivamente a:

1. **Identificabilidad:** definición de `Uτ` y `Pτ` sin circularidad ni información futura ilegítima.
2. **No-redundancia:** información no reducible a una simple recodificación de representaciones existentes.
3. **Dinámica:** identificación de `ΔT_acc` independientemente del resultado observado.
4. **Reach y Trajectory:** replicar independientemente C09 y establecer condiciones de suficiencia y generalización más allá de KGFS.
5. **Outcome y Value:** extender el respaldo sintético C10 a validación causal empírica, prueba predictiva y otros endpoints, sin confundir accesibilidad, resultado y valor.
6. **Traducción transversal:** preservación de las distinciones en dominios heterogéneos.
7. **Límites:** identificación explícita de dominios y condiciones en los que la operacionalización falla.

## 8. Testabilidad y falsabilidad

TGCV debe poder fallar. Son resultados admisibles que `T_acc` no sea identificable de forma no circular, que la representación resulte redundante, que `ΔT_acc` no aporte información analítica útil, que no exista relación suficiente con Reach o Trajectory, que el vínculo con Outcome o Value requiera supuestos no defendibles o que la arquitectura transversal quede absorbida por antecedentes existentes.

Los criterios no deben modificarse retrospectivamente para convertir un resultado negativo en positivo.

## 9. Prior art y originalidad

La originalidad permanece abierta y debe tratarse como cuestión comparativa. La SLR y los controles D-OPS-21/22/23 delimitan la frontera conocida, pero no equivalen a una prueba exhaustiva de ausencia de antecedentes.

## 10. Valor

El valor permanece downstream:

`ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value`

La evidencia C10-S establece que una intervención estructural de accesibilidad puede contribuir causalmente a V_CONT bajo las condiciones sintéticas congeladas. La dirección depende del mecanismo y las condiciones; ampliar accesibilidad no garantiza valor positivo. La construcción y medición de Value siguen siendo independientes del mero cambio de accesibilidad. La causalidad empírica, predicción y generalización a otros endpoints permanecen abiertas.

## 11. Estado de operaciones metodológicas

D-OPS-24 y EXT-UPD-4.8 ya están **cerrados en sus ámbitos autorizados**. Por tanto, este TCP no presenta D-OPS-24 como un control pendiente ni autoriza su reapertura. Cualquier futura operación metodológica deberá disponer de su propio diseño, preflight y autorización.

Los cierres de KGFS, C10-S Direct Z_T, VSL, TI-001 y demás casos se rigen por sus registros específicos; no se reabren para propagar evidencia. G1 replicación y G3 suficiencia permanecen abiertos; G2 generalización, G6 originalidad comparativa y G7 traducción tienen respaldo parcial o acotado; G4 tiene respaldo causal acotado C09/C10 y G5 respaldo sintético acotado C10. Este TCP no autoriza ninguna ejecución experimental o industrial.

## 12. No-claims actuales

Este documento no afirma que:

- TGCV sea universal;
- `T_acc` sea un primitivo ontológico independiente de `S`;
- los cambios de accesibilidad sean causalmente eficaces en general, fuera de las condiciones acotadas de C09 y C10;
- TGCV prediga Value o garantice su generación; el respaldo C10 se limita a V_CONT sintético;
- TGCV sea superior a representaciones alternativas;
- TGCV sea plenamente original;
- RUST-DYN-2 mida ejecución runtime de Cargo;
- exista una validación transversal completa;
- exista actualmente un resultado industrial de utilidad, superioridad o valor demostrado.

## 13. Estado

**CURRENT / CONTROLLED.**

Esta versión supersede el papel del TCP como activo externo actual. `v0.2`, `v0.3` y `v0.4` permanecen preservadas como artefactos históricos e inmutables.