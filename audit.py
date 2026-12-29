"""Run after build.py. Use --online to check public profile pages only."""
from pathlib import Path
import concurrent.futures,sys,re,urllib.request,time,json
from xml.etree import ElementTree
from directory import validate
ids=[line.split('|')[0] for line in Path('bots.txt').read_text().splitlines()]
assert len(ids)==len(set(u.lower() for u in ids))
pages=list(Path('.').rglob('index.html'))
for html in Path('.').rglob('*.html'):
 source=html.read_text()
 if '/tools.js"' in source or html.parent.as_posix() in ["chat-id","bot-api","tools/link","tools/json","submit","commands","tools"]:
  assert 'googletagmanager.com' not in source and 'gtag(' not in source,html
  assert '<head><meta http-equiv="Content-Security-Policy"' in source and "connect-src 'none'" in source,html
  assert all(src in ('/tools.js','/app.js') for src in re.findall(r'<script[^>]* src="([^"]+)"',source)),html
  continue
 assert '<head><script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TPR2NXB3"></script>' in source,html
 assert source.count('googletagmanager.com/')==source.count('GTM-TPR2NXB3')==source.count('function gtag(')==1,html
urls=[n.text for n in ElementTree.parse('sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert len(set(urls))==len(urls)==len(pages)-1
for f in pages:
 text=f.read_text()
 assert text.count('<h1>')==1, f
 for link in re.findall('(?:href|src)="(/[^"]*)"',text):
  path=link.split('?')[0]
  assert Path('.'+path+('index.html' if path.endswith('/') else '')).is_file(),link
for u in ids:
 assert 'https://t.me/'+u+'"' in Path('bots',u.lower(),'index.html').read_text()
print(len(ids),'profiles,',len(pages),'pages OK')
titles=set()
descriptions=set()
for f in pages:
 text=f.read_text()
 url='https://botfathertelegram.github.io/'+str(f.parent.as_posix()).strip('.')+('/' if f.parent!=Path('.') else '')
 assert f'rel="canonical" href="{url}"' in text,f
 graph=json.loads(re.search(r'application/ld\+json">(.*?)</script>',text).group(1))['@graph']
 assert graph[1]['url']==url
 titles.add(graph[1]['name'])
 descriptions.add(graph[1]['description'])
 assert (url in urls)==('/favorites/' not in url)
assert len(titles)==len(pages),len(titles)
assert len(descriptions)==len(pages),len(descriptions)
entries=ElementTree.parse('rss.xml').findall('channel/item')
assert {i.findtext('link') for i in entries}=={url for url in urls if '/blog/' in url and not url.endswith('/blog/')}
assert len(entries)==len(set(i.findtext('guid') for i in entries))
print(len(entries),'RSS posts verified')
from sync import parse
known=json.loads(Path("index-data.json").read_text())
assert len(known)==len({r[0].lower() for r in known})
assert all(re.fullmatch("[a-zA-Z][a-zA-Z0-9_]{2,31}",r[0]) and (r[2] is None or isinstance(r[2],int)) for r in known)
assert parse('<meta property="og:title" content="Test"><div>@ExampleBot</div>7 123 456 monthly users <b>Start Bot</b>',"examplebot")[1]==7123456
assert parse('<div class="tgme_page">Send Message</div>',"examplebot") is False
print(len(known),'listed',sum(bool(r[2]) for r in known),'public counts')
# Check rendered guide content separately from shared header, sidebar and related cards.
from manuals import manuals
from html import unescape
from collections import Counter
assert set(ids)==set(manuals), '상세 원고 누락 또는 미등록 원고'
questions=[]
copies={}
for u in ids:
 text=Path('bots',u.lower(),'index.html').read_text()
 assert text.count('class="manual"')==1,u
 guide=text.split('<div class="manual">')[1].split('<div class="facts">')[0]
 qs=re.findall(r'<summary>(.*?)</summary>',guide)
 assert len(qs)==3 and guide.count('</details>')==3,u
 questions.extend(qs)
 key=re.sub(r'<[^>]+>|\s+','',guide)
 assert key not in copies,(u,copies.get(key))
 copies[key]=u
 graph=json.loads(re.search(r'application/ld\+json">(.*?)</script>',text)[1])['@graph']
 assert graph[1]['about']['url']=='https://t.me/'+u,u
 assert graph[1]['citation'],u
 assert graph[1]['name']==unescape(re.search(r'<title>(.*?)</title>',text)[1]),u
 assert graph[1]['description']==unescape(re.search('name="description" content="([^"]*)"',text)[1]),u
assert not [q for q,n in Counter(questions).items() if n>1], '동일한 FAQ 질문 발견'
for path in ['ranking','explore']:
 text=Path(path,'index.html').read_text()
 data=json.loads(re.search(r'application/ld\+json">(.*?)</script>',text)[1])['@graph'][1]
 links=re.findall('<a class="entry" href="([^"]+)"',text)
 assert [i['url'] for i in data['mainEntity']['itemListElement']]==[('https://botfathertelegram.github.io' if x.startswith('/') else '')+x for x in links]
assert 'noindex' in Path('404.html').read_text()
print(len(copies),'distinct guides,',len(questions),'unique FAQ questions, list markup OK')
if '--online' not in sys.argv: sys.exit()
def probe(u):
 time.sleep(.8)
 try:
  with urllib.request.urlopen('https://t.me/'+u,timeout=12) as r:
   html=r.read(200000).decode('utf8','replace')
   if 'tgme_page_action' in html and ('Start Bot' in html or 'Launch Bot' in html) and ('@'+u.lower()) in html.lower(): return u,'profile'
   return u,'review'
 except Exception as e: return u,str(e)[:120]
with concurrent.futures.ThreadPoolExecutor(2) as pool:
 results=dict(pool.map(probe,ids))
review={k:v for k,v in results.items() if v!='profile'}
print(json.dumps(review,ensure_ascii=False))
if 'GITHUB_STEP_SUMMARY' in __import__('os').environ:
 with open(__import__('os').environ['GITHUB_STEP_SUMMARY'],'a') as f:
  print('## 공개 프로필 점검',len(ids),'개 중 재확인',len(review),'개',file=f)
  for k in review: print('- [@'+k+'](https://t.me/'+k+')',file=f)
if review: print('::warning::프로필 재확인 필요. 일시적인 접속 제한은 운영 종료를 의미하지 않습니다.')
