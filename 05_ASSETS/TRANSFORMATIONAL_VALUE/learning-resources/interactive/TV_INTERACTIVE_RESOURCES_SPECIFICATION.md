# TRANSFORMATIONAL VALUE — Conceptual Explorers / Exploradores conceptuales

Version 1.0 · 2026-12-10 · Consolidación documental autorizada. Aprobación editorial integral de cada recurso pendiente de acreditar; no autoriza desarrollo ni publicación.

## Arquitectura y catálogo
Learning comprende el libro autónomo y materiales complementarios (exploradores, ejercicios, guías, talleres y cursos futuros). Los exploradores permiten experimentar con hipótesis controladas, no repetir figuras ni producir evidencia científica TGCV. Respuesta inmediata, interpretación y límites explícitos, equivalencia ES/EN, accesibilidad y autonomía didáctica. No modifica navegación aprobada.

| ID documental | ES / EN | Capítulo, objetivo, figuras | Aprendizaje |
|---|---|---|---|
| TV-CE-001 | Explorador contrafactual / Counterfactual Explorer | 6.5, OA6.4, 6.14 | Una observación admite hipótesis causales distintas. |
| TV-CE-002 | Explorador de posibilidades y valor / Possibilities and Value Explorer | 6.6, OA6.5, 6.15–6.18 | El cambio estructural no determina el cambio de valor. |
| TV-CE-003 | Explorador de distribución y mejora de Pareto / Distribution and Pareto Improvement Explorer | 6.7, OA6.6, 6.22–6.24 | Distinguir mejora agregada, individual y de Pareto. |

Catálogo parcial recuperado del apartado 2.4.5 aportado por dirección el 2026-12-10; no inventar otros recursos. IDs documentales, no paquetes nuevos.

```mermaid
flowchart TD
 L[Learning / Aprende] --> B[Libro autónomo]
 L --> M[Materiales complementarios]
 M --> E[Exploradores conceptuales]
 B -. objetivos y referencias .-> E
 E --> C1[CE-001 Contrafactual]
 E --> C2[CE-002 Posibilidades y valor]
 E --> C3[CE-003 Distribución y Pareto]
 M -. futuro .-> F[Ejercicios, guías, talleres y cursos]
```

## CE-001
Costes observados fijos 100.000 y 82.000 EUR; contrafactual 70.000–110.000, paso 1.000, inicial 90.000. Ahorro observado 18.000 constante; ahorro causal hipotético = contrafactual − 82.000. Actualizar interpretación favorable, nula o desfavorable; reset a inicial. Escenario ficticio, no identifica causalidad real.

## CE-002
Referencia 5 posibilidades; expansión 8 (+3), contracción 3 (−2), reconfiguración 5 con dos sustituidas. Beneficios y costes adicionales independientes, cada uno 0–30.000 EUR, paso 1.000. Balance = beneficios − costes; cambio de cardinalidad = N−5. Cambiar estructura no altera economía y viceversa. Mostrar composición además de cardinalidad. Prototipo: expansión, beneficios 12.000, costes 20.000, balance −8.000; confirmar que es estado inicial/reset. Expansión a 8 previamente aprobada según fuente aportada; figura 6.15 usa 7, escenario distinto. No inferir valor ni accesibilidad a partir de cardinalidad; magnitudes económicas hipotéticas.

## CE-003
Referencia (40,40), inicial (90,30), resultados a,b entre 0 y 120, paso 5. Transferencia t de parte 1 a 2 entre 0 y a, inicial 0; incremento de t pendiente. Resultados (a−t,b+t), cambios respecto a 40, total a+b, cambio agregado a+b−80. Mejora de Pareto si ambos resultados >=40 y al menos uno >40; mejora agregada si total >80. Cambiar a o b reinicia t a cero; reset completo a inicial. Con t=10 resulta (80,40), total 120, mejora de Pareto. Magnitudes comparables y aditivas, transferencia sin costes; no acredita viabilidad, accesibilidad ni equidad.

## Estado y gobernanza
Los tres están identificados y especificados, con prototipos descritos pero sin código ejecutable recuperado, implementación web ni verificación acreditadas. Aprobación editorial integral pendiente de evidencia. SP2 conserva autoridad editorial; SP4 implementa tras autorización. Cada recurso tendrá introducción, objetivo, contexto, instrucciones, escenario, controles, resultados, interpretación, límites, reset y enlace al libro del mismo idioma. Lógica común ES/EN, equivalencia funcional y didáctica, teclado, alternativas textuales y responsive. La publicación del libro no depende de usar los exploradores.

## Casos mínimos
CE-001: 90.000→8.000; 82.000→0; 70.000→−12.000; 110.000→28.000; ahorro observado siempre 18.000.
CE-002: expansión 12.000/20.000→+3,−8.000; contracción 20.000/12.000→−2,+8.000; reconfiguración con importes iguales→0,0 y dos sustituciones; extremos 30.000/0 y 0/30.000→±30.000; independencia de controles.
CE-003: (90,30),t=0→mejora agregada no Pareto; t=10→(80,40) Pareto; t=50→(40,80) Pareto; t=55→(35,85) no Pareto; t=90→(0,120), total conservado; (40,40),t=0→sin mejora estricta; t=5→(35,45), sin mejora; (30,30)→pérdida agregada; cambio individual reinicia transferencia. Añadir límites, reset, teclado, accesibilidad, responsive y paridad ES/EN. Casos esperados, no pruebas ejecutadas.

## Carencias
Catálogo global, persistencia original de 2.4.5, código de prototipos, aprobaciones completas, textos ES/EN, inicial/reset CE-002, paso de transferencia CE-003, rutas, reutilización efectiva y evidencias técnicas pendientes. No modificar manuscrito ni declarar cierre de SP4-LR.1.
