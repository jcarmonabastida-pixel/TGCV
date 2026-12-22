# Usar el Demostrador Integrado TGCV

Abre **Experimenta**. Las tres tarjetas te llevan a Diamond, al caso clínico ficticio o a un lienzo propio. **Recuperar caso o paquete** abre sesiones locales y permite revisar un paquete antes de importarlo. En móvil, **Modo y detalle** agrupa los controles de visualización. **Expediente, sesión y etapas** da acceso a los registros y a la recuperación. [Compilación en WSL](WSL-FID-007.md)

## Diamond

1. Abre Diamond para comparar la referencia y la variante. Selecciona A → C en el grafo, en el control de Variante o en el inspector. Habilitar la transición muestra 4 estados alcanzables y 2 trayectorias hacia D frente a 3 y 1 en la referencia. **Cancelar** devuelve el foco. **Crear variante** guarda el cambio y conserva la referencia.
2. En **Explorar**, selecciona origen y objetivo. Una candidata completa termina en el objetivo. Si el estado está en mitad de una trayectoria del sistema, Explorar muestra aparte la secuencia hasta ese estado. Con A → C habilitada, elegir C permite inspeccionar y trasladar A → C. Para completar la trayectoria hasta D, elige D y selecciona A → C → D.
3. En **Realizar**, confirma la secuencia para registrar la traza de simulación. A → C → D llega a D en la variante y se bloquea al primer paso en la referencia. A → B → D sirve de control. En **Valorar**, revisa la ficha sintética, ajusta fecha o incertidumbre si procede y confirma el registro. El resultado, la unidad y la fuente provienen de la traza vigente.

## CLINIC-001

En CONNECT, Modelizar permite inspeccionar el sistema con sus cinco vistas. En DECIDE, selecciona una alternativa O0–O4 y abre la observación desde una celda. La alternativa y el criterio permanecen en el editor. Despliega **Unidad, contexto y fundamento** para completar los datos o justificar una abstención. A5 conserva las evidencias con su fuente, método y límites. La decisión y la autorización son registros distintos.

En ACT, abre el segmento de A7 que quieras editar. La propuesta ficticia conserva la autorización pendiente. En LEARN, selecciona perspectiva e indicador. Las diferencias de demora, prioridad y devoluciones son −10, 0 y −3 puntos porcentuales en ventanas ficticias. El denominador de prioridad es supuesto y el ejemplo no acredita causalidad.

Abre A8 en lectura y elige **Editar aprendizaje**, **Editar preguntas abiertas** o **Editar siguiente actuación**. Cada campo se guarda como borrador por separado. **Formalizar aprendizaje** revisa y confirma el registro metodológico completo. Los demás documentos permiten editar el segmento seleccionado. **Volver al instrumento** recupera el contexto de origen.

## Caso propio y sesión

Pon nombre al caso, añade dos actores en el lienzo y elige **Añadir relación**. Selecciona la relación desde el grafo o el inspector para cambiar sus atributos. Usa **Sesión** para revisar el estado guardado y exportar. Desde la entrada puedes recuperar el caso y continuar. Un paquete de inspección da acceso a sus datos, mientras que un replay verificado registra la comprobación de la reproducción disponible.
