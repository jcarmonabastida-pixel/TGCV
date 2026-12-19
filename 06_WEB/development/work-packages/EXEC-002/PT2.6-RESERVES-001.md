# PT2.6-RESERVES-001 — Matriz de reservas y condiciones de cierre
Estado: propuesta para aprobación de Dirección. No autoriza publicación ni cierre.
Base: run 50441999808, candidato 228fee3da486c3ea99ee637634e734652cb0f3f2.
| ID | Reserva | Responsable propuesto | Hito | Criterio verificable |
|---|---|---|---|---|
| R01 | Integridad cuatro avisos | Desarrollo web | IMP-005 | PASS run 50441999808 |
| R02 | Atribución bundles JS/CSS y WASM | Desarrollo web | Prepublicación | Inventario de componentes distribuidos, dependencias transitivas y obligaciones, incluyendo Pagefind comprimido; cotejo lockfile y dist |
| R03 | Avisos accesibles en distribución | Desarrollo web | Prepublicación | Textos completos y enlaces públicos ES/EN, comprobados en dist final |
| R04 | Derechos activos propios y terceros | Dirección editorial | Prepublicación | Identificación explícita por activo, exclusiones libro, identidad, IA y reservas F3 |
| R05 | Dependencias y activos F4 | Desarrollo F4 | Integración final | Inventario actualizado, avisos, derechos y almacenamiento contrastados con implementación real |
| R06 | Titular y alojamiento | Dirección | Prepublicación | Identidad, contacto legal, proveedor, roles, logs, transferencias y retención confirmados |
| R07 | Privacidad y almacenamiento | Desarrollo web y Dirección | Validación final | Interacciones ES/EN y despliegue real, necesidad y consentimiento evaluados |
| R08 | Aprobación jurídica | Dirección con asesoramiento jurídico | Prepublicación | Textos definitivos sin marcadores, aprobación expresa |
| R09 | Contacto | Dirección | Autorización independiente | Canal monitorizado, seguridad, información y pruebas; inactivo hasta autorización |
## Puertas
IMP-005: recepción técnica y aprobación explícita de traslado de reservas, no certificación jurídica.
IMP-006: build y comprobación de exclusión de borradores y enlaces, preview legal ES/EN, navegación, anclas, responsive, accesibilidad y contacto inactivo. No promoción automática.
Integración F4: demostrador operativo obligatorio, reconciliar copy y reauditar dependencias y almacenamiento.
Producción: resolver R02–R08, gate aprobado y autorización expresa. R09 no se activa automáticamente.
Mantener reservas F3, libro preview-only, no main. TRACK por procedimiento canónico tras aceptación. Responsables son roles propuestos, no asignaciones personales.

## Diagrama de aceptación progresiva

![Arquitectura de aceptación progresiva PT2.6](PT2.6-PROGRESSIVE-ACCEPTANCE-001.svg)

Fuente canónica: [SVG](PT2.6-PROGRESSIVE-ACCEPTANCE-001.svg). Representa la propuesta de puertas y reservas de PT2.6-RESERVES-001; su custodia no implica aprobación, cierre ni autorización de producción.

## Decisión de Dirección — 2026-12-19
Aprobación expresa de la matriz y arquitectura de aceptación progresiva. IMP-005 aceptado y cerrado técnicamente con reservas R02–R09 trasladadas a sus hitos; R01 resuelta por run 50441999808. Autorizado inicio IMP-006. Sin autorización de publicación, activación de contacto ni modificación de main. TRACK pendiente de reconciliación canónica al cierre correspondiente.
