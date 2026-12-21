# Experimenta con el Demostrador Integrado TGCV

Abre la web con la [guía WSL](WSL.md) y entra en **Experimenta**. Elige **Abrir Diamond**, **Explorar caso clínico** o **Crear caso propio**. **Recuperar caso o paquete** permite volver a una sesión guardada o revisar un archivo JSON. [Captura de la entrada](evidencia/M4/capturas/guia-es-entrada.png)

**Guiado** deja a mano la actividad del caso y su interpretación. **Libre** mantiene los instrumentos y permite abrir la ayuda cuando la necesites. Los tres niveles de detalle dan acceso progresivo a la representación, la evidencia y los identificadores. Cambiar de modo o de instrumento conserva el caso activo.

## Diamond · De una intervención a un resultado sintético

1. Abre Diamond y elige **Probar A → C** para ir a Experimentar. La referencia tiene A → C deshabilitada. **Cambiar A → C** abre la vista previa de la variante desde el encabezado o la arista. **Estado en la variante** elige la condición. La referencia permanece visible con 3 estados alcanzables y 1 trayectoria hacia D. La vista previa muestra 4 y 2 al habilitar la transición. **Cancelar** conserva la referencia y el foco. **Crear variante** guarda una revisión independiente. [Captura de la vista previa](evidencia/M4/capturas/guia-es-diamond-previa.png)
2. En **Explorar**, selecciona origen A y objetivo D. Consulta accesibilidad local, alcanzabilidad y candidatas. La primera describe las transiciones habilitadas desde el origen. El conjunto alcanzable y una enumeración con límites responden a preguntas distintas. Elige A → C → D y envíala a **Realizar**. La transferencia prepara la secuencia para revisión. [Captura de Explorar](evidencia/M4/capturas/guia-es-explorar.png)
3. En **Realizar**, simula A → C → D en referencia y variante. En la referencia se bloquea el primer paso y C → D queda pendiente. En la variante la traza llega a D. Simula A → B → D como control. En **Valorar**, revisa el resultado sintético precargado desde la traza. La unidad identifica qué se midió; fuente, fecha y escenario identifican su procedencia. Contexto e incertidumbre delimitan la interpretación. Guarda el registro solo tras revisarlo.

## CLINIC-001 · Evidencia, decisión y aprendizaje

Abre **Explorar caso clínico**. ALIGN presenta intención y salvaguardas. SENSE ofrece H1–H6 como hipótesis por contrastar. CONNECT enlaza el VSM y sus cinco vistas. Usa el grafo, sus controles **Ajustar** y **Ampliar**, y la lista estructurada para inspeccionar nodos y relaciones.

En DESIGN y DECIDE, compara O0–O4 por criterio. Abre el detalle de una observación para leer unidad, contexto, observador, fundamento y límites. A5 conserva la evidencia, incluida la contradictoria. Una celda sin observación queda explícitamente vacía. Registra el juicio, la alternativa o la abstención en el editor de decisión. [Captura de Evaluar](evidencia/M4/capturas/guia-en-evaluar.png)

En ACT, abre el plan propuesto A7 y revisa alcance, responsables, actuaciones, recursos, dependencias, salvaguardas y condiciones. El caso ficticio mantiene la autorización pendiente. En LEARN, verifica las demoras (56/200 → 36/200, −10 pp), la calidad prioritaria (48/50 → 48/50, 0 pp, denominador supuesto) y las devoluciones (30/200 → 24/200, −3 pp). Las ventanas de cuatro semanas son ficticias. Carga, cobertura y equidad tienen información insuficiente. Estas cifras permiten practicar la valoración y dejan abiertas la causalidad, la eficacia y el valor global. [Captura de Valorar](evidencia/M4/capturas/guia-es-valorar.png)

**Revisar borrador A8** abre el registro de aprendizaje. Describe qué observas, qué preguntas siguen abiertas y qué actuación propones. Desde **Expediente** puedes seguir A1–A8 y A5. Cierra el registro y vuelve a SENSE conservando el historial. [Captura del expediente](evidencia/M4/capturas/guia-es-expediente.png)

## Caso propio · Crear y recuperar

Introduce un nombre y abre el lienzo. Añade dos actores con nombres descriptivos. Usa **Añadir relación** y elige origen, destino y tipo de relación. Selecciona la relación en el grafo o la lista, revisa su identidad y abre su editor. [Captura de la creación](evidencia/M4/capturas/guia-es-caso-propio.png)

Abre **Sesión** para revisar la revisión activa, exportar o cambiar de caso. Desde la entrada, **Recuperar caso o paquete** te deja elegir una copia local o un archivo. Revisa el resumen antes de confirmar la importación. El diagnóstico de un archivo inválido conserva el caso. Un paquete de inspección da acceso a sus datos. Un replay verificado registra la comprobación de la reproducción disponible. Los ejemplos y sus copias conservan expedientes separados.
