(function(root,factory){
const api=factory();
if(typeof module==='object'&&module.exports)module.exports=api;else root.InvoiceMoney=api;
})(globalThis,function(){
'use strict';
const scales=Object.freeze({IQD:3,USD:2,EUR:2,GBP:2,SAR:2,AED:2,KWD:3,JOD:3,EGP:2,JPY:0});
function normalize(s){return String(s).trim().replace(/[٠-٩۰-۹]/g,c=>String(c.codePointAt(0)-(c.codePointAt(0)>=0x6f0?0x6f0:0x660))).replace(/٫/g,'.');}
function parse(s,d){if(!Number.isInteger(d)||d<0||d>3)throw new RangeError('scale');const m=/^(\d{1,12})(?:\.(\d+))?$/.exec(normalize(s));if(!m||(m[2]||'').length>d)return null;return BigInt(m[1])*10n**BigInt(d)+BigInt((m[2]||'').padEnd(d,'0')||'0');}
function line(q,u,cur){if(!Object.prototype.hasOwnProperty.call(scales,cur))return null;const qty=parse(q,3),unit=parse(u,scales[cur]);if(qty===null||qty===0n||unit===null)return null;return (qty*unit+500n)/1000n;}
function gross(net,fee,cur){
if(!Object.prototype.hasOwnProperty.call(scales,cur))return null;
const desired=parse(net,scales[cur]), rate=parse(fee,2);
if(desired===null||rate===null||rate>=10000n)return null;
const divisor=10000n-rate;return (desired*10000n+divisor-1n)/divisor;
}
function format(n,d){if(n<0n)return "-"+format(-n,d);const s=n.toString().padStart(d+1,'0');const whole=(d?s.slice(0,-d):s).replace(/\B(?=(\d{3})+(?!\d))/g,',');return d?whole+'.'+s.slice(-d):whole;}
return Object.freeze({scales,normalize,parse,line,gross,format});
});
