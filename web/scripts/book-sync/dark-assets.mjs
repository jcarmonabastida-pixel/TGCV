// BE07 / PT2.4-COR-003: explicit corpus palette, no geometry or text changes.
export const palette=new Map(Object.entries({
 'WHITE':'#171B20','#FFF':'#171B20','#FFFFFF':'#171B20',
 '#242B31':'#E6E9EC','#52616B':'#AAB8C0','#667078':'#B8C0C6',
 '#176B78':'#83C9D0','#9C542F':'#E6AD89',
 '#EDF6F7':'#20363B','#EAF4F5':'#22383D','#E4F0EF':'#263D40','#E1EFEF':'#294044',
 '#BBD5D8':'#36565C','#BDDDE0':'#3A5D63',
 '#FAF1EA':'#3D2C24','#FAF1EB':'#3E2D25','#F3E5DC':'#49362C','#F5E9E1':'#453229',
 '#F4F6F7':'#252B31','#F5F7F8':'#23292F','#F7F7F4':'#242827','#E9ECE9':'#343C39','#EEEEEE':'#34383D',
 '#C8CECE':'#79898B','#CCD9DC':'#718A90','#D0D5D5':'#829092'
}));
export function darkAsset(bytes){
 const source=bytes.toString('utf8');
 if(!/<svg\b/i.test(source))throw new Error('Expected SVG');
 return Buffer.from(source.replace(/\b(fill|stroke)\s*=\s*(["'])(white|#[0-9a-f]{6}|#[0-9a-f]{3})\2/gi,(all,attr,q,color)=>palette.has(color.toUpperCase())?attr+'='+q+palette.get(color.toUpperCase())+q:all));
}
