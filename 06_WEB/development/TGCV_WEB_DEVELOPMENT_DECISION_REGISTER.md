# TGCV — Registro de decisiones de desarrollo

## 1. Cómo se utiliza

Este registro resume las decisiones que gobiernan actualmente la web. No sustituye sus fuentes originales ni reproduce todas las deliberaciones. El detalle de las autorizaciones técnicas y su evolución permanece en el [expediente histórico](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development). Una aprobación anterior no autoriza repetir hoy una ejecución o ampliar su alcance.

| Ámbito | Decisión aplicada | Consecuencia |
|---|---|---|
| Planificación | DEC-WEB-PARALLEL-001 · Dirección, 2026-12-11 | F1, F3 y F4 etapa 1 concurrentes tras F0; exploradores tras integración de Parte I en Starlight; F5 converge |
| Modelo de ingeniería | DEC-PT0-CLOUD-004 | Codex Cloud + GitHub Actions + revisión humana |
| Corrección automática | DEC-PT0-CLOUD-004 | Circuito congelado y no bloqueante para F1; R03 abierta |
| Git y continuidad | DEC-DEV-ADMIN-CONTINUITY-001 | Comprobaciones compensatorias ante visibilidad administrativa limitada |
| Producto web | Arquitectura Astro/Starlight aprobada | Una sola web, rutas bilingües y diseño compartido |
| SP1 | DEC-SP1-BILINGUAL-001 | PT1.1 compartido y Home ES/EN antes de las demás páginas |
| SP2 | DEC-SP2-EDITORIAL-001 | Libro independiente y sincronización unidireccional |
| SP3 | DEC-SP3-ARTIFACT-PUBLICATION-001 | Preservación de originales, publicación selectiva autorizada |
| SP4 | DEC-SP4-INTEGRATED-001 | Un único demostrador Full Chain + VALUE |
| Distribución | DEC-PUB-ORG-001 | Destinos organizativos y manifestación selectiva; publicación pendiente |
| Intercambio temporal | DEC-CLOUD-EXCHANGE-002 | TGCV-Exchange privado con autorización y controles propios |

## 2. Arquitectura operativa

La web se desarrolla en Codex Cloud y utiliza GitHub como fuente de verdad. Las pruebas de navegador se delegan en Actions; una persona revisa los resultados y solicita las correcciones correspondientes. No se habilita automáticamente el corrector experimental ni el consumo de API.

```mermaid
flowchart TD
 A[Modelo Cloud-first] --> B[Ingeniería en Codex Cloud]
 B --> C[GitHub: candidatos y fuentes]
 C --> D[Actions: validación]
 D --> E[Revisión humana y aceptación]
 E -->|fallos| B
```

La PoC mostró que Playwright no pudo navegar en el ejecutor Cloud con los controles requeridos, aunque el fixture de Chrome gestionado sí funcionó. Por tanto, la arquitectura totalmente integrada en Cloud no quedó acreditada para las pruebas de navegador.

## 3. Autorizaciones y límites

El trabajo de un paquete se desarrolla dentro del alcance aprobado. Las autorizaciones de implementación, escritura en GitHub, dispatch de Actions, gastos y publicación son distintas y no se sustituyen entre sí.

La rama de integración es `strategy/tgcv-web-master`. `main` no se modifica sin autorización expresa. Toda escritura en el repositorio público requiere verificar contenido, disparadores y seguridad. Cuando los controles administrativos no son visibles se aplica el [protocolo de continuidad](technical/TGCV_WEB_GIT_CONTINUITY_PROTOCOL.md), sin eludir reglas ni permisos sustantivos.

La investigación científica, los manuscritos aprobados y los experimentos cerrados mantienen su gobernanza propia. El proyecto web no puede reinterpretarlos unilateralmente.

## 4. Estado de aplicación

**PT0 está pendiente de aceptación.** Antes de F1 deben revisarse documentos e instrucciones, workflow y cobertura E2E/a11y, procedimiento de informes y puertas de aceptación.

El circuito de corrección autónoma conserva sus activos y ensayos como antecedentes. La prueba hospedada de J04 no acreditó su funcionamiento completo; R03 continúa abierta y C01–C04 permanecen en STOP. Nada de ello constituye una puerta de F1 bajo la arquitectura aprobada.

## 5. Custodia del expediente histórico

Las autorizaciones, run IDs, hashes y diagnósticos anteriores están disponibles en el [registro de decisiones de la revisión fijada](https://github.com/jcarmonabastida-pixel/TGCV/blob/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development/TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) y en los expedientes individuales de `work-packages/PT0/`. No se borran ni se presentan como mandatos actuales.

Cuando una nueva decisión cambie este registro, deberá modificarse la sección conceptual correspondiente del Plan Maestro o de las instrucciones operativas, no añadirse al documento una crónica acumulativa.
