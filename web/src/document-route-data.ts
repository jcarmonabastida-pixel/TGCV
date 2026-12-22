import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { scopeDocumentNavigation } from './lib/document-space.mjs';

export const onRequest = defineRouteMiddleware((context) => {
  scopeDocumentNavigation(context.locals.starlightRoute, context.url.pathname);
});
