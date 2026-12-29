from pathlib import Path
import json
import catalog
from manuals import manuals
from editorial import metadata,category,publish_blog,topics,postlink
from directory import validate,related,details,badge
root='https://botfathertelegram.github.io'
issue='https://github.com/BotFathertelegram/BotFathertelegram.github.io/issues/new'
google_tag='''<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TPR2NXB3"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>'''
tool_policy="""<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'"><meta name="referrer" content="no-referrer">"""
bots=[]
for row in Path('bots.txt').read_text().splitlines():
 u,n,c,e,d,a,b,*fee=row.split('|')
 bots.append(dict(u=u,n=n,c=c,e=e,d=d,a=a,b=b,f=fee[0] if fee else '요금 미확인',url='/bots/'+u.lower()+'/'))
cats=list(dict.fromkeys(b['c'] for b in bots))
validate(bots)
pages=[]
logo='<a class="brand" href="/"><img src="/logo.svg" width="36" alt="">텔레그램 봇</a>'
nav=logo+'<nav><a href="/explore/">전체 봇</a><a href="/ranking/">월간 순위</a><a href="/free-bots/">무료 봇</a><a href="/categories/">카테고리</a><a href="/create-bot/">봇 만들기</a><a href="/tools/">무료 도구</a><a href="/recommended/">목적별 추천</a><a href="/blog/">이용 가이드</a></nav><a class="saved" href="/favorites/">♡ 즐겨찾기</a>'
def page(url,title,desc,body):
 pages.append(root+url)
 dest=Path('.'+url+'index.html')
 dest.parent.mkdir(exist_ok=True,parents=True)
 meta='<meta name="robots" content="noindex">' if url=='/favorites/' else ''
 if url=='/':meta+='<meta name="google-site-verification" content="W5FbpRVxqhJHgKf3ho0dQhQQL02hMql6AG0A9tsJELk" />'
 data=metadata(url,title,desc,body)
 if url.startswith('/categories/') and url!='/categories/':
  c=cats[int(url.split('/')[2])-1]
  body=body.replace('<p>'+desc+'</p>','<p>기능과 요금을 비교하고 봇을 선택해 사용 순서를 확인하세요.</p>').replace('<div class="layout">',category(c)+catalog.widget([x for x in bots if x['c']==c])+'<div class="layout">')
 elif url.startswith('/bots/') and url!='/bots/':
  c=next(x['c'] for x in bots if x['url']==url)
  body=body.replace('<h2>함께 살펴볼 봇',postlink(topics.get(c,('free-check',))[0])+'<h2>함께 살펴볼 봇')
 tools='<script defer src="/tools.js"></script>' if url.startswith('/tools/') or url in ['/commands/','/chat-id/','/bot-api/','/submit/'] else ''
 app='<script defer src="/app.js"></script>' if 'data-id=' in body else ''
 tag='article' if url.startswith('/blog/') and url!='/blog/' else 'website'
 dest.write_text(f'''<!doctype html><html lang="ko"><head>{tool_policy if tools else google_tag}<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>{meta}<meta name="description" content="{desc}"><link rel="canonical" href="{root+url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{root+url}"><meta property="og:type" content="{tag}"><meta property="og:locale" content="ko_KR"><meta name="twitter:card" content="summary"><link rel="alternate" type="application/rss+xml" title="텔레그램 봇 가이드" href="/rss.xml"><link rel="icon" href="/logo.svg"><link rel="stylesheet" href="/style.css"><script type="application/ld+json">{data}</script>{app}{tools}</head><body><header><div class="wrap">{nav}</div></header><main class="wrap">{body}</main><footer class="wrap"><div class="footnav"><a href="/blog/">이용 가이드</a><a href="/rss.xml">RSS 구독</a><a href="/sitemap.xml">사이트맵</a></div>텔레그램 봇 · 비공식 한국어 디렉토리　<a href="/submit/">봇 등록 및 오류 제보 ↗</a><p>GitHub 공개 문의에 토큰이나 개인정보를 올리지 마세요. 즐겨찾기는 현재 브라우저에만 저장됩니다.</p></footer></body></html>''')
def icon(b):
 return f'<i style="--h:{(bots.index(b)*67+205)%360}">{b["e"]}{catalog.photo(b["u"])}</i>'
def heart(b):
 return f'<button data-id="{b["u"]}" aria-label="{b["n"]} 즐겨찾기" aria-pressed="false">♡</button>'
def guidecard(b):
 title,lead,_=manuals[b['u']]
 return card(b).replace('<p>'+b['d']+'</p>', '<p><strong>'+title+'</strong></p><p>'+lead+'</p>')
def card(b):
 return f'''<article data-order="{bots.index(b)}" data-cat="{b['c']}" data-price="{b['f']}" data-name="{b['n']}" data-key="{b['u']}"><a href="{b['url']}"><div class="row">{icon(b)}<div><strong>{b['n']}</strong><small>@{b['u']}</small>{catalog.label(b['u'])}</div></div><p>{b['d']}</p><span>{b['c']}</span> <span class="{'green' if b['f']=='무료' else ''}">{b['f']}</span> {badge(b['u'])}<b>→</b></a>{heart(b)}</article>'''
