"""Run after build.py. Use --online to check public profile pages only."""
from pathlib import Path
import concurrent.futures,sys,re,urllib.request,time,json
from xml.etree import ElementTree
from directory import validate
ids=[line.split('|')[0] for line in Path('bots.txt').read_text().splitlines()]
assert len(ids)==len(set(u.lower() for u in ids))
pages=list(Path('.').rglob('index.html'))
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
