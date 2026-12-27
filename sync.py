"""Refresh public profile facts; untrusted names are never rendered as markup."""
import re,os,json,datetime,urllib.request,urllib.error,time,concurrent.futures,threading
from pathlib import Path
from html.parser import HTMLParser
from catalog import P,pics,hold
class Profile(HTMLParser):
 def __init__(self):
  super().__init__();self.meta={};self.text=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='meta' and d.get('content'):self.meta[d.get('property')]=d['content']
 def handle_data(self,t):self.text.append(t)
def parse(raw,u):
 h=Profile();h.feed(raw)
 t=' '.join(' '.join(h.text).split())
 if not re.search(r'\b(?:Start Bot|Launch Bot|Open App)\b',t,re.I) or not re.search('@'+re.escape(u)+r'\b',t,re.I):
  return False if 'Send Message' in t and 'tgme_page' in raw else None
 m=re.search(r'(?<![\d.,])([0-9]{1,3}(?:[ ,][0-9]{3})+|[0-9]+) monthly users',t)
 count=int(re.sub('[ ,]','',m[1])) if m else None
 name=h.meta.get('og:title','').strip()[:70]
 if not name or re.search('[<>\u202a-\u202e\u2066-\u2069]',name):return None
 image=h.meta.get('og:image','')
 if not re.fullmatch(r'https://(?:cdn\d*\.telesco\.pe|cdn\d*\.telegram\.org|t\.me|telegram\.org)/file/[\w./?&=%+-]+',image):image=''
 return name,count,bool(re.search('[가-힣]{2}',name+' '+h.meta.get('og:description',''))),image
def load(url):
 req=urllib.request.Request(url,headers={'Accept-Language':'en','User-Agent':'BotHubDirectory/1.0 (+https://botfathertelegram.github.io/)'})
 with urllib.request.urlopen(req,timeout=10) as r:return r.read(400000).decode('utf8','replace')
stop=threading.Event()
def probe(u):
 if stop.is_set():return None
 time.sleep(.85)
 try:return parse(load('https://t.me/'+u),u)
 except urllib.error.HTTPError as e:
  if e.code in (429,403):stop.set()
  return False if e.code==404 else None
 except Exception:return None
def main():
 today=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
 ids=[r.split('|')[0] for r in Path('bots.txt').read_text().splitlines()]
 featured={u.lower() for u in ids}
 others=sorted([k for k in P if k not in featured],key=lambda k:(P[k][4],k))
 new=[]
 try:
  data=json.loads(load('https://raw.githubusercontent.com/coolpac/telegram-mini-apps-catalog/main/data/apps.json'))
  for item in data['apps']:
   m=re.match(r'https://t\.me/([A-Za-z][A-Za-z0-9_]{2,31})(?:/|$)',item['url'])
   if m and m[1].lower() not in P and item['category'] in ['Games','Education','Productivity','Utilities']:new.append(m[1])
 except Exception:print('Candidate feed unavailable')
 batch=ids+[P[k][0] for k in others[:220 if os.getenv('GITHUB_EVENT_NAME')!='push' else 0]]+new[:15]
 checks=json.loads(Path('verified.json').read_text())
 ok=0
 with concurrent.futures.ThreadPoolExecutor(2) as pool:
  for u,value in zip(batch,pool.map(probe,batch)):
   k=u.lower()
   if value is None:continue
   if value is False:
    if k in P:hold[k]=today
    continue
   name,num,korean,image=value
   if re.search('casino|porn|betting|nsfw|airdrop|18[+]|gambling|wallet|scam|казино',name+' '+k,re.I):
    if k in P:hold[k]=today
    continue
   ok+=1
   P[k]=[u,name,num,P[k][3] if k in P else 10,today,korean]
   hold.pop(k,None)
   if k in featured:checks[k]=today
   if image:pics[k]=image
   else:pics.pop(k,None)
 print(f'Profiles checked {ok}/{len(batch)}; photo links {len(pics)}; review {len(hold)}')
 if not ok:raise SystemExit('No confirmed profiles. Retaining last snapshot.')
 if len(hold)>len(P)*.15:raise SystemExit('Unexpected number of unavailable profiles')
 for file,data in [('verified',checks),('profiles',P),('photos',pics),('review',hold)]:
  Path(file+'.json').write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':main()
