const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),root=path.join(__dirname,".."),M=require("../labs/math.js");
const near=(a,b,t=1e-8)=>assert(Math.abs(a-b)<t,a+" ≠ "+b);
near(M.breakEven(60,10,2,8).tie,7.5);assert.equal(M.breakEven(60,10,2,8).first,8);assert.equal(M.breakEven(60,10,2,7).saved,-4);assert.equal(M.breakEven(60,10,2,8).saved,4);assert.equal(M.breakEven(80,10,2,11).first,11);assert.equal(M.breakEven(30,5,5,10).first,null);assert(M.breakEven(0,5,5,10).allTie);assert.equal(M.breakEven(0,5,6,10).tie,0);
let s=M.stats([5,6,6,7,36]);assert.equal(s.mean,12);assert.equal(s.median,6);assert.equal(s.range,31);assert.equal(M.stats([5,6,6,7]).mean,6);near(M.stats([1,2,3]).variance,2/3);near(M.stats([1,2,3]).sampleVariance,1);assert.equal(M.stats([1]).sampleVariance,null);assert.equal(M.stats([]),null);
let b=M.bayes(.1,.8,.1);near(b.tp,8);near(b.fn,2);near(b.fp,9);near(b.tn,81);near(b.precision,8/17);near(b.accuracy,.89);near(b.specificity,.9);assert.equal(M.bayes(0,.8,0).precision,null);assert.equal(M.bayes(0,.8,.1).recall,null);assert.equal(M.bayes(1,.8,.1).specificity,null);
let ci=M.wilson(4,5);near(ci[0],.37553463,1e-5);near(ci[1],.96377589,1e-5);assert.equal(M.wilson(0,0),null);assert(M.wilson(0,5)[0]<1e-12);assert(M.wilson(5,5)[1]>1-1e-12);
assert.equal(M.bernoulli(0,100,42).k,0);assert.equal(M.bernoulli(1,100,42).k,100);assert.deepEqual(M.bernoulli(.5,100,42),M.bernoulli(.5,100,42));assert(M.samples(.8,5,100,42).coverage>=0&&M.samples(.8,5,100,42).coverage<=1);
assert.equal(M.norm([3,4]),5);assert.equal(M.dot([1,2],[3,4]),11);assert.equal(M.dot([1],[1,2]),null);assert.deepEqual(M.weights([50,30,20]),[.5,.3,.2]);assert.equal(M.weights([0,0]),null);near(M.dot([.5,.3,.2],[5,3,4]),4.2);
near(M.brier([{p:.8,o:1},{p:.7,o:0}]),.265);assert.equal(M.brier([{p:1,o:0}]),1);assert.equal(M.brier([{p:1,o:1}]),0);assert.equal(M.brier([{p:.8,o:null}]),null);near(M.expected(.3,20,0),6);near(M.evRows(.3,20,2,5).tie,.35);
assert.equal(M.profit(100,35,1300,20).profit,0);assert.equal(M.profit(100,35,1300,20).first,21);assert(M.profit(100,110,1300,20).profit<0);assert(M.profit(0,0,0,20).allTie);assert.deepEqual(M.cash(500,[300,0],[650,200]),[150,-50]);assert.equal(M.balance(5,12,0,8).at(-1)[1],56);
global.window={MathModel:M};require("../labs/labs.js");require("../labs/diagrams.js");const L=window.LAB;assert.equal(Object.keys(L.configs).length,22);
let labRuns=0;
for(const [id,c] of Object.entries(L.configs)){
 const values=Object.fromEntries(c.fields.map(f=>[f.id,f.val]));
 const variants=[values,...c.fields.flatMap(f=>f.text?[{...values,[f.id]:"1"},{...values,[f.id]:"−2,abc"}]:[{...values,[f.id]:f.min},{...values,[f.id]:f.max}])];
 for(const v of variants){let r=c.run(v);assert(r.html&&r.summary,id);assert(!/NaN|Infinity/.test(r.html),id+" invalid display");labRuns++}
}
for(const f of Object.values(window.DIAGRAMS)){const [svg,caption]=f();assert(svg.startsWith("<svg")&&svg.endsWith("</svg>")&&caption)}
console.log("PASS "+labRuns+" lab cases, 11 schematics.");
