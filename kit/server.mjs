import http from 'node:http'
import fs from 'node:fs'
import {gzipSync} from 'node:zlib'
import {extname,resolve,sep} from 'node:path'
export const dir=process.env.QA_OUT+'/'
export const base='http://127.0.0.1:4391'
let control=false
export function setControl(v){control=v}
export const server=http.createServer((req,res)=>{
 let path=new URL(req.url,base).pathname
 if(path.endsWith('/'))path+='index.html'
 try{
 const root=fs.realpathSync(control?process.env.QA_CONTROL:'dist')
 const file=fs.realpathSync(resolve(root,'.'+path))
 if(!file.startsWith(root+sep)||!fs.statSync(file).isFile())throw Error()
 const buf=gzipSync(fs.readFileSync(file))
 res.writeHead(200,{'Content-Type':({'.js':'text/javascript','.css':'text/css','.html':'text/html','.woff2':'font/woff2','.svg':'image/svg+xml','.png':'image/png'})[extname(file)]||'application/octet-stream','Content-Encoding':'gzip','Content-Length':buf.length,'Cache-Control':'no-store'})
 res.end(buf)
 }catch{res.writeHead(404);res.end()}
}).listen(4391,'127.0.0.1')
