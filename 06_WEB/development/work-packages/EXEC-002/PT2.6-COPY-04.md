# PT2.6-COPY-04 · Cookies y almacenamiento / Cookies and storage
2026-12-19 · v0.1 · Candidato editorial interno. DEC-04/05, AUDIT-001/003/005/008/009, COPY-03. No publicar hasta completar auditoría dinámica, despliegue y evaluación jurídica.

## ES
# Cookies y almacenamiento
### Información en tu navegador
TGCV utiliza tecnologías de almacenamiento en el navegador para facilitar determinadas funciones y conservar preferencias. Las cookies, el almacenamiento local (localStorage) y el almacenamiento de sesión (sessionStorage) son tecnologías diferentes. El almacenamiento en el dispositivo no implica necesariamente el envío de información a un servidor.
### Tecnologías utilizadas
| Tecnología | Finalidad | Duración |
|---|---|---|
| localStorage: starlight-theme | Recordar la preferencia de tema visual | Sin caducidad programada; hasta su eliminación o modificación |
| sessionStorage: tgcv.pt43.ref1 | Mantener parámetros del Playground al cambiar de idioma | Diseñado para eliminarse tras recuperarlos; en otro caso sujeto al ciclo de la sesión del navegador |
| IndexedDB | Conservar casos del Demostrador Integrado | Hasta borrado mediante sus controles o eliminación de datos del sitio; sujeto a disponibilidad de almacenamiento [PENDIENTE: verificar implementación final] |
La auditoría local preliminar no detectó cookies en las 18 rutas examinadas. [PENDIENTE: confirmar inventario completo en producción, interacciones, buscador, alojamiento y servicios externos; sustituir esta nota por resultado definitivo].
### Seguimiento y servicios externos
TGCV no contempla seguimiento publicitario ni analítica de visitantes por defecto. Los enlaces a otras webs pueden llevar a servicios que utilicen sus propias tecnologías y políticas. [PENDIENTE: verificar solicitudes y almacenamiento reales del despliegue].
### Control de la información
Puedes gestionar o eliminar cookies y datos de sitios desde la configuración de tu navegador. Al eliminar datos locales pueden perderse preferencias o estados de exploración. El bloqueo de determinadas tecnologías puede afectar a las funciones que dependen de ellas.
### Demostrador Integrado TGCV
El Demostrador Integrado TGCV utiliza IndexedDB para conservar casos localmente en tu navegador. Puedes importar, exportar y borrar casos mediante sus controles. Los datos locales pueden perderse si eliminas los datos del sitio o el navegador libera almacenamiento. [PENDIENTE: confirmar categorías, duración y controles efectivos en la implementación final].
### Consentimiento y cambios
Las tecnologías se evaluarán según su finalidad y normativa aplicable. Cuando sea necesario consentimiento, se solicitará antes de activar la tecnología correspondiente y se facilitará su retirada. [PENDIENTE: evaluación individual de excepciones, consentimiento y controles necesarios; no presumir exención ni decidir banner por defecto].
Consulta Privacidad para conocer el tratamiento de datos personales. Fecha y versión: [PENDIENTE].

## EN
# Cookies and storage
### Information in your browser
TGCV uses browser storage technologies to support certain functions and retain preferences. Cookies, local storage (localStorage) and session storage (sessionStorage) are different technologies. Storage on your device does not necessarily involve sending information to a server.
### Technologies used
| Technology | Purpose | Duration |
|---|---|---|
| localStorage: starlight-theme | Remember visual theme preference | No programmed expiry; until removed or changed |
| sessionStorage: tgcv.pt43.ref1 | Preserve Playground parameters when switching language | Designed to be removed after retrieval; otherwise subject to the browser session lifecycle |
| IndexedDB | Retain Integrated Demonstrator cases | Until deletion using its controls or clearing site data; subject to storage availability [PENDING: verify final implementation] |
The preliminary local audit detected no cookies on the 18 routes examined. [PENDING: confirm full inventory in production, interactions, search, hosting and external services; replace this note with definitive findings].
### Tracking and external services
TGCV does not envisage advertising tracking or visitor analytics by default. Links to other websites may lead to services using their own technologies and policies. [PENDING: verify actual deployment requests and storage].
### Control of information
You can manage or delete cookies and site data through your browser settings. Clearing local data may remove preferences or exploration states. Blocking certain technologies may affect functions that depend on them.
### Integrated TGCV Demonstrator
The Integrated TGCV Demonstrator uses IndexedDB to retain cases locally in your browser. You can import, export and delete cases using its controls. Local data may be lost if you clear site data or the browser frees storage. [PENDING: confirm actual categories, duration and controls in the final implementation].
### Consent and changes
Technologies will be assessed according to their purpose and applicable law. Where consent is required, it will be requested before activating the relevant technology and withdrawal will be facilitated. [PENDING: individual assessment of exemptions, consent and necessary controls; do not presume exemption or decide on a banner by default].
See Privacy for information on personal data processing. Date and version: [PENDING].

## Matriz interna de control
| Tecnología/servicio | Estado | Validación pendiente |
|---|---|---|
| Cookies | No detectadas en resumen QA local 18 rutas | JSON, interacciones, producción, Set-Cookie |
| localStorage starlight-theme | Identificado estáticamente | Comportamiento real y evaluación consentimiento |
| sessionStorage tgcv.pt43.ref1 | Identificado estáticamente | Transferencia ES/EN y eliminación |
| Pagefind | Buscador local previsto | Red y almacenamiento durante búsqueda |
| IndexedDB | F4 futuro | Inventario y controles antes de activación |
| Analítica/publicidad | No prevista por defecto | Verificar ausencia en producción |
| Hosting/CDN | Pendiente | Cookies, logs, servicios y condiciones |
## Presentación
Documento sobrio, índice accesible, tabla de tecnologías ES/EN con adaptación móvil, enlaces a Privacidad y Aviso legal. Sin Hero ni iconos nuevos. No publicar marcadores. Revisar normativa aplicable, incluyendo LSSI/RGPD si corresponde, con asesoramiento jurídico. Contacto inactivo. Sin cambios web, TRACK, F4 ni main.

## Correctivo transversal de Dirección · 2026-12-19
La salida a producción de TGCV Web requiere el Demostrador Integrado TGCV implementado y operativo. El corpus público ES/EN se redacta en presente desde esa versión objetivo; no describirlo como experiencia futura. Las afirmaciones de funcionamiento, licencias y privacidad quedan condicionadas a la verificación de F4 y del despliegue final. Los estados históricos y controles internos mantienen el estado real de desarrollo. Aplicar también a Blueprint, Copy, Experience, guía y demás contenidos públicos durante reconciliación. No autoriza publicación ni activa contacto.

## Aprobación de Dirección · 2026-12-19
Aprobado COPY-04 ES/EN, tabla, matriz, presentación y correctivo de producción con Demostrador operativo. Reservas de validación y revisión jurídica vigentes. Sin publicación.

## Ajuste de reconciliación COPY-05 · 2026-12-19
Ajuste editorial propuesto para aceptación final COPY-05, sin ampliar derechos ni afirmar validación de producción.
