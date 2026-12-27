from pathlib import Path
import re,json
from xml.etree import ElementTree as ET
from html import escape
from email.utils import format_datetime
from datetime import datetime
root='https://botfathertelegram.github.io'
date='2026-12-27'
posts={s.split('|')[0]:s.split('|')[1:] for s in Path('posts.txt').read_text().splitlines()}
topics={k:(slug,d) for k,slug,d in (s.split('|') for s in Path('topics.txt').read_text().splitlines())}
def postlink(slug):
 return f'<a class="readmore" href="/blog/{slug}/">{posts[slug][0]} →</a>'
def category(c):
 slug,desc=topics.get(c,('free-check',c+' 봇의 주요 기능과 사용 조건을 비교하세요.'))
 return '<section class="topic"><h2>'+c+' 봇 선택 기준</h2><p>'+desc+'</p>'+postlink(slug)+'</section>'
def metadata(url,title,desc,body):
 full=root+url
 article=url.startswith('/blog/') and url!='/blog/'
 group=url in ['/explore/','/blog/','/categories/','/bots/','/ranking/','/new-bots/','/free-bots/','/recommended/'] or url.startswith('/categories/')
 info={'@type':'BlogPosting' if article else 'CollectionPage' if group else 'WebPage','name':title,'description':desc,'url':full,'inLanguage':'ko','isPartOf':{'@id':root+'/#site'}}
 graph=[{'@type':'WebSite','@id':root+'/#site','name':'텔레그램 봇','url':root+'/'},info]
 if url.startswith('/bots/') and url!='/bots/':
  profile=re.search(r'class="go" href="(https://t.me/[^"]+)"',body)
  if profile:
   info['about']={'@type':'Thing','name':'@'+profile[1].rsplit('/',1)[1],'url':profile[1]}
   info['headline']=title
   info['genre']='텔레그램 봇 이용 가이드'
   info['citation']=list(dict.fromkeys(re.findall(r'href="(https://[^"]+)"',body.split('<div class="manual">')[-1].split('<div class="facts">')[0])))
 if article:
  info.update(headline=posts[url.split('/')[2]][0],datePublished=date,author={'@type':'Organization','name':'텔레그램 봇 편집팀','url':root+'/blog/'},mainEntityOfPage=full)
 if group:
  if '<div class="layout">' in body: body=body.split('<div class="grid">',1)[1].split('<div id="empty"')[0]
  matches=list(dict.fromkeys(re.findall(r'href="(/(?:bots|blog|categories)/[^/"]+/)"',body)))
  if url in ('/ranking/','/explore/'):
   matches=re.findall(r'<a class="entry" href="([^"]+)"',body)
  if matches:info['mainEntity']={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i,'url':root+x if x.startswith('/') else x} for i,x in enumerate(matches,1)]}
 if url!='/':
  paths=[('/','홈')]
  section=url.split('/')[1]
  if url.count('/')>2:paths.append(('/'+section+'/',{'blog':'이용 가이드','bots':'한국어 가이드','categories':'카테고리','tools':'무료 도구'}[section]))
  paths.append((url,title.split(' | ')[0]))
  graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':n,'item':root+x} for i,(x,n) in enumerate(paths,1)]})
 return json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False,separators=(',',':'))
def publish_blog(page,cats):
 listing=''
 ET.register_namespace("atom","http://www.w3.org/2005/Atom")
 feed=ET.Element('rss',version='2.0')
 channel=ET.SubElement(feed,'channel')
 for k,v in [('title','텔레그램 봇 이용 가이드'),('link',root+'/blog/'),('description','한국어로 읽는 봇 제작과 운영 실습'),('language','ko')]:
  ET.SubElement(channel,k).text=v
 ET.SubElement(channel,'{http://www.w3.org/2005/Atom}link',href=root+'/rss.xml',rel='self',type='application/rss+xml')
 for i,(slug,fields) in enumerate(posts.items()):
  title,c,path,label,doc,answer,example,a,b,z,last=fields
  url='/blog/'+slug+'/'
  category_url='/categories/'+str(cats.index(c)+1)+'/'
  extra='<a class="readmore" href="/rss.xml">이 사이트 RSS 열기 →</a>' if slug=='rss-test' else ''
  siblings=[s for s,p in posts.items() if p[1]==c and s!=slug]+list(posts)[i+1:]+list(posts)[:i]
  also=''.join(postlink(x) for x in list(dict.fromkeys(siblings))[:2])
  html=f'''<section class="paper guide story"><a href="/blog/">이용 가이드</a>　/　<a href="{category_url}">{c}</a><h1>{title}</h1><small>텔레그램 봇 편집팀 · <time datetime="{date}">{date}</time></small><p class="answer">{answer}</p><p>{example}</p><h2>직접 확인하는 순서</h2><ol><li>{a}</li><li>{b}</li><li>{z}</li></ol><h2>결과 확인</h2><p>{last}</p>{extra}<a class="go" href="/{path}/">{label} →</a><p><a href="https://core.telegram.org/bots/{doc}">참고 자료 · Telegram 봇 공식 문서 ↗</a></p><h2>이어서 읽기</h2>{also}</section>'''
  page(url,title+' | 텔레그램 봇',answer,html)
  listing+=f'<a class="tile" href="{url}"><small>{c}</small><strong>{title}</strong><p>{answer}</p></a>'
  item=ET.SubElement(channel,'item')
  for k,v in [('title',title),('link',root+url),('guid',root+url),('description',answer+' '+example),('category',c),('pubDate',format_datetime(datetime.fromisoformat(date+'T09:00:00+09:00')))]:
   ET.SubElement(item,k).text=v
 page('/blog/','텔레그램 봇 이용 가이드 | 제작·운영·오류 해결','봇 만들기부터 채널 운영까지 실제 상황별로 따라 하는 한국어 가이드입니다.',f'<section class="paper guide"><h1>텔레그램 봇 이용 가이드</h1><p>처음 설정하거나 운영 중 막혔을 때 필요한 글을 골라 보세요. <a href="/rss.xml">RSS 구독 ↗</a></p><div class="grid">{listing}</div></section>')
 ET.ElementTree(feed).write('rss.xml',encoding='utf-8',xml_declaration=True)
