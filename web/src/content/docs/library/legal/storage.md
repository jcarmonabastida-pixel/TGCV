---
title: "Cookies y almacenamiento"
draft: true
---

## Información en tu navegador
TGCV utiliza tecnologías de almacenamiento en el navegador para facilitar determinadas funciones y conservar preferencias. Las cookies, el almacenamiento local (localStorage) y el almacenamiento de sesión (sessionStorage) son tecnologías diferentes. El almacenamiento en el dispositivo no implica necesariamente el envío de información a un servidor.
## Tecnologías utilizadas
<div role="region" aria-label="Tecnologías utilizadas" tabindex="0" style="overflow-x:auto;max-width:100%">
<table tabindex="0" aria-label="Tecnologías utilizadas" style="width:100%;min-width:28rem;text-align:left"><thead><tr><th scope="col">Tecnología</th><th scope="col">Finalidad</th><th scope="col">Duración</th></tr></thead><tbody><tr><td style="overflow-wrap:anywhere">localStorage: starlight-theme</td><td style="overflow-wrap:anywhere">Recordar la preferencia de tema visual</td><td style="overflow-wrap:anywhere">Sin caducidad programada; hasta su eliminación o modificación</td></tr><tr><td style="overflow-wrap:anywhere">sessionStorage: tgcv.pt43.ref1</td><td style="overflow-wrap:anywhere">Mantener parámetros del Playground al cambiar de idioma</td><td style="overflow-wrap:anywhere">Diseñado para eliminarse tras recuperarlos; en otro caso sujeto al ciclo de la sesión del navegador</td></tr><tr><td style="overflow-wrap:anywhere">IndexedDB</td><td style="overflow-wrap:anywhere">Conservar casos del Demostrador Integrado</td><td style="overflow-wrap:anywhere">Hasta borrado mediante sus controles o eliminación de datos del sitio; sujeto a disponibilidad de almacenamiento [PENDIENTE: verificar implementación final]</td></tr></tbody></table>
</div>

La auditoría local preliminar no detectó cookies en las 18 rutas examinadas. [PENDIENTE: confirmar inventario completo en producción, interacciones, buscador, alojamiento y servicios externos; sustituir esta nota por resultado definitivo].
## Seguimiento y servicios externos
TGCV no contempla seguimiento publicitario ni analítica de visitantes por defecto. Los enlaces a otras webs pueden llevar a servicios que utilicen sus propias tecnologías y políticas. [PENDIENTE: verificar solicitudes y almacenamiento reales del despliegue].
## Control de la información
Puedes gestionar o eliminar cookies y datos de sitios desde la configuración de tu navegador. Al eliminar datos locales pueden perderse preferencias o estados de exploración. El bloqueo de determinadas tecnologías puede afectar a las funciones que dependen de ellas.
## Demostrador Integrado TGCV
El Demostrador Integrado TGCV utiliza IndexedDB para conservar casos localmente en tu navegador. Puedes importar, exportar y borrar casos mediante sus controles. Los datos locales pueden perderse si eliminas los datos del sitio o el navegador libera almacenamiento. [PENDIENTE: confirmar categorías, duración y controles efectivos en la implementación final].
## Consentimiento y cambios
Las tecnologías se evaluarán según su finalidad y normativa aplicable. Cuando sea necesario consentimiento, se solicitará antes de activar la tecnología correspondiente y se facilitará su retirada. [PENDIENTE: evaluación individual de excepciones, consentimiento y controles necesarios; no presumir exención ni decidir banner por defecto].
Consulta Privacidad para conocer el tratamiento de datos personales. Fecha y versión: [PENDIENTE].

## Información relacionada

- [Privacidad](/library/legal/privacy/)