def catlinks():
 return ''.join(f'<a href="/categories/{i}/">{c}<b>{sum(x["c"]==c for x in bots)}</b></a>' for i,c in enumerate(cats,1))
def ranks(items):
 return ''.join(f'<a class="row rank" href="{b["url"]}"><em>{i}</em>{icon(b)}<div>{b["n"]}<small>{b["c"]}</small>{catalog.label(b["u"])}</div></a>' for i,b in enumerate(items,1))
side='<aside><h2>가이드 봇 월간 TOP 5</h2>'+ranks(sorted(bots,key=lambda x:-(catalog.count(x['u']) or 0))[:5])+'<a class="blue" href="/ranking/">전체 프로필 순위 →</a></aside><aside><h2>처음이라면</h2><p>봇파더에서 이름을 짓고 나만의 봇을 등록해 보세요.</p><a class="blue" href="/bots/botfather/">봇 만들기 가이드 →</a></aside>'
def listing(url,title,sub,items):
 hero=f'''<section class="hero"><h1>{title}</h1><p>{sub}</p><label><svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="#1388ee" stroke-width="2.3"><circle cx="10" cy="10" r="7"/><path d="M15 15L22 22"/></svg><input type="search" aria-label="봇 검색" placeholder="가이드 검색 · Enter로 전체 검색 · @아이디, 기능으로 검색하세요"></label><div class="tags">바로 찾기 {''.join('<button>'+s+'</button>' for s in ['봇파더','번역','RSS','그룹 관리'])}</div></section>'''
 controls='<div class="controls"><h2>봇 목록 <b id="total" aria-live="polite">'+str(len(items))+'</b></h2><select id="cat" aria-label="카테고리"><option value="">전체 분류</option>'+''.join('<option>'+c+'</option>' for c in cats if any(b['c']==c for b in items))+'</select><select id="fee" aria-label="요금"><option value="">전체 요금</option>'+''.join('<option>'+f+'</option>' for f in dict.fromkeys(b['f'] for b in items))+'</select><select id="sort" aria-label="정렬"><option>추천순</option><option>이름순</option><option>최근 등록순</option></select></div>'
 if url=='/bots/':controls=controls.replace('봇 목록 ','사용 가이드 ')
 if url=='/new-bots/': controls=controls.replace('추천순','등록 역순').replace('<option>최근 등록순</option>','')
 controls+='<div class="options"><button id="korean" aria-pressed="false">한국어 소개</button><button id="resetAll">필터 초기화</button></div>'
 controls+='<a id="globalLink" href="/explore/">전체 공개 프로필에서 검색 →</a>'
 body=hero+('<div class="shortcuts"><a href="/bots/">봇별 사용 가이드</a><a href="/free-bots/">무료 봇 추천</a><a href="/explore/">전체 프로필 검색</a><a href="/chat-id/">Chat ID 확인</a><a href="/commands/">봇파더 명령어</a><a href="/bot-api/">API 사용법</a><a href="/new-bots/">신규 봇</a><a href="/submit/">＋ 봇 등록</a></div>' if url=='/' else '')+'<div class="layout"><aside class="cats"><h2>카테고리</h2><a href="/bots/">한국어 가이드<b>'+str(len(bots))+'</b></a>'+catlinks()+'</aside><div>'+controls+'<div class="grid">'+''.join(map(guidecard if url=='/bots/' else card,items))+'</div><div id="empty" hidden>일치하는 가이드가 없어요. <a href="/bots/">전체 가이드 보기 →</a></div></div><div>'+side+'</div></div>'
 page(url,'텔레그램 봇 추천 및 무료 봇 순위 | 검색·사용법·봇 만들기' if url=='/' else title+' | 텔레그램 봇',sub,body)
listing('/','나에게 딱 맞는 텔레그램 봇 찾기',f'무료 봇 추천과 월간 이용자 순위를 비교하고 봇파더로 내 봇을 만들어 보세요. 공개 프로필 {len(set(catalog.P)-set(catalog.hold)):,}개 · 한국어 가이드 {len(bots)}개 · {len(cats)}개 가이드 분류',bots)
listing('/new-bots/','새로 등록된 텔레그램 봇','최근 등록한 봇 24개입니다. 등록 순서는 봇 출시일과 다를 수 있습니다.',bots[-24:][::-1])
listing('/bots/','텔레그램 봇 한국어 가이드 모음',f'텔레그램 봇 사용법 {len(bots)}편을 모았습니다. 해결할 문제나 명령어로 검색해 실습 예시와 자주 묻는 질문을 확인하세요.',bots)
listing('/free-bots/','무료 텔레그램 봇 추천 순위','요금을 무료로 분류한 봇을 편집자 추천순으로 모았습니다. 부분 무료와 요금 미확인 항목은 제외했습니다.',[b for b in bots if b['f']=='무료'])
listing('/favorites/','즐겨찾기','하트를 누른 봇이 이 브라우저에 저장됩니다.',bots)
page('/categories/','텔레그램 봇 카테고리',f'기능별로 찾는 봇 {len(cats)}개 분류','<section class="paper cats"><h1>봇 카테고리</h1>'+catlinks()+'</section>')
for i,c in enumerate(cats,1):
 listing(f'/categories/{i}/',c+' 텔레그램 봇',topics.get(c,('',c+' 봇 기능 비교'))[1].split('. ')[0]+'.',[b for b in bots if b['c']==c])
