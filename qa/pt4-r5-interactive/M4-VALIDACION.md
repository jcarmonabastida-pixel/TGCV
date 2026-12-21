# M4 · Validación integrada y evidencia

La [primera ejecución acumulativa](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50843570540) usa `259220549d14b8d65863e3fc64608d716d302e63`. El workflow comprueba el SHA de su definición y el de la rama antes de instalar o ejecutar código. La matriz incluye Chromium, Firefox y WebKit, cada uno en escritorio, tableta y móvil. El barrido Q27 fija seis anchuras CSS, dos idiomas, dos temas y las tres composiciones. La prueba Q28 de Firefox conserva los mismos criterios axe de R4 y la comprobación de ausencia de marcos en su ámbito.

La [pasada sobre el correctivo](evidencia/M4/ejecucion-50847466822.md) fija `2b087510ea0113abca070fb0b7728579aaf06312`. Se conservan los [24 fallos de la primera pasada por navegador](evidencia/M4/ejecucion-50843570540.json). El correctivo restituye foco al contenedor al abrir un caso, alinea las superficies comparadas en escritorio y ordena el VSM antes del inspector. Las pruebas apuntan a la traza visible, al diálogo de A7 y al comparador real con la referencia seleccionada. Chromium y WebKit completaron toda la suite del correctivo. Firefox ejecutó las aserciones de navegación y foco. Cerró el renderizador en tres análisis axe en el primer intento y en cuatro en la repetición. ES escritorio y EN tableta siguen sin resultado axe de Firefox. La acumulativa conserva conclusión Failure. El corte M4 documentó la pausa para obtener una lectura de capacidad y la decisión de Dirección sobre la reserva. La decisión posterior consta en el [acta M5](M5-ENTREGA.md).

## Comprobaciones de contrato

| Comprobación | Resultado sobre el SHA corregido | Evidencia |
|---|---|---|
| Pruebas unitarias | 66 Vitest y 122 de MOI aprobadas | Actions y ejecución local |
| Libro editorial | 36 pruebas aprobadas. Staging determinista, validación aprobada y 376 salidas en un checkout temporal `PREVIEW_ONLY` del SHA candidato. | [Informe exacto PREVIEW_ONLY](evidencia/M4/contratos/libro-preview.json) |
| Build y tipos | Build ordinario de 74 páginas, Home ES/EN idénticos a R4 en el cotejo local, Astro check con 0 errores y 5 indicaciones heredadas. | Verificación de Home y [comparación Q31](evidencia/M4/ejecucion-50847466822.md) |
| Q06–Q08 y Q29 | Concordancia JS/Python para el fixture temporal a profundidades 1 y 4 y los casos O01–O07. Las divergencias a profundidad 1 del navegador histórico se reprodujeron en baseline y `disable_T2`, como registra PT4-I0. | [Concordancia](evidencia/M4/contratos/concordancia.log) · [Histórico](evidencia/M4/contratos/replay-historico.log) |
| Q20 | Tres carreras probadas. El cambio de modelo, correspondencia o escenario conserva el historial y rechaza el resultado anterior. | [Carreras](evidencia/M4/contratos/q20-carrera.json) |
| Q24 | Reconstrucción exacta de las dos referencias v001/v002. El diagnóstico de históricos conserva procedencia y el alcance de su adaptador. | [Fixtures](evidencia/M4/contratos/fixtures.log) |
| Legal | Ocho rutas de ES/EN inventariadas, sin violaciones de aislamiento en el build ordinario. | [Aislamiento](evidencia/M4/contratos/legal-isolation.json) |

Entorno local Linux, Node 24.22.3, npm 11.19.1, Python 3.12.14. El flujo oficial fija las versiones descritas en [WSL](WSL.md). El lint focalizado del cambio de R5 pasó. El comando `npm run validate` completo en la base R4 se detuvo con 140 errores de lint previos fuera del diff de producto. Las etapas de tipos, pruebas y compilación se ejecutaron por separado.

## Matrices y cotejo visual

El [generador](trazabilidad.py) conserva los campos y filas del expediente R4 y añade los resultados diferenciales de R5 por ID. Los [deltas HV-R4 y C01–C12](delta-r5.csv) tratan por separado las observaciones o tareas de R5. El estado de la suite y sus evidencias por perfil se consolidan a partir de los informes del SHA probado. Los ocho [controles humanos](matrices/ACC-humana.csv) se reservan para la recepción de Dirección.

Los materiales [ES](GUIA-ES.md) y [EN](GUIDE-EN.md) cubren Diamond, CLINIC-001 y el caso propio. El registro de cada captura identifica el SHA, caso, superficie, motor, idioma, tema y anchura. Las pruebas focalizadas del expediente M0–M3 conservan sus propios SHA.

| Cotejo de la disposición | Anchura CSS, idioma y tema | Capturas |
|---|---|---|
| Diamond, Modelizar · Estado y transiciones | 1440, ES, claro | [R4](../pt4-r4-cd/evidencias/E/viewport/pt4-es-light-1440.png) · [R5](evidencia/M4/capturas/pt4-es-light-1440.png) |
| Diamond, Experimentar · Reflujo de referencia y variante | 390, ES, claro | [R4](../pt4-r4-cd/evidencias/E/viewport/pt4-es-light-390.png) · [R5](evidencia/M4/capturas/pt4-es-light-390.png) |
| Diamond, Experimentar · Correspondencia de posiciones en paralelo | 1920, ES, claro | [R4](../pt4-r4-cd/evidencias/E/viewport/pt4-es-light-1920.png) · [R5](evidencia/M4/capturas/pt4-es-light-1920.png) |
| CLINIC-001, Valorar · Resultados y límites | 1440, EN, oscuro | [R4](../pt4-r4-cd/evidencias/E/comparativas/E-clinic-learn-en-dark-1440-candidato.png) · [R5, recorte de indicadores](evidencia/M4/capturas/guia-en-valorar.png) |
