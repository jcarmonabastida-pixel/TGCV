# M5 · Remisión de R5 a revisión humana

Dirección autorizó el 21 de diciembre de 2026 la entrega con la reserva Q28. Se remite un candidato para revisión humana PT4.11. Resolver esa reserva es requisito para la aceptación definitiva. La acumulativa conserva su resultado `failure` y el dictamen de accesibilidad queda parcial.

## Identidad de entrega

| Referencia | Valor |
|---|---|
| Mandato R2-FID-005, revisión 3 | `02ab6d44a2348cb642a866d88f1930a6cd360960` |
| Base R4 | `f60caa15878118b8d83ae423c2544089437bee54` |
| Rama candidata | `web/pt4-demostrador-integrado-r5-interactive` |
| SHA técnico probado | `2b087510ea0113abca070fb0b7728579aaf06312` |
| Árbol `web` | `d0308e35a2734e6db0cf72303338d45f25122e49` |
| Árbol `.github` | `a07400f59f0c3000385ee1d57fe86bfc14b98553` |
| Punto de control documental M4 | `3337292df863eac8ec11724829c40f9a435718f3` |

El SHA de entrega es el commit que incorpora esta acta en la rama candidata. Se comprueba su identidad técnica con `git diff --exit-code 2b087510ea0113abca070fb0b7728579aaf06312 HEAD -- web .github` desde ese commit. El [manifiesto](manifest.sha256) fija el contenido del expediente.

## Reserva Q28 y recepción

| Prioridad | Pendiente | Condición de resolución |
|---|---|---|
| 1 · Bloquea la aceptación definitiva | Q28 en Firefox, ES escritorio (1440 × 900) y EN tableta (768 × 1024). El renderizador se cerró durante axe en ambos intentos. Los cuatro perfiles Firefox restantes tienen un resultado concluido en al menos un intento. Chromium y WebKit aprobaron las comprobaciones Q28 de sus perfiles. | Obtener resultados concluyentes y verificables en las dos configuraciones de Firefox con el mismo alcance de prueba, reglas axe y aserciones. Registrar la causa si se consigue aislarla, y la evidencia del resultado. [Resultados por perfil e intento](evidencia/M4/ejecucion-50847466822.md) · [Logs y trazas Q28](evidencia/M4/q28-firefox/) |
| 2 · Recepción humana | Validar uso con teclado, lector de pantalla y tacto, foco, contraste y ampliación. Probar la edición desde la superficie, Diamond, CLINIC, caso propio, recuperación y perfil histórico, y recorrer la web integrada. | Registrar el resultado de cada tarea y cualquier ajuste localizado que se observe. La revisión manual aporta evidencia propia de los ocho controles humanos. [Guion de recepción](REVISION-HUMANA.md) · [Matriz de controles humanos](matrices/ACC-humana.csv) |

La comparación de carga R5/R4 terminó correctamente en Actions. La descarga de su ZIP desde Cloud devolvió HTTP 403. Quedan registrados el paso de Actions, las muestras del candidato y la verificación independiente local de Inicio y de las carreras. [Evidencia M4](M4-VALIDACION.md)

Para iniciar la revisión, usar la [guía WSL](WSL.md) con el SHA técnico indicado. Están disponibles la [guía ES](GUIA-ES.md), la [guía EN](GUIDE-EN.md) y el [índice de capturas](indice-capturas.csv). Los enlaces de recuperación de los artefactos y los pasos de verificación están en [Custodia](CUSTODIA.md).

El control de capacidad de M5 quedó registrado en la bitácora privada de Dirección. El máximo autorizado es de 220 créditos, incluida la contingencia, y la reserva protegida es de 110. El expediente se entrega en la rama candidata y la aprobación definitiva corresponde a Dirección en PT4.11.
