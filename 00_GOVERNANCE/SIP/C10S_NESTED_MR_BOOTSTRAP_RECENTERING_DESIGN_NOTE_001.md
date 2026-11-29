# C10-S — Diseño analítico de recentrado del bootstrap anidado

**ID:** C10S-NESTED-MR-BOOTSTRAP-RECENTERING-DESIGN-001  
**Versión:** 001  
**Fecha:** 2026-11-29  
**Estado:** DESIGN_CANDIDATE / ALGEBRAIC_IDENTITIES_DERIVED / NOT_IMPLEMENTED / NOT_EXECUTED  
**Base:** Método `TGCV_NESTED_MR_BOOTSTRAP` v1.2; protocolo v002; Tier A original.

## 1. Objetivo y límites

Evaluar una corrección aditiva del centrado de las distribuciones bootstrap de los estimadores `within_ms` y `between_raw`. La propuesta compensa únicamente el desplazamiento condicional conocido que produce el remuestreo anidado con reemplazo.

No modifica la ley bootstrap, los datos, las semillas, el número de réplicas, los estimandos ni las fórmulas de los estimadores puntuales. No selecciona un nuevo método y no constituye una validación de cobertura.

## 2. Notación del estimador observado

Para M mundos y R observaciones por mundo:

- `s²_m`: varianza muestral de las R observaciones del mundo m, con divisor R−1.
- `MSW = (1/M) Σ s²_m`: estimador `within_ms`.
- `q̄_m`: media observada del mundo m.
- `S²_q̄`: varianza muestral de las M medias de mundo, con divisor M−1.
- `between_raw = S²_q̄ − MSW/R`.

El bootstrap vigente selecciona M mundos con reemplazo y, dentro de cada mundo seleccionado, R observaciones con reemplazo. Las fórmulas siguientes son esperanzas condicionales respecto de los datos observados, bajo ese mecanismo exacto.

## 3. Variante W — recentrado de within

Para una muestra empírica de tamaño R, la varianza de la distribución empírica usa divisor R. La varianza muestral de una nueva muestra de tamaño R extraída de esa distribución usa divisor R−1. Por tanto:

`E*(s²_m*) = ((R−1)/R) s²_m`

Promediando los mundos seleccionados:

`E*(MSW*) = ((R−1)/R) MSW`

El desplazamiento que devuelve la esperanza bootstrap al estimador observado es:

`c_W = MSW − E*(MSW*) = MSW/R`

La distribución candidata recentrada queda definida por:

`MSW*_W = MSW* + MSW/R`

Y sus límites percentiles por:

`[L_W + MSW/R, U_W + MSW/R]`

## 4. Variante B — recentrado de between_raw

Sea `S²_q̄` la varianza muestral de las medias de los M mundos observados. En el bootstrap exterior, las medias de los mundos se seleccionan desde su distribución empírica; el remuestreo interior añade una varianza condicional que se cancela, en esperanza, con el término `MSW*/R` sustraído en el estimador raw.

La esperanza condicional resultante es:

`E*(between_raw*) = ((M−1)/M) S²_q̄`

Como `between_raw = S²_q̄ − MSW/R`, el desplazamiento corrector es:

`c_B = between_raw − E*(between_raw*) = S²_q̄/M − MSW/R`

La distribución candidata recentrada queda definida por:

`between_raw*_B = between_raw* + S²_q̄/M − MSW/R`

Y sus límites percentiles por:

`[L_B + c_B, U_B + c_B]`

Para un registro Tier A, `S²_q̄` se puede reconstruir sin las observaciones elementales como `between_raw + MSW/R`. Por ello:

`c_B = (between_raw + MSW/R)/M − MSW/R`

La corrección puede ser positiva o negativa. No se restringe a escenarios de between pequeño.

## 5. Propiedades y límites comunes

1. **Recentrado, no reflexión:** se traslada la distribución bootstrap completa por una constante; no se intercambian ni reflejan sus cuantiles.
2. **Anchura invariante:** la anchura del intervalo no cambia. La corrección solo modifica su ubicación.
3. **Forma invariante:** asimetría, dispersión, colas, discreción y orden de las réplicas bootstrap permanecen iguales.
4. **Sin truncamiento:** los valores negativos de `between_raw` y los límites negativos se conservan. No se condiciona a réplicas no negativas ni se aplica clipping.
5. **Sin corrección del estimador puntual:** `MSW` y `between_raw` observados no cambian. La corrección no demuestra ni elimina sesgo del estimador respecto a la verdad.
6. **Sin garantía de cobertura:** centrar la distribución bootstrap en el estimador no asegura cobertura nominal. La calibración depende también de la forma/dispersión de la distribución y del comportamiento del estimador.
7. **F5 discreta y acotada:** las identidades de centrado son algebraicas y no requieren normalidad. No obstante, la traslación puede situar límites fuera del rango natural de una varianza/proporción; no se recortarán esos límites en esta variante, pues el recorte sería otra modificación que requiere evaluación separada.
8. **Ámbito:** esta propuesta afecta solo a los intervalos de los componentes. No altera el tratamiento de frontera ni las reglas de proyección MCSE de §382.3.

## 6. Comparación post-hoc factible con Tier A existente

Los registros originales conservan `estimate_within`, `estimate_between_raw`, M, R y los límites percentiles de ambos componentes. Por tanto, las dos constantes pueden calcularse por registro y los límites ajustados derivarse por traslación, sin reconstruir ni generar las B réplicas bootstrap.

Una comparación post-hoc podría contrastar, en los mismos 8.000 registros:

- percentil v1.2 original;
- percentil W recentrado;
- percentil B recentrado;
- intervalo básico ya auditado, solo como comparador histórico.

Debe aplicar exactamente las reglas de cobertura v002, mantener los 16 pares celda/componente y reportar transiciones pareadas. La comparación debe permanecer descriptiva y no seleccionar un método por ajuste a Tier A. Su realización requiere autorización específica; este documento no la concede.

## 7. Decisión metodológica pendiente

La propuesta es algebraicamente definida y reutiliza exactamente el bootstrap existente. Antes de cualquier comparación se debe decidir si se autoriza el cálculo post-hoc descrito en §6. Si se autoriza, no se modifica código ni se genera bootstrap nuevo.

Incluso si mejora la cobertura Tier A, la corrección seguirá siendo una variante candidata: necesitará validación independiente bajo el protocolo aplicable, incluyendo evidencia que no se use para elegir la corrección. Tier A permanece **NOT VALIDATED**; Tier B y la ejecución científica C10-S continúan sin autorización.
