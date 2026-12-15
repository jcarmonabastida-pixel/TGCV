# PT4.4 — Auditoría Full Chain v0.1

Fecha: 2026-12-15. Estado: candidato documental para aceptación de Dirección. EXEC-003 día 1. Inspección estática, sin ejecución ni modificación del motor.

## Directriz aprobada
VALUE estructura el recorrido metodológico y la experiencia; Full Chain aporta capacidades computacionales. Un único demostrador. La correspondencia metodológica concreta queda para PT4.5–6.

## Fuentes exactas
Corte Full Chain: d717c36831c7a203ec7cdc15c79bc23351f36e63.
- [TGCV_FULL_CHAIN_DEMONSTRATOR_CONTRACT_001.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/prototypes/collective_toy/TGCV_FULL_CHAIN_DEMONSTRATOR_CONTRACT_001.md) — blob `819549b35fd513168f8eaf2c665d0b6d8e07b792`
- [FULL_CHAIN_MANUAL_ACCEPTANCE_RECONCILIATION_001.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/prototypes/collective_toy/FULL_CHAIN_MANUAL_ACCEPTANCE_RECONCILIATION_001.md) — blob `44fb48a977065f41fbb6921c71959058131d6019`
- [FULL_CHAIN_DOWNLOADED_PACKAGE_ACCEPTANCE_001.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/prototypes/collective_toy/FULL_CHAIN_DOWNLOADED_PACKAGE_ACCEPTANCE_001.md) — blob `9532f4e72b304c810e18090696944185da5991f9`
- [collective_toy_engine_001.py](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/prototypes/collective_toy/collective_toy_engine_001.py) — blob `0ad65a2f508ce62baec50ea7d48eb83b77f9e3b6`
- [web/index.html](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/prototypes/collective_toy/web/index.html) — blob `5200043d2e953e0e59512c1056d18286498d7f8f`

## Hallazgos
Aplicación autónoma HTML/CSS/JS; motor Python de referencia; separar computación, estado y DOM mediante refactoring conservador. No se acredita necesidad de backend para el uso ordinario. Distinguir grafo de estados/transiciones y grafo TGCV; correspondencias explícitas, derivación acotada por fronteras exactas, revisión y aplicación separadas, invalidación y procedencia. Condiciones verdaderas vigentes, habilitación, continuidad y prerrequisitos temporales gobiernan ejecución. Alcanzabilidad por configuración estado/historial independiente de límites de enumeración. Candidatos TGCV no garantizan ejecución. Accesibilidad operativa sintética no acredita F(S,C,L) científica. No confundir posibilidades, realización, resultados y valor.

Reconciliación contractual histórica 25 octubre: commit 343f99ed02c97b71bd9c7ebe71dade636256e10a, runs [40210018779](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/40210018779) y [40210018783](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/40210018783), PASS documentado para entradas, correspondencias y conflictos. No se han repetido ni acreditado sobre el corte actual.

Instantáneas inmutables con SHA-256, procedencia, escenario y límites. Ranking lexicográfico: minimizar/maximizar pasos, preferir/evitar transformación; restricciones exigir/prohibir. Empates, abstención y truncamiento explícitos. No predicción ni óptimo global. Dashboard heredado 0–100 contextual (observador, contexto, criterio, regla); muestra extremos incluso con heterogeneidad y advierte después. Propuesta: abstenerse de ranking conjunto incompatible; no adoptar escala automáticamente.

## Matriz de reutilización (propuesta)
R reutilizar; A adaptar; E extender; N nuevo; D diferir. No WBS nueva. Clasificación predominante por última categoría: {"R":10,"A":17,"D":1,"E":8,"N":4}; no esfuerzo ni coste.

