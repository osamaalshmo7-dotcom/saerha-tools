from pathlib import Path
from html import escape
import os
from urllib.parse import urlsplit
origin=os.getenv("SAERHA_ORIGIN", "http://127.0.0.1:8080").rstrip("/")
parts=urlsplit(origin)
if parts.scheme not in ("http", "https") or not parts.hostname or parts.path or parts.query or parts.fragment or parts.username or parts.password:
 raise SystemExit("SAERHA_ORIGIN must be an HTTP(S) origin with no path or credentials")
dist=Path('dist')
(dist / "en").mkdir(parents=True, exist_ok=True)
for asset in ("app.js", "calc.js", "money.js", "style.css"):
 (dist / asset).write_bytes(Path(asset).read_bytes())
curr='IQD USD EUR GBP SAR AED KWD JOD EGP JPY'.split()
def currency():
 return ''.join(f'<option value="{c}">{c}</option>' for c in curr)
data=[
('monthly-expenses','حاسبة المصروفات الشهرية','Monthly expenses calculator','الإيجار والاشتراكات|التشغيل المتغيّر|مصروفات أخرى','Rent and subscriptions|Variable operating costs|Other expenses','اجمع مصاريف شهر واحد من دون تكرار البند. إن دفعت اشتراكاً سنوياً وتريد تقدير متوسط التكلفة فقط، اقسمه على 12 ضمن حقل الاشتراكات. مثال: 250 ثابتة و150 متغيّرة و50 إضافية تعني 450. لمتابعة النقد الفعلي، احسب الاشتراك كاملاً في شهر الدفع بدلاً من توزيعه. اكتب صفر عند عدم وجود مصروف في حقل.','Add your costs for one month and count each item once. For an average budget, divide an annual subscription by 12; for actual cash flow, count the full payment in the month it leaves your account, not both. Fixed costs of 250, variable costs of 150 and another 50 total 450. Enter zero for unused categories.'),
('commission','حاسبة عمولة المستقلين','Freelance commission calculator','الصافي المطلوب|العمولة (%)','Target net amount|Commission (%)','اقسم الصافي المطلوب على النسبة المتبقية بعد العمولة. إذا تريد 90 وتُخصم عمولة 10%، اعرض 100. النتيجة تُقرّب للأعلى، ولا تشمل الرسوم الثابتة.','Divide the net you want by the share you keep. To keep 90 after a 10% fee, quote 100. Rounded up to the currency precision; fixed fees are excluded.'),
('net','حاسبة صافي الأرباح','Net profit calculator','الإيرادات|إجمالي التكاليف','Revenue|Total costs','اطرح جميع التكاليف للفترة نفسها من الإيرادات. إذا قبضت 800 وتكلفت 500، يبقى 300. القيمة السالبة تعني خسارة. أضف الرسوم إن أردت احتسابها.','Subtract costs for the same period from revenue. If you made 800 and spent 500, the difference is 300. A negative balance is a loss. Include fees if you want them counted.'),
('margin','حاسبة هامش الربح','Profit margin calculator','إيراد البيع|تكلفة البيع','Sales revenue|Sales cost','اقسم الفرق بين البيع والتكلفة على البيع نفسه. بيع بقيمة 100 وتكلفة 70 يعطي هامش 30%، لا 42.86%؛ النسبة الثانية زيادة على التكلفة، لا هامش. تُقطَع النتيجة عند منزلتين.','Divide profit by sales revenue, not by cost. A sale of 100 with cost 70 gives a 30% margin; 42.86% is markup, not margin. Results are truncated to two decimal places.'),
('discount','حاسبة الخصومات','Discount calculator','السعر الأصلي|الخصم (%)','Original price|Discount (%)','إذا سعر المنتج 80 والخصم 25%، تدفع 60 قبل الضرائب والشحن. لا تجمع نسب الخصومات المتتالية: طبّق كل خصم على السعر الجديد.','At a price of 80 with a 25% discount, you pay 60 before tax or shipping. Do not add successive discounts: apply each one to the new price.'),
('project','حاسبة تكلفة المشروع','Project cost calculator','التكلفة بالساعة|الساعات|مصاريف إضافية','Hourly cost|Hours|Other costs','تكلفة العمل = سعر الساعة مضروباً في الساعات. أضف مصاريف المشروع مرة واحدة. مثلاً 20 × 5 + 15 = 115. الناتج تكلفة، وليس سعر بيع بعد الربح.','Multiply hours by hourly cost and add other costs once. For example, 20 × 5 + 15 = 115. This is a cost estimate, not a sale price with profit.'),
('hourly','حاسبة الأجر بالساعة','Hourly rate calculator','المبلغ المطلوب|الساعات القابلة للفوترة','Target amount|Billable hours','اقسم هدف الإيراد على الساعات التي يدفع عنها العميل، لا جميع ساعات العمل. هدف 600 على 30 ساعة يساوي 20 للساعة قبل الرسوم. تُقرَّب النتيجة للأعلى.','Divide the target by hours clients pay for, not all hours worked. A 600 target over 30 billable hours is 20 per hour before fees. The result rounds up.'),
('break-even','حاسبة نقطة التعادل','Break-even calculator','التكاليف الثابتة|سعر بيع الوحدة|تكلفة الوحدة المتغيرة','Fixed costs|Unit price|Variable unit cost','اقسم التكاليف الثابتة على مساهمة كل وحدة (السعر ناقص تكلفة الوحدة). تكاليف 100 وسعر 8 وتكلفة 5 تحتاج 34 وحدة للتعادل. يجب أن يكون السعر أعلى من التكلفة.','Divide fixed costs by the contribution per unit (sale price minus variable cost). With fixed costs of 100, price 8, and unit cost 5, you need to sell 34 units. Price must exceed unit cost.')
]
meta={
'templates':('قالب Excel لتسعير العمل الحر','Freelance pricing Excel pack','قالب Excel ثنائي اللغة لتحديد السعر بعد العمولة، وتسجيل مصروفات فترة واحدة ومراجعة صافي النقد. يتضمن ملف عمل قابلاً للتعديل ودليل استخدام بمثال. ليس برنامج مخزون أو محاسبة ضريبية. الشراء والتنزيل التجاري غير متاحين حالياً.','A bilingual Excel workbook for quoting after platform fees, logging expenses for one period, and reviewing net cash. Includes an editable workbook and a worked guide. Not an inventory or tax accounting system. Checkout and paid downloads are not active yet.'),
'about':('عن سعّرها','About Saerha','سعّرها أدوات مجانية لمستقلي الأعمال وأصحاب المشاريع الصغيرة، تجمع حسابات التسعير والتكاليف مع إنشاء فواتير وعروض أسعار قابلة للطباعة. العملات للتسمية والدقة؛ لا تُحوّل أسعار الصرف.','Saerha provides free pricing and cost calculators for freelancers and small businesses, alongside printable invoices and quotes. Currency affects denomination and precision, not conversion.'),
'privacy':('الخصوصية','Privacy','تُحسب القيم وتُنشأ المستندات في المتصفح. لا تنقل الأداة محتوى الفاتورة أو الحقول، ولا تستعمل حسابات أو أدوات تتبّع أو إعلانات. قد يعالج مزود الاستضافة بيانات اتصال لازمة لتقديم الصفحة. عند اختيار الطباعة، يتولى متصفحك أو نظام التشغيل حفظ أو طباعة الملف. لا نملك الملفات التي تحفظها.','Calculations and documents are created in your browser. The tools do not transmit invoice content or inputs and do not use accounts, analytics or ads. The host may process connection data to deliver the page. Your browser or operating system handles saving or printing, and we do not have access to your saved files.'),
'terms':('شروط الاستخدام','Terms of use','الأدوات للتقدير وإعداد المسودات. راجع المدخلات والنتائج قبل إرسال أي مستند. لا تُعد المستندات إثبات دفع أو فواتير ضريبية معتمدة. راجع المتطلبات التي تنطبق على عملك.','The tools are for estimates and drafting documents. Check inputs and outputs before sending any document. Generated documents are not proof of payment or certified tax invoices. Check the requirements that apply to your business.'),
'contact':('التواصل','Contact','قناة دعم سعّرها لم تُربط بعد. لا توجد استمارة تواصل على الموقع حالياً. لا تشارك بيانات عميل أو مستنداته عند وصف مشكلة.','Saerha does not have a connected support channel or contact form yet. Do not share client details or documents when describing an issue.'),
'guide':('دليل التسعير والفواتير','Pricing and invoice guide','إذا تتوقع 10 ساعات للعمل و2 للمراجعات، احسب 12 ساعة في تقدير التكلفة ثم أضف أي شراء لهذا المشروع. فرق بين سعر البيع ومقدار ما تستلمه بعد العمولة. في عرض السعر، بيّن ما يشمله العمل وعدد جولات التعديل ومُدة صلاحية العرض. حين يصبح العمل مستحقاً، أنشئ فاتورة ببنود مطابقة لما وافق عليه العميل، واحفظها PDF قبل الإرسال.','If work takes ten hours and revisions take two, budget twelve hours, then add any project purchases. Separate the price charged from the amount received after platform fees. In a quote, spell out scope, revision rounds, and expiry. When payment becomes due, create an invoice with the agreed items and save a PDF before sending.')
}
def url(en,path):
 return ('/en' if en else '')+'/'+path
