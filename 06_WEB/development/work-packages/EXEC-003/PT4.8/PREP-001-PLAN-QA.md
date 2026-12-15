# PT4-IMPLEMENTATION-PREP-001 — Plan integrado y QA
Base de diseño d837910d8ca9595d716f7463a21eade5b775f054; autorización 49ab41d7fb99d647d12b6734a19704937fb8b10b. Derivado, no altera manifiesto v0.8. Lanzamiento diferido.

## Incrementos y dependencias
I0: fijar SHA de código, inventario histórico, contratos, fixtures y harness. I1 depende de I0: motor puro y concordancia. I2 depende de contratos I0: dominio, Store, coordinador, persistencia. I3 depende de interfaces I1/I2: Modelizar, Experimentar, Explorar. I4 depende de I3: Evaluar, Realizar, Valorar. I5 depende de I2 y contratos de instrumentos: VALUE, A1–A8, G0–G6. I6 depende de I3–I5: Diamond y CLINIC-001. I7: shell Astro desde I0, integración completa tras I6. I8: QA integrada tras I7. QA incremental desde I0. Sin nuevas puertas administrativas entre incrementos.

## Especificación de pruebas (diseño, no ejecución)
Cada caso: ID Q, IDs de requisitos, fixture y revisión, precondiciones, acción, oráculo, evidencia, resultado PASS/FAIL/NOT RUN/BLOCKED. No equiparar existencia de prueba a PASS.
Q01 importar válido, editar y rechazar inválido sin mutación.
Q02 dos grafos diferenciados, relaciones tipadas y edición estructurada equivalente.
Q03 cubrir los tres resultados canónicos de condiciones y procedencia.
Q04 derivar, revisar, rechazar y aplicar mappings; conflicto no muta.
Q05 comprobar conjunto accesible y motivos frente a fixture independiente.
Q06 comprobar alcanzabilidad y delta separados de accesibilidad.
Q07 enumeración con límites, truncamiento explícito.
Q08 secuencia válida y bloqueada; prerrequisitos y traza del primer bloqueo.
Q09 preferencias explícitas, restricciones, empates y repetibilidad.
Q10 criterios heterogéneos sin puntuación universal.
Q11 caso incomparable y abstención explícita.
Q12 resultado sin inferencia automática de valor o causalidad; valoración contextual.
Q13 referencias A1–A8 y evidencia contradictoria sin duplicación.
Q14 cinco vistas VSM y formalización explícita; CLINIC pendiente no habilita cálculo no acreditado.
Q15 navegación libre sin aprobar puertas; decisión no autoriza realización; simulación computacional separada de realización efectiva.
Q16 nuevo ciclo conserva anterior y aprendizaje.
Q17 alternar guiado/libre conserva revisión, escenario y selección.
Q18 cambio invalida dependencias afectadas, no borra historia.
Q19 variantes conservan baseline y referencias.
Q20 resultado asíncrono obsoleto no sobrescribe revisión nueva.
Q21 guardar, recargar, simular fallo y recuperar revisión confirmada.
Q22 exportar/importar paquete autocontenido, verificar referencias.
Q23 rechazar entradas inválidas o no confiables sin efectos parciales.
Q24 compatibilidad histórica y replay con perfiles exactos.
Q25 recorrido completo, propósito previo y profundidad progresiva.
Q26 seis instrumentos sobre mismo Store, equivalencia de edición.
Q27 seis anchuras por dos idiomas y dos temas (24 combinaciones); paridad funcional, tokens y fuente efectiva.
Q28 teclado, foco, alternativas al arrastre, contraste, lector de pantalla, reflow, movimiento reducido, objetivos táctiles; separar axe de comprobación humana.
Q29 comparar JS/Python con fixtures históricos y resultados independientes, registrar divergencias.
Q30 ejecutar regresiones históricas aplicables; FC10 diferido.
Q31 medir carga inicial/diferida y regresión Home; no inventar umbral.
Q32 manifiesto, SHA, logs, capturas, resultados por requisito y recuperación independiente.

## Condiciones
Preservar perfiles, formatos históricos y 35 contratos. No cambiar Playground ni main. No ejecutar todavía. La matriz semántica individual sigue pendiente de cierre; este plan no acredita su resolución ni sustituye los criterios originales. PT4.11 conserva aceptación funcional. TRACK pendiente.
