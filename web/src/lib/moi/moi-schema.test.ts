import {it,expect} from 'vitest';
import schema from './moi-schema.json';
import catalog from './moi-catalog.json';
import {validate} from './moi-schema.mjs';
it('validates catalog',()=>expect(validate(schema,catalog)).toEqual([]));
it('rejects missing data',()=>expect(validate(schema,{}).length).toBeGreaterThan(0));