def canonical(en,path):
 return url(en,path.removesuffix(".html"))
def links(en,path):
 return f'<link rel="canonical" href="{origin+canonical(en,path)}"><link rel="alternate" hreflang="ar" href="{origin+canonical(False,path)}"><link rel="alternate" hreflang="en" href="{origin+canonical(True,path)}"><link rel="alternate" hreflang="x-default" href="{origin+canonical(False,path)}">'
def footer(l):
 return '<footer class="sitefoot">'+''.join(f'<a href="{url(l,k+".html")}">{v[int(l)]}</a>' for k,v in meta.items())+'</footer>'
def header(l,p):
 return f'<header class="top"><a class="brand" href="{url(l,"")}"><span class="logo" aria-hidden="true">س</span> {"Saerha" if l else "سعّرها"}</a><a href="{url(not l,p)}" hreflang="{"ar" if l else "en"}" lang="{"ar" if l else "en"}">{"العربية" if l else "English"}</a></header>'
def write(l,p,title,detail,body,scripts=''):
 html=f'<!doctype html><html lang="{"en" if l else "ar"}" dir="{"ltr" if l else "rtl"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{escape(detail,quote=True)}"><meta name="referrer" content="no-referrer"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'self\'; style-src \'self\'; base-uri \'none\'; form-action \'none\'; object-src \'none\'">{links(l,p)}<title>{title} | {"Saerha" if l else "سعّرها"}</title><link rel="stylesheet" href="/style.css">{scripts}</head><body>{header(l,p)}<main class="hub">{body}</main>{footer(l)}</body></html>'
 (dist/url(l,p or 'index.html').lstrip('/')).write_text(html)
