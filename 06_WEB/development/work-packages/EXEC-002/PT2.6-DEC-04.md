# PT2.6-DEC-04 · Política de privacidad, alojamiento y tratamiento de datos

2026-12-19. Propuesta pendiente de aprobación. Base AUDIT-001/003/008/009, DEC-01 a 03 aprobadas. A: servicios externos de seguimiento y gestión; B (recomendada): minimización, procesamiento local y servicios justificados; C: exclusión absoluta de tratamientos personales. Principios: minimización, procesamiento local viable, ausencia de seguimiento publicitario, transparencia, control del usuario, seguridad y conservación limitada, evaluación previa de cambios, normativa aplicable.

## Matriz de decisiones propuestas
| Ámbito | Criterio |
|---|---|
| Web pública | Acceso sin cuenta obligatoria; alojamiento estático preferente; proveedor, dominio, CDN/DNS, logs, contratos, roles, transferencias y conservación pendientes de confirmación |
| Analítica | No incorporar analítica de visitantes por defecto; nueva decisión expresa y evaluación previa si surge necesidad |
| Tema | localStorage starlight-theme para preferencia; verificar duración, finalidad y excepción de consentimiento |
| Playground | sessionStorage tgcv.pt43.ref1 para continuidad de idioma; eliminar tras recuperación; comprobar funcionamiento |
| Buscador | Pagefind local; verificar tráfico y almacenamiento efectivo |
| Enlaces externos | Navegación voluntaria; evitar cargas de terceros innecesarias; revisar referrer |
| Demostrador | Diseño local IndexedDB, importación/exportación, borrado y control de casos; no sincronización remota por defecto; revisar tratamiento de datos personales y seguridad antes de activar F4 |
| Contacto y contribuciones | Inactivos hasta DEC-05 y autorización separada; finalidad, base jurídica, conservación, canal, destinatarios y seguridad por definir |

## Modelo conceptual
![Privacidad desde el diseño TGCV](PT2.6-PRIVACY-DESIGN-001.svg)

## Condiciones pendientes
Identificar responsable y datos de contacto publicables; confirmar jurisdicción y normativa aplicable (RGPD/LSSI si corresponde); proveedor/dominio y condiciones reales; inventario de logs y plazos, encargados y transferencias, bases jurídicas por finalidad, derechos y autoridad de control. No afirmar ausencia de tratamiento por ser web estática. AUDIT-003 local parcial: 18 rutas HTTP 200, sin cookies ni solicitudes externas según resumen; JSON e interacciones pendientes. Verificar despliegue real, cabeceras, red, almacenamiento y consentimiento cuando proceda. No instalar banner por defecto ni afirmar exención general: evaluar cada acceso/almacenamiento y necesidad técnica. Sin publicación, activación de contacto, cambios web, F4, TRACK ni main. Aprobación de principios separada de datos operativos y revisión jurídica.

## Aprobación de Dirección · 2026-12-19
Dirección aprueba alternativa B y ocho principios: privacidad desde diseño y por defecto, minimización, procesamiento local preferente, ausencia de seguimiento publicitario y evaluación previa de servicios. Datos operativos y revisión jurídica pendientes; no autoriza publicación ni contacto.