| ID | Grupo | Capacidad | Actuación |
|---|---|---|---|
| FC01 | Representación | Modelo de estados y transiciones | R |
| FC02 | Representación | Editor visual | A |
| FC03 | Representación | Importación JSON | R+A |
| FC04 | Representación | Transcripción acotada | A |
| FC05 | Representación | Condiciones | R+A |
| FC06 | Representación | Grafo TGCV | R+A |
| FC07 | Representación | Derivación de correspondencias | R+A |
| FC08 | Representación | Revisión y conflictos | R+A |
| FC09 | Representación | Aplicación e invalidación | R+A |
| FC10 | Representación | Importación desde imágenes | D |
| FC11 | Exploración | Escenarios | R+A |
| FC12 | Exploración | Intervenciones | R+A |
| FC13 | Exploración | Accesibilidad operativa | R |
| FC14 | Exploración | Alcanzabilidad | R |
| FC15 | Exploración | Comparación de escenarios | R+A |
| FC16 | Exploración | Trayectorias TGCV | R |
| FC17 | Exploración | Límites y resultados parciales | R+A |
| FC18 | Exploración | Instantáneas de candidatos | R |
| FC19 | Evaluación | Restricciones | R+E |
| FC20 | Evaluación | Preferencias | R+E |
| FC21 | Evaluación | Ordenación heurística | R |
| FC22 | Evaluación | Explicación y empates | R+A |
| FC23 | Evaluación | Abstención | R+E |
| FC24 | Evaluación | Evaluación metodológica | N |
| FC25 | Evaluación | Registro de decisiones | E |
| FC26 | Realización | Ejecución secuencial | R |
| FC27 | Realización | Diagnóstico de bloqueos | R+A |
| FC28 | Realización | Trazas | R |
| FC29 | Realización | Resultados | R+E |
| FC30 | Realización | Comparación de ejecuciones | R+A |
| FC31 | Realización | Valoración contextual | R+E |
| FC32 | Realización | Comparabilidad | E |
| FC33 | Realización | Aprendizaje y reformulación | N |
| FC34 | Integridad | Identidad e integridad | R |
| FC35 | Integridad | Exportación/importación | R+A |
| FC36 | Integridad | Replay | R |
| FC37 | Integridad | Concordancia Python/JS | R+A |
| FC38 | Integridad | Estado compartido | N |
| FC39 | Integridad | Recorrido integrado | N |
| FC40 | Integridad | ES/EN y accesibilidad | A+E |

## Brechas metodológicas PT4.5
- B01: Propósito
- B02: Contexto y agentes
- B03: Representación del valor pretendido
- B04: Generación y caracterización de alternativas
- B05: Evaluación
- B06: Decisión y justificación
- B07: Conexión decisión-realización
- B08: Aprendizaje e iteración

## Brechas técnicas PT4.6
- BT01: Desacoplar DOM
- BT02: Estado compartido versionado
- BT03: Interfaces VALUE–Full Chain
- BT04: Dependencias e invalidación
- BT05: Compatibilidad de artefactos
- BT06: Visualizaciones
- BT07: ES/EN
- BT08: Accesibilidad, rendimiento y responsive
- BT09: Equivalencia y regresión

## Arquitectura funcional propuesta
![Arquitectura funcional de tres niveles](arquitectura-funcional.svg)

VALUE orienta; instrumentos invocables en distintos momentos; Full Chain computa. No son fases consecutivas. Integridad y trazabilidad transversales. Diseño de interfaces pendiente PT4.6.

## Garantías propuestas
- G01: Equivalencia modelos
- G02: Accesibilidad y alcanzabilidad
- G03: Trayectorias y límites
- G04: Ejecución y bloqueos
- G05: Correspondencias y procedencia
- G06: Ranking heredado
- G07: Integridad y compatibilidad
- G08: Separación sintético/científico
- G09: Comparabilidad y abstención
- G10: No regresión

## Límites y siguiente paso
Propósito antes de optimización; restricciones antes de preferencias; preferencia no equivale a valor; separar expectativas y resultados; contextualidad y abstención. Propuestas a contrastar con VALUE. Diferimiento de imágenes no aprobado específicamente. No pruebas nuevas, no aceptación técnica Astro, no cambio de estados TRACK, WBS, dependencias, main ni publicación. Consumo Codex cero. PT4.5: auditar fuentes metodológicas. La clasificación corrige el recuento gráfico preliminar según la matriz literal.

## Aceptación de Dirección — 2026-12-15

Dirección acepta PT4.4 v0.1 como auditoría preparatoria, incluida la matriz y el diagrama SVG depositados en 0f0c3d1e9eba5e0bf700b21357b6686c0400b3bb. Se mantiene la directriz VALUE–Full Chain. No implica validación de migración, aprobación definitiva de extensiones, autorización de implementación ni gasto. Siguiente: PT4.5. Actualización TRACK pendiente por procedimiento canónico.
