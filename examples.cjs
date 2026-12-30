const {run,labs}=require('./lab.cjs')
let changes={4:{total:30},6:{auto:10},8:{e:100},10:{data:'5,6,6,7'},14:{n:1000},19:{prev:50},20:{stop:0},24:{n:100},27:{left:12},28:{w:10,other:60},29:{d:120},30:{cost:100},31:{b:12},33:{h1:10},34:{h:0.1},35:{month:3},37:{delay:7},41:{k:5},42:{cost:5},45:{success:10},47:{f:10},49:{p2:10}}
let rows=[]
for(let n of Object.keys(labs)){
 for(let args of [{},changes[n],...(n==='30'?[{cost:150}]:n==='14'?[{n:10}]:[])]){
 const r=run(n,args); r.push(labs[n].fields.map(f=>f.id+' = '+f.label).join('\n'));rows.push(r)
 }
}
console.log(JSON.stringify(rows,null,2))