trans=[
('فاتورة مرتبة.<br><em>بثلاث خطوات.</em>','A clean invoice.<br><em>In three steps.</em>'),('الفواتير وعروض الأسعار','Invoices and quotes'),('أداة عربية للمستقلين والأعمال الصغيرة','For freelancers and small businesses'),('اكتب بيانات العمل، أضف البنود، واحفظ مستندك بصيغة PDF. لا حساب، ولا رفع للبيانات.','Enter job details, add items, and save as PDF. No account or uploads.'),('بيانات المستند','Document details'),('نوع المستند','Document type'),('رقم المستند','Document number'),('مثلاً: 001','Example: 001'),('اسم مقدم الخدمة','Provider name'),('اسمك أو اسم نشاطك','Your name or business'),('اسم العميل','Client name'),('اسم الفرد أو الشركة','Person or company'),('بنود العمل','Line items'),('أضف بنداً','Add item'),('ملاحظات اختيارية','Optional notes'),('شروط الدفع أو مدة صلاحية العرض…','Payment terms or quote expiry…'),('الكمية: حتى ٣ منازل عشرية. سعر الوحدة بالدينار: حتى ٣ منازل عشرية.','Quantity supports up to 3 decimal places.'),('حاسبة التسعير بعد عمولة المنصة','Platform fee calculator'),('اعرف أقل سعر تحتاج تعرضه حتى يبقى لك الصافي المطلوب بعد عمولة نسبية. الحاسبة لا تغيّر بنود المستند أو مجموعه، ولا تشمل الرسوم الثابتة.','Find the minimum quote that leaves your target amount after a percentage commission. This does not alter the document or include fixed fees.'),('الصافي المطلوب','Target net'),('نسبة العمولة (%)','Commission (%)'),('احفظ مستندك','Save your document'),('من نافذة الطباعة اختر «حفظ بتنسيق PDF». المستند غير ضريبي، ولا يُعد إثبات دفع.','Choose Save as PDF in your print dialog. This is not a tax invoice or proof of payment.'),('طباعة / حفظ PDF','Print / Save PDF'),('بيانات تجريبية','Load example'),('معاينة مباشرة','Live preview'),('مستند أعمال','Business document'),('مقدم الخدمة','Provider'),('مستند غير ضريبي • لا يُعد إثبات دفع','Not a tax invoice or proof of payment'),('اسم الخدمة أو المنتج','Service or product name'),('حذف البند','Remove item'),('سعر الوحدة','Unit price'),('عرض سعر','Quote'),('فاتورة','Invoice'),('العملة','Currency'),('التاريخ','Date'),('العميل','Client'),('البند','Item'),('الكمية','Quantity'),('السعر','Price'),('المجموع','Subtotal'),('الإجمالي','Total'),('الوصف','Description'),('مسح','Clear')
]
import re
for l in [False,True]:
 k=int(l)
 title=['أدوات مجانية للمستقلين والمشاريع الصغيرة','Free tools for freelancers and small businesses'][k]
 detail=['احسب تكاليف مشروعك، واضبط سعرك بعد العمولة، وأنشئ فاتورة أو عرض سعر PDF. تعمل الأدوات في المتصفح دون حساب.','Estimate project costs, price after fees, and make a printable invoice or quote. These tools work in your browser without an account.'][k]
 inv=['إنشاء فاتورة أو عرض سعر','Create an invoice or quote'][k]
 cards=f'<div class="grid-tools"><article class="card"><h2><a class="tool-link" href="{url(l,"invoice.html")}">{inv}</a></h2><p>{detail}</p></article>'
 for key,ar,en,labelsA,labelsE,descA,descE in data:
  n=[ar,en][k]; d=[descA,descE][k]
  cards+=f'<article class="card"><h2><a class="tool-link" href="{url(l,key+".html")}">{n}</a></h2><p>{d}</p></article>'
  fields=''.join(f'<label>{escape(x)}<input inputmode="decimal" dir="ltr" type="text" maxlength="24" required></label>' for x in [labelsA,labelsE][k].split('|'))
  invalid=['راجع القيم والدقة؛ استخدم أرقاماً غير سالبة بدون فواصل آلاف.','Check values and precision; use non-negative numbers without thousands separators.'][k]
  write(l,key+'.html',n,d,f'<h1>{n}</h1><p>{d}</p><form class="card" data-calc="{key}" data-invalid="{invalid}"><label>{["العملة","Currency"][k]}<select name="currency">{currency()}</select></label>{fields}<output aria-live="polite">—</output><button class="primary" type="submit">{["احسب","Calculate"][k]}</button></form>','<script src="/money.js" defer></script><script src="/calc.js" defer></script>')
 write(l,'',title,detail,f'<h1>{title}</h1><p>{detail}</p>'+cards+'</div>')
 for p,v in meta.items():write(l,p+'.html',v[k],v[k+2],f'<h1>{v[k]}</h1><p>{v[k+2]}</p>')
 s=Path('invoice-template.html').read_text()
 s=re.sub(r'<header class="top">.*?</header>',header(l,'invoice.html'),s,count=1)
 s=re.sub(r'<footer class="sitefoot">.*?</footer>',footer(l),s,count=1)
 s=re.sub(r'(<select id="currency">).*?(</select>)',r'\1'+currency()+r'\2',s,count=1)
 if l:
  s=s.replace('lang="ar" dir="rtl"','lang="en" dir="ltr"',1)
  # Translate only the old static body, keeping bilingual navigation untouched.
  a=s.index('<main'); b=s.index('</main>')+7
  c=s.index('<template')
  mid=s[a:b]; tail=s[c:]
  for ar,en in trans: mid=mid.replace(ar,en);tail=tail.replace(ar,en)
  s=s[:a]+mid+s[b:c]+tail
  s=s.replace('>١<','>1<').replace('>٢<','>2<').replace('>٣<','>3<')
 s=re.sub(r'<meta name="description"[^>]*>',f'<meta name="description" content="{detail}">',s,count=1)
 s=s.replace('<meta name="robots" content="noindex,nofollow">',links(l,'invoice.html'))
 s=s.replace("'self' file:","'self'")
 s=re.sub(r'<title>.*?</title>',f'<title>{inv} | {["سعّرها","Saerha"][k]}</title>',s,count=1)
 for asset in ['style.css','money.js','app.js']:s=s.replace(f'"{asset}"',f'"/{asset}"')
 (dist/url(l,'invoice.html').lstrip('/')).write_text(s)
