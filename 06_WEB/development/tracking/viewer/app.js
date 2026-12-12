'use strict'
const $ = s => document.querySelector(s)
const nav = [...document.querySelectorAll('nav button')]
const form = $('form')
const repo = 'jcarmonabastida-pixel/TGCV'
const folder = '06_WEB/development/tracking/'
const path = folder+'TRACK-VIEW.json'
const xlsx = 'TGCV-WEB-TRACK-001.xlsx'
const api = 'https://api.github.com/repos/'+repo+'/commits?sha=strategy%2Ftgcv-web-master&per_page=1&path='+encodeURIComponent(path)
const raw = (sha,name) => 'https://raw.githubusercontent.com/'+repo+'/'+sha+'/'+folder+name
const unique = a => [...new Set(a)]
const hash = async bytes => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),b=>b.toString(16).padStart(2,'0')).join('')
const digest = value => hash(new TextEncoder().encode(JSON.stringify(value)))
function assert(ok){if(!ok) throw Error('Datos inválidos')}
let current,tab=0
async function validate({sha,data}){
  assert(/^[a-f0-9]{40}$/.test(sha) && data.version===1)
  const {catalogo,estados,eventos,sha256}=data
  assert(Object.keys(data).sort().join()==='catalogo,estados,eventos,generado,sha256,version')
  assert(Object.keys(sha256).length===3)
  assert(await digest([catalogo,estados])==='9598877a08ad5deb118c5904d81f6ad7d8dbbbfe16c1f695d0cbc060c790b67f')
  assert(eventos.length<=200 && await digest(eventos.slice(0,15))==='d8e2d77847f5306140d87edfc962724acf308b9dc70bf939498c999cdaa660fd')
  for(const name of [xlsx,'WP-HISTORY.csv','WP-STATUS.csv']) assert(/^[a-f0-9]{64}$/.test(sha256[name]))
  const rows=catalogo.map(w=>({...w,estado:estados[0]}))
  eventos.forEach((e,i)=>{
    const targets=rows.filter(w=>i===0?w.wp.startsWith('PT0.'):w.wp===e.wp)
    if(i>=15){
      const w=targets[0]
      assert(w && e.anterior===w.estado && estados.includes(e.estado) && e.resumen==='')
      assert(/^\d{4}-\d\d-\d\d$/.test(e.fecha) && new Date(e.fecha).toISOString().startsWith(e.fecha) && e.fecha>=(w.fecha||'2026-12-12'))
      assert(['','Global','Sí','Con reservas','Registrada'].includes(e.aceptacion) && !!e.aceptacion===(e.estado===estados[5]))
      assert(['','F0','Revisión','WP','Sin detalle público'].includes(e.cierre) && (!e.cierre||e.aceptacion))
      assert(['','Pendiente de autorización','Documental integrada','Integrada','No integrada','Sin detalle público'].includes(e.integracion))
      assert(['accion','pendiente','bloqueo'].every(k=>typeof e[k]==='boolean') && Object.keys(e).join()===Object.keys(eventos[0]).join())
    }
    for(const w of targets){
      w.fechaAceptacion=e.aceptacion?w.fechaAceptacion||e.fecha:''
      Object.assign(w,e,{wp:w.wp})
    }
  })
  assert(data.generado===eventos.map(e=>e.fecha).sort().at(-1))
  return rows
}
function add(parent,tag,text='',cls=''){
  const node=document.createElement(tag)
  node.className=cls
  node.textContent=text
  parent.append(node)
  return node
}
const pct=n=>n.toLocaleString('es-ES',{style:'percent',maximumFractionDigits:1})
function chart(parent,title,series){
  const card=add(parent,'article')
  add(card,'h2',title)
  for(const [name,value,label] of series){
    const row=add(card,'div','','row')
    add(row,'span',name)
    const svg=document.createElementNS('http://www.w3.org/2000/svg','svg')
    svg.setAttribute('aria-hidden','true')
    const bar=document.createElementNS(svg.namespaceURI,'rect')
    bar.setAttribute('width',value*100+'%')
    bar.setAttribute('height','12')
    svg.append(bar)
    row.append(svg)
    add(row,'span',label)
  }
}
function dashboard(out,rows,states){
  const counts=states.map(s=>rows.filter(w=>w.estado===s).length)
  const grid=add(out,'div','','grid')
  const labels=['WP','Aceptados','Aceptación por recuento',...states.slice(2,5),...states.slice(0,2),states[6]]
  ;[46,counts[5],pct(counts[5]/46),...counts.slice(2,5),...counts.slice(0,2),counts[6]].forEach((v,i)=>add(add(grid,'article',labels[i]),'b',v))
  const charts=add(out,'div','','charts')
  chart(charts,'Aceptación por fase',unique(rows.map(w=>w.fase)).map(f=>{
    const group=rows.filter(w=>w.fase===f)
    const n=group.filter(w=>w.aceptacion).length
    return [f,n/group.length,n+'/'+group.length+' · '+pct(n/group.length)]
  }))
  chart(charts,'Distribución por estado',states.map((s,i)=>[s,counts[i]/46,counts[i]]))
  add(out,'small','Cada WP cuenta una vez. Se excluyen cinco subtareas. La categoría «Aceptado y cerrado» mide aceptación por recuento. Consulta el alcance del cierre y la integración en cada ficha. No se pondera por esfuerzo.')
  add(out,'h2','Activos o con asuntos pendientes')
  rows.filter(w=>![states[0],states[5]].includes(w.estado)||w.bloqueo||w.pendiente).forEach(w=>card(out,w,w.wp))
}
const fields={fase:'Fase',linea:'Línea',responsable:'Responsable',dependencias:'Dependencias',fecha:'Registro',anterior:'Estado anterior',aceptacion:'Aceptación',fechaAceptacion:'Fecha de aceptación',cierre:'Alcance del cierre',integracion:'Integración',accion:'Actuación registrada',bloqueo:'Bloqueo o desviación',pendiente:'Decisión pendiente',inicioPrevisto:'Inicio previsto',finPrevisto:'Fin previsto',inicioReal:'Inicio real',finReal:'Fin real',humanoBase:'Horas humanas base',humanoReal:'Horas humanas reales',agenteBase:'Horas agente base',agenteReal:'Horas agente reales'}
function card(out,w,id){
  const d=add(out,'details')
  d.id='item-'+id
  const s=add(d,'summary')
  add(s,'span',(tab===2?(w.fecha||'Sin fecha')+' · ':'')+w.wp+'　'+w.estado)
  s.append(w.nombre||w.resumen)
  const list=add(d,'dl')
  for(const [k,label] of Object.entries(fields)){
    if(!(k in w)) continue
    add(list,'dt',label)
    add(list,'dd',w[k]===true?'Sí':w[k]||'')
  }
}
const memory=[{}, {}, {}]
function render(keep=false){
  if(!current)return
  const {rows,data}=current
  const out=$('#content')
  const focus=document.activeElement.closest('details')?.id
  const y=scrollY
  const open=[...out.querySelectorAll('details[open]')].map(d=>d.id)
  out.replaceChildren()
  form.hidden=!tab
  nav.forEach((b,i)=>b.setAttribute('aria-pressed',i===tab))
  $('#count').textContent=''
  if(!tab) dashboard(out,rows,data.estados)
  else{
    const [q,f,s,o,sort,line]=Array.from(form.elements,e=>e.value)
    const items=(tab===1?rows:data.eventos).map((w,i)=>({w,i,wp:rows.find(r=>r.wp===w.wp)}))
      .filter(({w,wp})=>(!f||wp?.fase===f)&&(!s||w.estado===s)&&(!o||wp?.responsable===o)&&Object.values(w).join(' ').toLowerCase().includes(q.trim().toLowerCase()))
      .filter(({w,wp})=>{
        if(line && wp?.linea!==line)return false
        const integration=$('#integracion').value
        if(integration && (w.integracion||'empty')!==integration)return false
        return ['aceptacion','cierre','bloqueo','pendiente'].every(key=>{
          const choice=$('#'+key).value
          return !choice || Boolean(w[key])===(choice==='yes')
        })
      })
    const key={WP:'wp',Estado:'estado','Fecha descendente':'fecha',Nombre:'nombre'}[sort]
    if(key)items.sort((a,b)=>(a.w[key]||a.wp?.[key]||'').localeCompare(b.w[key]||b.wp?.[key]||'','es',{numeric:true})*(key==='fecha'?-1:1))
    $('#count').textContent=items.length+' resultados'
    items.forEach(({w,i})=>card(out,w,i))
  }
  if(keep){
    open.forEach(id=>{const el=document.getElementById(id);if(el)el.open=true})
    if(focus)(document.getElementById(focus)?.firstChild||nav[tab]).focus({preventScroll:true})
    scrollTo(0,y)
  }
}
nav.forEach((b,i)=>b.onclick=()=>{
  memory[tab]=Array.from(form.elements,e=>e.value)
  tab=i
  Array.from(form.elements).forEach((e,k)=>{if(e.tagName!=='BUTTON')e.value=memory[i][k]??(k===4?'Original':'')})
  render()
})
form.oninput=()=>render()
form.onreset=()=>setTimeout(()=>render())
form.onsubmit=e=>e.preventDefault()
const cache='tgcv-track-v1'
const time=t=>new Date(t).toLocaleTimeString('es-ES')
async function adopt(snapshot){
  if(!snapshot)return
  const rows=await validate(snapshot)
  if(current?.sha===snapshot.sha)return
  if(current){
    const old=current.data.eventos
    assert(JSON.stringify(snapshot.data.eventos.slice(0,old.length))===JSON.stringify(old))
  }else{
    for(const [id,values] of [['line',rows.map(w=>w.linea)],['phase',rows.map(w=>w.fase)],['state',snapshot.data.estados],['owner',rows.map(w=>w.responsable)]]){
      const select=$('#'+id)
      select.add(new Option('Todos',''))
      unique(values).forEach(v=>select.add(new Option(v,v)))
    }
  }
  current={...snapshot,rows}
  $('#meta').textContent='Datos del '+snapshot.data.generado+' · Revisión '
  const link=document.createElement('a')
  link.textContent=snapshot.sha
  link.href='https://github.com/'+repo+'/commit/'+snapshot.sha
  link.target='_blank'
  link.rel='noopener noreferrer'
  $('#meta').append(link)
  $('#excel').disabled=false
  render(true)
}
async function request(url,headers={}){
  return fetch(url,{headers,credentials:'omit',cache:'no-store',redirect:'error',signal:AbortSignal.timeout(15000)})
}
$('#excel').onclick=async()=>{
  const {sha,data}=current
  const msg=$('#message')
  msg.textContent='Verificando…'
  try{
    const r=await request(raw(sha,xlsx))
    assert(r.ok)
    const bytes=await r.arrayBuffer()
    assert(await hash(bytes)===data.sha256[xlsx] && sha===current.sha)
    const a=document.createElement('a')
    a.href=URL.createObjectURL(new Blob([bytes]))
    a.download='TRACK-001-'+sha+'.xlsx'
    a.click()
    setTimeout(()=>URL.revokeObjectURL(a.href),60000)
    msg.textContent='Huella verificada · '+sha.slice(0,8)
  }catch{msg.textContent='Descarga cancelada. Revisa la conexión, la revisión y la huella.'}
}
let timer,local={},busy=false
function read(){
  try{
    const saved=JSON.parse(localStorage.getItem(cache))
    return saved && (!local.checked||saved.checked>=local.checked)?saved:local
  }catch{return local}
}
function display(c){
  $('#sync').textContent=(!navigator.onLine?'Sin conexión':c.error||'Sincronizado')+
    (c.checked?' · Comprobación '+time(c.checked):'')+
    (c.error&&current?' · Última válida':'')
}
async function poll(force){
  if(document.hidden)return
  let c=read()
  try{await adopt(c.snapshot)}catch{c={}}
  if(!navigator.onLine){display(c);return}
  if(c.snapshot && Date.now()<(force?c.minimum:c.next) || !c.snapshot && Date.now()<c.minimum){display(c);return}
  let delay=180000,minimum=60000
  try{
    const r=await request(api,c.etag&&c.snapshot?{'If-None-Match':c.etag}:{})
    if(r.status===403||r.status===429||r.headers.get('x-ratelimit-remaining')==='0'){
      minimum=Math.max(180000,Number(r.headers.get('retry-after'))*1000,
        Number(r.headers.get('x-ratelimit-reset'))*1000-Date.now()+2000)||3600000
      if(!r.ok && r.status!==304 && minimum===180000)minimum=3600000
    }
    if(r.status!==304){
      assert(r.ok)
      const sha=(await r.json())[0].sha
      assert(/^[a-f0-9]{40}$/.test(sha))
      if(sha!==current?.sha){
        const res=await request(raw(sha,'TRACK-VIEW.json'))
        assert(res.ok)
        const snapshot={sha,data:await res.json()}
        await adopt(snapshot)
        c.snapshot=snapshot
      }else c.snapshot={sha,data:current.data}
      c.etag=r.headers.get('etag')
    }else assert(current)
    c.error=minimum>60000?'Pausa por cuota':''
    c.fail=0
  }catch{
    c.fail=(c.fail||0)+1
    minimum=Math.max(minimum,Math.min(3600000,90000*2**c.fail))
    c.etag=null
    c.error=minimum>=3600000?'Pausa prolongada · revisar cuota':'Error de sincronización'
  }
  c.checked=Date.now()
  c.minimum=c.checked+minimum
  c.next=c.checked+Math.max(delay,minimum)
  local=c
  try{localStorage.setItem(cache,JSON.stringify(c))}catch{}
  display(c)
}
async function tick(force=false){
  if(busy)return
  busy=true
  clearTimeout(timer)
  try{
    if(navigator.locks)await navigator.locks.request(cache,()=>poll(force))
    else await poll(force)
  }finally{
    busy=false
    if(!document.hidden && navigator.onLine)timer=setTimeout(()=>tick(),Math.max(1000,(read().next||0)-Date.now()))
  }
}
$('#refresh').onclick=async()=>{
  const button=$('#refresh')
  button.disabled=true
  try{
    await tick(true)
    const c=read()
    if(navigator.onLine && Date.now()<c.minimum)
      $('#sync').textContent+=' · Próxima consulta permitida a las '+time(c.minimum)
  }finally{button.disabled=false}
}
document.onvisibilitychange=()=>tick(true)
window.ononline=()=>tick(true)
window.onoffline=()=>display(read())
window.onstorage=e=>{if(e.key===cache)tick()}
tick()
