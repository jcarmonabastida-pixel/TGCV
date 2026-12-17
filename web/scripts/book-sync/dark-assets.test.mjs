import test from 'node:test';
import assert from 'node:assert/strict';
import { darkAsset } from './dark-assets.mjs';
test('only approved explicit paint attributes change',()=>{
 const original='<svg><path fill="#FFFFFF" stroke="#176B78" d="M0 0"/><text>#FFFFFF</text><path fill="#123456"/></svg>';
 assert.equal(darkAsset(Buffer.from(original)).toString(),'<svg><path fill="#171B20" stroke="#83C9D0" d="M0 0"/><text>#FFFFFF</text><path fill="#123456"/></svg>');
 assert.throws(()=>darkAsset(Buffer.from('not SVG')));
});
