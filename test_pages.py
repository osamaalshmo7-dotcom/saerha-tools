from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as XML
import os
ORIGIN=os.getenv("SAERHA_ORIGIN","http://127.0.0.1:8080").rstrip("/")
from urllib.parse import urlsplit
D=Path('dist'); pages=sorted(D.rglob('*.html'))
assert len(pages)==32
class Check(HTMLParser):
 def __init__(self):
  super().__init__(); self.x=[]
 def handle_starttag(self,t,attrs): self.x.append((t,dict(attrs)))
urls={}
for p in pages:
 c=Check(); c.feed(p.read_text()); html=c.x[0][1]
 assert (html['lang'],html['dir'])==(('en','ltr') if p.parent.name=='en' else ('ar','rtl')),p
 links=[x for t,x in c.x if t=='link']
 canon=[x['href'] for x in links if x['rel']=='canonical']; assert len(canon)==1,p
 urls[canon[0]]=p
 for url in [canon[0]]+[x['href'] for x in links if x['rel']=='alternate']:
  u=urlsplit(url); assert (u.scheme,u.netloc)==(urlsplit(ORIGIN).scheme,urlsplit(ORIGIN).netloc),p
  fp=D/u.path.lstrip('/'); assert (fp/'index.html' if u.path.endswith('/') else fp.with_suffix('.html')).is_file(),p
 assert {x['hreflang'] for x in links if x['rel']=='alternate'}=={'ar','en','x-default'}
 csp=[x['content'] for t,x in c.x if x.get('http-equiv')=='Content-Security-Policy']
 assert len(csp)==1 and all(v in csp[0] for v in ("default-src 'none'","script-src 'self'","form-action 'none'")),p
 for t,x in c.x:
  assert not any(k.startswith('on') for k in x),p
  assert t not in ('iframe','object','embed'),p
  if 'src' in x: assert x['src'].startswith('/') and (D/x['src'].lstrip('/')).is_file(),p
  if t=='a':
   path=x['href']; assert path.startswith('/'),p
   fp=D/path.lstrip('/'); assert (fp/'index.html' if path.endswith('/') else fp).is_file(),p
xml=XML.parse(D/'sitemap.xml')
assert set(x.text for x in xml.iter() if x.tag.endswith('loc'))==set(urls)
assert (D/'robots.txt').read_text().endswith(ORIGIN+'/sitemap.xml\n')
for js in D.glob('*.js'):
 src=js.read_text(); assert not any(x in src for x in ('innerHTML','fetch(','sendBeacon','XMLHttpRequest','localStorage','sessionStorage','eval(')),js
print('PASS: 32 pages, links, canonical/hreflang, sitemap/robots, CSP and no data storage/network code')
