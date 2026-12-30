const assert=require("node:assert/strict")
global.window={MathModel:require('./labs/math.js')}
require('./labs/labs.js')
const labs=window.LAB.configs
function run(n,params={}){
 const c=labs[n];assert(c&&c.fields,"Choose a listed week")
 const v=Object.fromEntries(c.fields.map(f=>[f.id,f.val]))
 for(const [k,x] of Object.entries(params)){
  const f=c.fields.find(f=>f.id===k)
  assert(f&&String(x).trim(),"Unknown or empty input "+k)
  if(f.text){assert(String(x).split(',').every(i=>i.trim()&&Number.isFinite(+i)));v[k]=String(x)}
  else{assert(+x>=f.min&&+x<=f.max&&Math.abs((+x-f.min)/f.step-Math.round((+x-f.min)/f.step))<1e-6,'Check limits and step for '+k);v[k]=+x}
 }
 let r=c.run(v)
 let metrics=[...r.html.matchAll(/<b>(.*?)<\/b><span>(.*?)<\/span>/g)].map(m=>m[2]+' = '+m[1]).join(', ')
 return [Number(n),c.name,Object.entries(v).map(([k,x])=>k+'='+x).join(' '),metrics||r.html.replace(/<svg.*?<\/svg>/gs,'').replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim(),r.summary]
}
if(require.main===module){
 const [n,...args]=process.argv.slice(2)
 if(!n)for(const [i,c] of Object.entries(labs))console.log(i,c.name)
 else{
 let row=run(n,Object.fromEntries(args.map(a=>a.split('='))))
 console.log(row.join('\n'))
 for(let f of labs[n].fields)console.log(f.id,f.label,f.text?'':f.min+' to '+f.max+' by '+f.step)
 }
}
module.exports={run,labs}