paths=['','invoice.html',*(x[0]+'.html' for x in data),*(x+'.html' for x in meta)]
(dist/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{origin+canonical(l,p)}</loc></url>' for l in [False,True] for p in paths)+'</urlset>\n')
(dist/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n')

for en in [False,True]:
 page=dist/url(en,'templates.html').lstrip('/')
 h=page.read_text()
 ar=not en
 title='قبل ما تختار سعرك' if ar else 'Before you set a price'
 paragraph='مثال تدريبي: إذا تحتاج صافي 100 دولار بعد عمولة 20%، ابدأ من 125 دولار قبل أي رسوم ثابتة. وإذا كان صافي دخل الفترة 500 والمصاريف المدفوعة 170 فالمتبقي النقدي 330. احسب العملة نفسها داخل كل فترة؛ لا يجري القالب تحويل أسعار الصرف.' if ar else 'Worked example: to keep USD 100 after a 20% fee, start at USD 125 before fixed fees. If the period brought in 500 net and 170 went out in paid expenses, net cash is 330. Keep one currency throughout a period; the workbook does not convert exchange rates.'
 links_preview=(('commission.html','جرّب حاسبة العمولة المجانية','Try the free commission calculator'),('monthly-expenses.html','احسب مصروفات الشهر','Estimate your monthly expenses'))
 c=''.join(f'<p><a href="{url(en,path)}">{eng if en else arabic}</a></p>' for path,arabic,eng in links_preview)
 h=h.replace('</main>',f'<section class="card"><h2>{title}</h2><p>{paragraph}</p>{c}</section></main>')
 page.write_text(h)
