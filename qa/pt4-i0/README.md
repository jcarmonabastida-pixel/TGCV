# Admisión técnica del demostrador TGCV

PT4.7, PT4.9 y PT4.10. Mandato v0.6 en `b8aef4232a40bc27c0d13649aa9d4350ec44d74b`.
Base técnica `6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee`, verificada contra `web/integration-current-001`. Candidato `web/pt4-demostrador-integrado-v06`.
Codex Cloud operativo y Dirección confirma la adquisición previa de los 500 créditos. El consumo efectivo de la sesión no es observable.

## Fuentes y trazabilidad

El manifiesto v0.8 coincide para 71 archivos. Las 113 filas canónicas corresponden con la revisión y el delta. Se conservan 141 requisitos heredados, 46 controles transversales y 95 asociaciones. En CAS05 se conserva Q24 como vínculo adicional propuesto, junto con Q01, Q22 y Q23 según sus fuentes. Una asociación acredita cobertura únicamente mediante una aserción específica y ejecutada. Por ejemplo, Q17 no acredita pureza de consultas ST04 y Q25 no acredita por sí sola el aislamiento de capas AC05. Las matrices generadas conservan cada conjunto de vínculos y parten de NOT RUN.

Las 40 capacidades coinciden literalmente con PT4.4. FC10 permanece diferida. El corte histórico aporta el motor, el grafo TGCV, la transcripción española acotada, correspondencias, ranking, trazas y formatos. FC24–25 y FC31–33 requieren el contexto VALUE aprobado. FC38–40 requieren integración del Store, experiencia y QA. La evidencia histórica solo se imputa al código y perfil probados.

Q27 verifica 320, 390, 768, 1024, 1440 y 1920 px, dos idiomas, dos temas y las tres composiciones de PT4.8 §77. Q28 conserva las comprobaciones humanas separadas de axe. Q31 compara contra esta base con las mismas condiciones. Fuentes jurídicas PT2.6 y recepción PT4.11 conservan su propio ámbito.

## Decisión técnica de Dirección

Dirección confirmó en esta sesión el perfil 3 como operativo y la alcanzabilidad exhaustiva del oráculo como referencia. Las cotas pertenecen a la enumeración y su truncamiento se muestra explícitamente. Los perfiles 1 y 2 se preservan mediante adaptadores de replay con identificador de versión y procedencia verificable. Un paquete sin evidencia suficiente conserva un diagnóstico sin declaración de equivalencia.

En `d717c36831c7a203ec7cdc15c79bc23351f36e63`, ambos runtimes rechazan 1 y 2. `8978258645836082f1eaebe41c18824f7c2221c5` conserva la implementación anterior a ese retiro. A profundidad 1, con etiqueta de motor y perfil iguales, el JavaScript histórico excluye S3 de baseline y disable_T2. El blob Python fijado conserva S3 en ambos casos. Se registran divergencias y se mantienen las huellas originales de paquetes. La adaptación del ciclo de vida usa COMPLETED en el candidato y preserva el PASS del test de referencia.

Afecta FC13–17, FC26–28 y FC34–37, CT04–06, CT09–11, CT16–17, PV06, PV10, PV14–15, CAS05, CAS07–08 e INS10–13. Pruebas Q05–Q08, Q22–Q24 y Q29–Q30. Las pruebas del producto se registran separadamente.

## Reproducción desde la raíz

```sh
git fetch --no-tags origin web/integration-current-001 strategy/tgcv-web-master
python3 qa/pt4-i0/sources.py --matrices /ruta/escribible/pt4-matrices
node qa/pt4-i0/historical.mjs
(cd prototypes/collective_toy && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_collective_toy_engine_001 test_collective_toy_sequentiality_001)
```

El ensayo JS ejecuta el tramo computacional histórico sin DOM. Su comando debe completar y registrar 2 divergencias conocidas en Q06/Q29. El oráculo Python dio O01–O07, 8 conjuntos alcanzables y el truncamiento previstos. Las 84 regresiones Python pasaron. Esta evidencia histórica no se usa como PASS del candidato.

En la base, Node 24.22.3 y npm 11.19.1. `npm ci` completó con caché escribible, `astro check` registró 0 errores y 2 indicaciones, Vitest 29/29, MOI 122/122 y Astro generó 74 páginas. `npm run validate` se detuvo en ESLint con 140 errores preexistentes. Se ejecutaron unitarias y build por separado para disponer de una línea de base. I0 no cambia archivos web.
