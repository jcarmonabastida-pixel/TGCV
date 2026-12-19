# PT2.6-AUDIT-008 · Alojamiento, servicios externos y tratamiento de datos

2026-12-19. Base d828da84458d50fe493e7ea980727aba5fe25280. Revisión documental inicial. astro.config.mjs sin adaptador de servidor ni configuración explícita de alojamiento de producción; Starlight y Pagefind, recursos locales. No equivale a acreditar proveedor ni ausencia de tratamientos en producción. AUDIT-003: 18 rutas locales HTTP 200, cero solicitudes externas/cookies/Set-Cookie según resumen comunicado; JSON íntegro e interacciones específicas pendientes. GitHub Actions y repositorios de desarrollo/custodia no equivalen a alojamiento público. Registro de decisiones: publicación no autorizada, libro preview-only, contacto inactivo. No extrapolar Pages de TRACK a web pública.

| Escenario | Tratamiento / requisito |
|---|---|
| Desarrollo y QA | GitHub, Actions, logs y artefactos; acceso restringido según configuración; no confundir con datos de visitantes |
| Web estática pública | Confirmar proveedor, dominio, CDN, DNS, registros IP/UA, finalidades, conservación, ubicación, transferencias, rol jurídico y condiciones contractuales |
| Tema y Playground | localStorage starlight-theme y sessionStorage tgcv.pt43.ref1; documentar finalidad, duración y eliminación; evaluar excepción de consentimiento según uso real |
| Enlaces externos | Navegación voluntaria; verificar destinos y política de referrer; no afirmar ausencia de tratamiento por destino |
| Contacto futuro | Responsable, canal, finalidad, base jurídica, destinatarios, conservación, seguridad, derechos y autorización separada; no activar |
| Demostrador futuro | IndexedDB, importación/exportación local según F4; revisar datos personales introducidos, borrado, límites y posibles transmisiones antes de publicación |

Decisiones pendientes: identidad y contacto del responsable, proveedor/dominio de producción, condiciones de alojamiento, política de logs y transferencias, analítica (no presumir aprobación), tratamiento de solicitudes y aportaciones. Verificar cabeceras, cookies y red sobre despliegue real antes de publicación; no repetir QA general local. No afirmar cumplimiento RGPD/LSSI sin resolver condiciones. Sin cambios web, TRACK, F4 ni main.

## Hallazgo transversal de derechos
Registro de decisiones recuperado: Dirección confirma facultades editoriales sobre producción propia TGCV incluido NEXT2; régimen común condicionado a titularidad y alcance acreditados, terceros y restringidos excluidos, descarga y redistribución de originales específicas. Incorporar a AUDIT-007 sin ampliar alcance.

## Arquitectura conceptual de tratamiento de datos

![Arquitectura conceptual de tratamiento de datos](PT2.6-DATA-PROCESSING-001.svg)

Procesamiento local y alojamiento diferenciados; infraestructura pendiente de confirmar, demostrador y participación futuros. Diagrama conceptual, no acredita flujos efectivos. Privacidad desde diseño, minimización, transparencia, control de usuario y activación separada. No presupone consentimiento ni exención.
