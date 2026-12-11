# TGCV — Registro de evidencias y artefactos

## 1. Función

Este registro permite localizar y contrastar las evidencias que respaldan afirmaciones científicas, aceptación de software o capacidades de infraestructura. Ninguna de esas categorías sustituye a otra. Un PASS de un fixture no valida el producto ni una conclusión científica.

![Ciclo de evidencias](figures/ciclo-evidencias.svg)

## 2. Identidad mínima y custodia

Cada entrada registra cuestión o criterio, fuente, revisión Git, ejecución e intento cuando existan, resultados, integridad, estado de revisión, restricciones de acceso y destino de custodia. La ubicación no demuestra por sí sola autenticidad; la integridad no autoriza publicar.

Los expedientes científicos aprobados conservan su fuente original. TGCV-Evidence se reserva para custodia privada autorizada; TGCV-Exchange para intercambios temporales autorizados; los artefactos de Actions pueden caducar. Las copias públicas requieren selección, licencias y permisos verificados.

## 3. Evidencia científica preservada

**C10-S Direct Z_T.** Se conserva como evidencia causal sintética acotada para V_CONT; no demuestra validez empírica ni capacidad predictiva.

El [release confirmatorio](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-confirmatory-evidence) contiene `confirmatory.zip` y `preservation-audit.json`. La revisión canónica corresponde al candidato `9c17fcf6b45102764e83d64aa357b1bb43c9c947`. La auditoría de preservación reporta 3606 archivos y 1800 identidades primarias únicas; [run de ciencia 47239499158](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47239499158). El SHA-256 del ZIP es `d5b22c626663190a58c46376cb5d1a699c6908ec203424870c1a0c2f4ca56e2f`.

Registro de preservación: [fuente canónica](https://github.com/jcarmonabastida-pixel/TGCV/blob/main/00_GOVERNANCE/SIP/TGCV_C10_S_DIRECT_ZT_PRESERVATION_RECORD_001.md). Metadatos y huella declarada contrastados en Source Inventory §12.1; no se recalculó el ZIP en esta consolidación. El PDF local Tier A no es el artefacto confirmatorio. Las ocho rutas experimentales anteriores están localizadas; su comprobación material se realizará por paquete SP3.

La matriz científica vigente y el procedimiento de actualización gobiernan la interpretación de cualquier resultado. Las evidencias sintéticas acotadas no se presentan como generalización empírica.

## 4. Acreditación de ingeniería y navegadores

| Evidencia | Resultado y alcance | Estado de custodia |
|---|---|---|
| Validación técnica de Cloud | `npm ci`, `validate` y 8/8 unitarias PASS comunicados | Diagnóstico de PoC; logs temporales no depositados de forma independiente |
| PoC Playwright en Cloud | 0/3 motores con navegación bajo controles exigidos | Limitación del ejecutor observado, no imposibilidad universal |
| Chrome gestionado | 6/6 comprobaciones funcionales/responsive/axe en fixture | Parcial; no sustituye suite TGCV |
| Actions C03.5 | 330 E2E, 51 accesibilidad PASS, cero FAIL y 42 exclusiones justificadas | Acreditación histórica del runner; ZIP no revisados íntegramente |
| Circuito autónomo | Ensayos sintéticos y hospedados parciales; J04/R03 no cerrados | Activo congelado, C01–C04 STOP |

El [informe de la PoC](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md) distingue los resultados observados de lo que quedó sin acreditar. El [contrato de navegador](technical/TGCV_WEB_BROWSER_VALIDATION_CONTRACT.md) define las evidencias que deben producir los paquetes futuros.

## 5. De un resultado a una ficha pública

SP3 identifica la afirmación y el expediente, contrasta originales y permisos y prepara una ficha ES/EN con ID estable. El manifiesto de publicación consigna fuente, idioma, revisión, digest cuando proceda, licencia, destino y comprobación de enlaces. La aceptación editorial y científica no constituye autorización de subir datos ni de desplegar.

Los originales no se modifican; las copias autorizadas se verifican antes y después de su transferencia. Las rutas locales y enlaces temporales de Actions no se ofrecen como destinos públicos permanentes.

## 6. Antecedentes

Los manifiestos, huellas, runs, informes de etapa B/C y procedimientos anteriores permanecen en los expedientes individuales y en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development). El registro actual muestra la evidencia necesaria para decidir el desarrollo web, no una reproducción cronológica de cada intento.
