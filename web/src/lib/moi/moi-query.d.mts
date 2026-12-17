type Catalog = typeof import('./moi-catalog.json');
export type Selection = { need?: string; area?: string; op?: string };
export type QueryOptions = Pick<Selection, 'need' | 'area'> & { locale?: 'es' | 'en' };
export type Context = Catalog['matches'][number] & { characterization: Catalog['characterizations'][number] | null };
export type QueryResult = { id: string; title: string; opportunity: Catalog['opportunities'][number]; contexts: Context[] };
export function query(catalog: Catalog, options?: QueryOptions): QueryResult[];
export function readSelection(params: URLSearchParams): Selection;
export function writeSelection(selection: Selection): string;
