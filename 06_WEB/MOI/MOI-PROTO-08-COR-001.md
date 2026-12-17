# MOI-PROTO-08-COR-001 · Corrección de QA y accesibilidad

Fecha: 2026-12-17. Base `497e94cd3a955779a79e0b3f94f143bb42c9b9a6`, candidato `96a270a817156c8bd2ce9ddaf16f54d50cbb8ec2`, rama `web/moi-prototype-001`. [Diff](https://github.com/jcarmonabastida-pixel/TGCV/compare/497e94cd3a955779a79e0b3f94f143bb42c9b9a6...96a270a817156c8bd2ce9ddaf16f54d50cbb8ec2). No se altera main, el catálogo ni los modelos científicos, y se mantiene el diseño del MOI salvo el control de limpieza. Sin créditos adicionales Codex.

| Hallazgo de [run 50175208254](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50175208254) | Correctivo |
|---|---|
| E2E: atributo JSON ausente en las dos suites MOI; 0 pruebas descubiertas | Importación con `with { type: 'json' }`, patrón ya existente en E2E Playground. |
| ARIA en Starlight: etiqueta prohibida/no soportada en strong | Contador visual igual, incluido guion para cero; span visual aria-hidden y valor numérico accesible actualizado por la misma consulta. Se comprueban ambos valores en 30 combinaciones sin bajar exigencia axe. |
| WebKit oscuro: botón Limpiar selección 1.81:1 | Apariencia explícita, fondo TG #176B78, texto blanco #fff (contraste teórico 6.16:1), tamaño mínimo 44 px y foco existente. No afecta al centro ni al despliegue Home. |
| Playground: selectores de prueba obsoletos tras aprobar dos desplegables | Selectores por data-pg-method/data-pg-process; axe abre los dos y E2E comprueba proceso inicial cerrado. Se preserva el código del Playground. |

## Validación auxiliar
- `node --check` de cuatro suites modificadas: PASS.
- Carga JSON ESM y consulta en Node 24.24.0: PASS, 16 oportunidades.
- `npm run moi:check`: PASS.
- `npm run test:moi`: 121/121 PASS.
- Integridad/recuperación del commit remoto y seis blobs: PASS. No Actions automáticas por push observadas.
- Astro check, Vitest completo, build y browser del candidato corregido: NOT RUN. No se considera superada ninguna incidencia por una corrección sin revalidación.

## Revalidación — despacho confirmado

Dirección ejecuta el comando propuesto para el nuevo SHA (autorización específica mediante ejecución manual). [Run 50176786046](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50176786046), número 38, intento 1, rama `web/moi-prototype-001`, SHA `96a270a817156c8bd2ce9ddaf16f54d50cbb8ec2`, inicio 2026-12-17T22:49:17Z. En la primera consulta, los tres jobs han superado validación de entradas, checkout, verificación SHA y npm ci; instalación de navegadores en curso.

- [browser (chromium) — 154738904373](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50176786046/job/154738904373): verificación SHA y dependencias PASS; resultados E2E/axe pendientes.
- [browser (firefox) — 154738904852](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50176786046/job/154738904852): verificación SHA y dependencias PASS; resultados E2E/axe pendientes.
- [browser (webkit) — 154738904891](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50176786046/job/154738904891): verificación SHA y dependencias PASS; resultados E2E/axe pendientes.

No se reintenta el run anterior ni se modifica el candidato en ejecución. No corregir otros paquetes sin su mandato. Pendiente resultado y recuperación de evidencia.
