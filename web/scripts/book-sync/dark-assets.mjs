// BE07: restricted substitution of explicit SVG paint attributes only.
const palette=new Map(Object.entries({'WHITE':'#171B20','#FFF':'#171B20','#FFFFFF':'#171B20','#242B31':'#E6E9EC','#52616B':'#AAB8C0','#176B78':'#83C9D0','#9C542F':'#E6AD89','#EDF6F7':'#20363B','#FAF1EA':'#3D2C24'}));
export function darkAsset(bytes){
 const source=bytes.toString('utf8');
 if(!/<svg\b/i.test(source))throw new Error('Expected SVG');
 return Buffer.from(source.replace(/\b(fill|stroke)="(white|#[0-9a-f]{6}|#[0-9a-f]{3})"/gi,(all,attr,color)=>palette.has(color.toUpperCase())?attr+'="'+palette.get(color.toUpperCase())+'"':all));
}
