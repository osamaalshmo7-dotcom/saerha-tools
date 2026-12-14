(function(root){'use strict';
const M=typeof module==='object'?require('./money.js'):InvoiceMoney;
function calc(key,cur,raw){
if(!Object.hasOwn(M.scales,cur))return null;
const d=M.scales[cur], m=i=>M.parse(raw[i],d), n=i=>M.parse(raw[i],3), p=i=>M.parse(raw[i],2);
let a=m(0),b=m(1);const ceil=(x,y)=>(x+y-1n)/y;
switch(key){
case 'commission': return M.gross(raw[0],raw[1],cur);
case 'monthly-expenses': {const c=m(2);return a===null||b===null||c===null?null:a+b+c;}
case 'net': return a===null||b===null?null:a-b;
case 'margin': return a===null||b===null||a===0n?null:(a-b)*10000n/a;
case 'discount':b=p(1);return a===null||b===null||b>10000n?null:(a*(10000n-b)+5000n)/10000n;
case 'project': {const h=n(1),c=m(2);return a===null||h===null||c===null?null:(a*h+500n)/1000n+c;}
case 'hourly':{const h=n(1);return a===null||h===null||h===0n?null:ceil(a*1000n,h);}
case 'break-even':{const cost=m(2);return a===null||b===null||cost===null||b<=cost?null:ceil(a,b-cost);}
default:return null;
}}
if(typeof module==='object'){module.exports=calc;return;}
document.querySelectorAll('[data-calc]').forEach(form=>{
const output=form.querySelector('output');
const run=()=>{const cur=form.elements.currency.value,k=form.dataset.calc, values=Array.from(form.querySelectorAll('input')).map(x=>x.value.trim()); if(values.some(x=>!x)){output.textContent='—';return;}
const value=calc(k,cur,values); output.textContent=value===null?form.dataset.invalid:k==='margin'?M.format(value,2)+'%':k==='break-even'?M.format(value,0):M.format(value,M.scales[cur])+' '+cur;};
form.addEventListener('submit', e=>{e.preventDefault();run();});form.addEventListener('input',run);
});
})(globalThis);