assert manuals.keys() == {b["u"] for b in bots}
catalog.publish(page,bots)
for b in bots:
 u,n,c,e,d,a,z,f,url=b.values()
 near=[x for x in bots if x!=b]
 near=related(b,near)
 inline=u in 'GameBot wiki gif pic imdb bold vid chessy_bot HangmanBot SpotyBot'.split()
 intro='공유할 채팅방의 입력창을 여세요. 봇을 그룹에 초대할 필요가 없어요.' if inline else '위 링크로 텔레그램을 열고 @'+u+' 계정인지 확인한 뒤 시작을 누르세요.'
 extra='<p>생성 후 /mybots에서 설정을 변경할 수 있어요. 자동 응답을 받으려면 별도 프로그램을 연결해야 합니다. 토큰이 노출되면 /revoke로 폐기하세요.</p><a href="https://core.telegram.org/bots/tutorial">공식 개발 가이드 ↗</a>' if u=='BotFather' else ''
 if u=='BotFather':
  extra+='<h2>봇파더 설정 순서</h2><ol><li>/mybots에서 사용자 이름을 확인하고 수정할 봇을 선택하세요.</li><li>/setdescription에 봇이 해 주는 일을 한 문장으로 적으세요. /setabouttext에는 프로필에 보일 짧은 소개를 넣으세요.</li><li>/setcommands에서 봇을 선택하고 아래 두 줄을 보내세요. 채팅창에서 /를 입력해 목록을 확인하세요.</li></ol><pre>start - 시작하기\nhelp - 도움말</pre><p>메뉴 등록만으로 응답이 전송되지는 않습니다. 각 명령어에 대한 처리는 봇 프로그램에 추가하세요.</p><a class="blue" href="/commands/">명령어 검색 및 복사 →</a><a class="blue" href="/create-bot/">첫 메시지 보내기 →</a>'
 if u=='WelcomeBot':intro='가입 안내를 설정하기 전에 계정 정보를 대조하세요.'
 title,lead,guide=manuals[u]
 page(url,title,lead, f'''<section class="paper"><a href="/bots/">한국어 가이드</a>　/　<a href="/categories/{cats.index(c)+1}/">{c}</a><div class="row head">{icon(b)}<h1>{n}{" 계정 확인" if u=="WelcomeBot" else " 사용법"}</h1>{heart(b)}</div><p>@{u} · {f}</p><h2>{d}</h2><p>{lead}</p>{catalog.mini(u)}<a class="go" href="https://t.me/{u}" target="_blank" rel="noopener noreferrer">{"공개 프로필 확인" if u=="WelcomeBot" else "텔레그램에서 열기"} ↗</a><h2>{"그룹 추가 전 확인" if u=="WelcomeBot" else "이용 방법"}</h2><ol><li>{intro}</li><li>{a}</li><li>{z}</li></ol>{extra}{guide}{details(u,f)}<p>비밀번호와 로그인 인증번호를 봇에 보내지 마세요.</p><a class="blue" href="/submit/?bot={u}">이 봇 정보 수정·신고 →</a><h2>함께 살펴볼 봇</h2><div class="grid">{''.join(map(card,near[:2]))}</div></section>''')
from guides import publish
publish(page,bots,card,issue)
publish_blog(page,cats)
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+root+'/sitemap.xml\n')
Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+p+'</loc></url>' for p in pages if not p.endswith('/favorites/'))+'</urlset>')
Path('404.html').write_text(f'''<!doctype html><html lang="ko"><head>{google_tag}<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>페이지를 찾을 수 없습니다 | 텔레그램 봇</title><link rel="stylesheet" href="/style.css"></head><body><main class="wrap"><section class="paper"><a class="brand" href="/">텔레그램 봇</a><h1>페이지를 찾을 수 없습니다</h1><p>주소가 바뀌었거나 삭제된 페이지입니다. 봇의 사용자 이름이나 기능을 검색해 보세요.</p><div class="shortcuts"><a href="/explore/">전체 봇 검색</a><a href="/bots/">한국어 가이드</a><a href="/submit/">오류 제보</a></div></section></main></body></html>''')
Path('.nojekyll').touch()
