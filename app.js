'use strict';
const en=document.documentElement.lang==='en', tr=(a,b)=>en?b:a;
const M=InvoiceMoney, el=id=>document.getElementById(id), lines=el('lines'), editor=el('editor');
const dateToday=()=>{const now=new Date();return [now.getFullYear(),now.getMonth()+1,now.getDate()].map((n,i)=>i?String(n).padStart(2,'0'):n).join('-');};
function append(desc='',qty='1',unit=''){
if(lines.children.length>=40)return;
const frag=el('line').content.cloneNode(true);
for(const [key,value] of Object.entries({desc,qty,unit}))frag.querySelector('.'+key).value=value;
lines.append(frag);
}
function row(out,values){
const tr=document.createElement('tr');
values.forEach((v,i)=>{const cell=document.createElement(i===0?'th':'td');if(!i)cell.scope='row';
const text=document.createElement('bdi');text.textContent=v;cell.append(text);tr.append(cell);});out.append(tr);
}
function render(){
const cur=el('currency').value,scale=M.scales[cur],out=el('pRows');out.replaceChildren();
let total=0n, invalid=0, filled=0;
el('pKind').textContent=el('kind').selectedOptions[0].text;
for(const key of ['Number','Vendor','Client','Date','Notes']){
const val=el(key.toLowerCase()).value.trim();el('p'+key).textContent=val||(['Vendor','Client'].includes(key)?'—':'');}
for(const n of lines.children){
const desc=n.querySelector('.desc'), qty=n.querySelector('.qty'), unit=n.querySelector('.unit');
desc.setCustomValidity(desc.value.trim()?'':tr('اكتب اسم البند.','Enter an item description.'));
qty.setCustomValidity(M.parse(qty.value,3)>0n?'':tr('الكمية أكبر من صفر وبحد أقصى ٣ منازل عشرية.','Quantity must be greater than zero with up to 3 decimals.'));
unit.setCustomValidity(M.parse(unit.value,scale)===null?tr('اكتب سعراً غير سالب بالدقة المسموحة.','Enter a non-negative price within the allowed precision.'):'');
if(!desc.value.trim()&&!unit.value.trim()){invalid++;continue;}
const net=M.line(qty.value,unit.value,cur);
if(net===null||!desc.value.trim())invalid++;
if(net!==null&&desc.value.trim()){total+=net;filled++;}
row(out,[desc.value.trim()||'—',qty.value||'—',net===null?'—':M.format(M.parse(unit.value,scale),scale),net===null||!desc.value.trim()?'—':M.format(net,scale)]);
}
for(const key of ['vendor','client'])el(key).setCustomValidity(el(key).value.trim()?'':tr('اكتب الاسم.','Enter the name.'));
if(!out.children.length)row(out,[tr('لم تُضف بنوداً بعد','No items yet'),'—','—','—']);
el('pTotal').textContent=filled&&invalid?'—':M.format(total,scale)+' '+cur;
el('precision').textContent=tr('الكمية: حتى ٣ منازل عشرية. دقة سعر الوحدة: '+scale+'. تُقرَّب نتيجة كل بند قبل جمعها.','Quantity: up to 3 decimals. Unit price decimals: '+scale+'. Each line is rounded before summing.');
el('add').disabled=lines.children.length>=40;
el('feeBox').hidden=el('kind').value!=='quote';
const net=el('net').value.trim(),fee=el('fee').value.trim(),gross=M.gross(net,fee,cur);
el('feeResult').textContent=!(net||fee)?'':gross===null?tr('أدخل صافي المبلغ وعمولة من ٠ إلى أقل من ١٠٠٪.','Enter a net amount and a fee from 0% to below 100%.'):tr('السعر المقترح: ','Suggested price: ')+M.format(gross,scale)+' '+cur;
for(const n of lines.querySelectorAll('.del'))n.disabled=lines.children.length===1;
return invalid===0&&filled>0;
}
function clear(){editor.reset();lines.replaceChildren();append();el('date').value=dateToday();el('status').textContent='';render();}
editor.addEventListener('input',()=>{el('status').textContent='';render();});
editor.addEventListener('change',render);
el('add').addEventListener('click',()=>{append();render();lines.lastElementChild.querySelector('.desc').focus();});
lines.addEventListener('click',(e)=>{if(e.target.matches('.del')&&lines.children.length>1){e.target.closest('.line').remove();render();el('add').focus();}});
el('clearAll').addEventListener('click',()=>{if(window.confirm(tr('مسح البيانات من هذه الصفحة؟','Clear the document from this page?')))clear();});
el('sample').addEventListener('click',()=>{if((el('vendor').value||el('client').value||Array.from(lines.querySelectorAll('.desc,.unit')).some(n=>n.value))&&!window.confirm(tr('استبدال المدخلات الحالية بمثال تجريبي؟','Replace the current inputs with an example?')))return;clear();el('number').value='DEMO-001';el('vendor').value=tr('استوديو مثال','Example Studio');el('client').value=tr('عميل تجريبي','Example Client');el('notes').value=tr('هذه بيانات اصطناعية للتجربة فقط.','This is synthetic example data.');lines.replaceChildren();append(tr('تصميم شعار','Logo design'),'١','٥٠٠٠٠');append(tr('نسخ إضافية','Extra copies'),'٢٫٥','٤٠٠٠');render();});
editor.addEventListener('submit',(e)=>{e.preventDefault();if(render()&&editor.reportValidity())window.print();else el('status').textContent=tr('أكمل بيانات العميل والبنود قبل الطباعة.','Complete the client details and items before printing.');});
clear();
