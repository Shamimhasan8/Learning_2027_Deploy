/* Original numerical models. All scenarios are illustrative, not measured user data. */
(function(root){
"use strict";
const ok=n=>Number.isFinite(n),sum=x=>x.reduce((a,b)=>a+b,0),clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),divide=(a,b)=>b===0?null:a/b;
const mean=x=>x.length?sum(x)/x.length:null;
function stats(v){if(!v.length||v.some(x=>!ok(x)))return null;const a=[...v].sort((x,y)=>x-y),n=a.length,m=mean(a),variance=sum(a.map(x=>(x-m)**2))/n,median=n%2?a[(n-1)/2]:(a[n/2-1]+a[n/2])/2;return{n,mean:m,median,range:a[n-1]-a[0],variance,sampleVariance:n>1?variance*n/(n-1):null,sorted:a}}
function breakEven(f,m,a,n){const d=m-a,t=d>0?f/d:(f===0&&d<0?0:null);return{tie:t,allTie:d===0&&f===0,first:d>0?Math.floor(f/d)+1:null,manual:m*n,auto:f+a*n,saved:(m-a)*n-f}}
function bayes(prev,sens,fpr,N=100){const tp=N*prev*sens,fn=N*prev*(1-sens),fp=N*(1-prev)*fpr,tn=N*(1-prev)*(1-fpr);return{tp,fn,fp,tn,precision:divide(tp,tp+fp),recall:divide(tp,tp+fn),specificity:divide(tn,tn+fp),accuracy:divide(tp+tn,N)}}
function wilson(k,n,z=1.95996398454){if(!Number.isInteger(n)||n<=0||k<0||k>n||!Number.isInteger(k))return null;const p=k/n,d=1+z*z/n,c=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [Math.max(0,c-h),Math.min(1,c+h)]}
function rand(seed){let z=Number(seed)>>>0;return()=>{z=(Math.imul(z,1664525)+1013904223)>>>0;return z/4294967296}}
function bernoulli(p,n,seed){let r=rand(seed),k=0,trace=[];for(let i=1;i<=n;i++){if(r()<p)k++;if(i===1||i===n||i%Math.max(1,Math.ceil(n/100))===0)trace.push([i,k/i])}return{k,trace,rate:k/n}}
function samples(p,n,runs,seed){let rng=rand(seed),values=[],covered=0;for(let i=0;i<runs;i++){let k=0;for(let j=0;j<n;j++)if(rng()<p)k++;values.push(k/n);const ci=wilson(k,n);if(ci&&ci[0]<=p&&ci[1]>=p)covered++}return {values,coverage:covered/runs}}
function norm(v){return Math.hypot(...v)}
function dot(a,b){if(a.length!==b.length)return null;return sum(a.map((v,i)=>v*b[i]))}
function weights(v){const t=sum(v);return t>0?v.map(x=>x/t):null}
function brier(rows){const v=rows.filter(r=>[0,1].includes(r.o)&&ok(r.p)&&r.p>=0&&r.p<=1);return v.length?mean(v.map(r=>(r.p-r.o)**2)):null}
function balance(cap,arrival,start=0,steps=8){let a=start;const out=[[0,a]];for(let i=1;i<=steps;i++){a=Math.max(0,a+arrival-cap);out.push([i,a])}return out}
function profit(price,cost,fixed,n){let c=price-cost;return{margin:c,profit:c*n-fixed,tie:c>0?fixed/c:(fixed===0&&c<0?0:null),allTie:c===0&&fixed===0,first:c>0?Math.floor(fixed/c)+1:null}}
function cash(open,receipts,payments){let b=open;return receipts.map((r,i)=>b+=r-(payments[i]||0))}
function expected(p,v,c){return p*v-c}
function evRows(p,v,c,b){return{A:expected(p,v,c),B:b,tie:v>0?(b+c)/v:null}}
const api={sum,mean,stats,breakEven,bayes,wilson,rand,bernoulli,samples,norm,dot,weights,brier,balance,profit,cash,expected,evRows,divide,clamp};
if(typeof module!=="undefined"&&module.exports)module.exports=api;else root.MathModel=api;
})(typeof window!=="undefined"?window:globalThis);
