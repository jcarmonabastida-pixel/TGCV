import catalog from './moi-public-catalog.json';
import {selectionUrl,validSelection,type Selection} from './moi-query.mjs';

// Only the MOI's two page pairs call this function. No global language behaviour changes.
export function syncMoiLanguageLinks(selection:Selection){
 const safe=validSelection(catalog,selection);
 for(const anchor of document.querySelectorAll<HTMLAnchorElement>('.header__languages a[hreflang]')){
  const url=selectionUrl(anchor.href,safe);
  anchor.setAttribute('href',url.pathname+url.search+url.hash);
 }
}
export function pushMoiSelection(selection:Selection){
 const url=selectionUrl(location.href,selection);
 if(url.href!==location.href)history.pushState(null,'',url);
}
