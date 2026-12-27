from pathlib import Path
import json,re
from html import escape as esc
P=json.loads(Path('profiles.json').read_text())
pics=json.loads(Path('photos.json').read_text())
hold=json.loads(Path('review.json').read_text())
groups=['AI·챗봇','주식·환율','그룹 관리','생산성','일정·알림','결제','개발','게임','고객 지원','보안','기타']
rules=[
 ('스티커','sticker|стикер|emoji'),('날씨','weather|forecast|погод'),('번역','translat|перевод|翻译'),('음악','music|song|shazam|музык'),('교육','learn|study|vocabulary|quiz|english|dictionary|grammar|уроки'),('음성','voice|speech|transcrib'),('파일 변환','pdf|converter'),('게임','game|chess|trivia|шахмат'),('뉴스·RSS','rss|news|digest|новост'),('일정·알림','alarm|remind|pomodoro|timer|alert'),('그룹 관리','moderator|grouphelp|captcha|antispam'),('AI·챗봇','gpt|gemini|claude|copilot'),('이미지','image|photo|picture'),('주식·환율','stock|exchange.?rate'),('검색','search|поиск'),('개발','github|gitlab|json'),('글쓰기','font|markdown'),('동영상','video|gif'),('이메일','email|mailbot')]
def category(k):
 u,n,m,g,*_=P[k]
 if g==10:
  for c,r in rules:
   if re.search(r,u+' '+n,re.I):return c
 return groups[g]
def count(u):
 v=P.get(u.lower())
 return v[2] if v and u.lower() not in hold else None
def label(u):
 n=count(u)
 return f'<small class="mau">월간 {n:,}명</small>' if n else ''
def photo(u):
 url=pics.get(u.lower(),'')
 if re.fullmatch(r'https://(?:cdn\d*\.telesco\.pe|cdn\d*\.telegram\.org|t\.me|telegram\.org)/[A-Za-z0-9_./?&=%+-]+',url):
  return f'<img class="avatar" alt="" loading="lazy" referrerpolicy="no-referrer" src="{esc(url)}" onerror="this.remove()">'
 return ''
def mini(u):
 k=u.lower()
 if k in hold:return '<p class="facts">공개 프로필 재확인 중 · 순위에서 일시 제외했습니다.</p>'
 return '<p class="facts">'+(label(u) or '월간 이용자 수 미공개')+' · 프로필 조회 '+P[k][4]+'</p>' if k in P else ''
def widget(bots):
 good=sorted([b for b in bots if count(b['u'])],key=lambda b:-count(b['u']))
 if not good:return '<p class="facts">이 분류에는 월간 이용자 수가 공개된 상세 가이드가 없습니다.</p>'
 return '<section class="topic"><h2>가이드 수록 봇 · 월간 이용자 순</h2>'+''.join(f'<a class="metric" href="{b["url"]}">{i}. {b["n"]} <b>{count(b["u"]):,}명</b></a>' for i,b in enumerate(good[:3],1))+'<a class="blue" href="/ranking/?cat='+good[0]['c']+'">같은 분류 전체 순위 →</a></section>'
def publish(page,bots):
 lookup={b['u'].lower():b for b in bots}
 rows=[]
 for k,(u,n,m,g,day,ko) in P.items():
  if k in hold:continue
  b=lookup.get(k)
  rows.append([u,b['n'] if b else n,m,b['c'] if b else category(k),day,ko,bool(b)])
 rows.sort(key=lambda x:(-(x[2] or 0),x[0].lower()))
 Path('index-data.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
 for ranking in (True,False):
  data=[r for r in rows if r[2]] if ranking else rows
  heading='텔레그램 봇 월간 이용자 순위' if ranking else '텔레그램 봇 전체 검색'
  summary=f'공개 프로필 {len(rows):,}개 중 월간 이용자 수가 표시된 {sum(bool(x[2]) for x in rows):,}개를 비교합니다.' if ranking else f'공개 프로필 {len(rows):,}개를 검색하고 한국어 이용 가이드가 있는 봇을 골라보세요.'
  switch='<a href="/explore/">전체 프로필 보기 →</a>' if ranking else '<a href="/ranking/">월간 순위 보기 →</a>'
  opts=''.join(f'<option>{esc(c)}</option>' for c in sorted({r[3] for r in data}))
  initial=''
  pos=0
  for i,(u,n,m,c,day,ko,has) in enumerate(data[:25],1):
   url='/bots/'+u.lower()+'/' if has else 'https://t.me/'+u
   if i==1 or m!=data[i-2][2]:pos=i
   number=f'{m:,}명' if m else '미공개'
   external='' if has else ' ↗'
   initial+=f'<a class="entry" href="{url}"><b>{pos if m else "–"}</b><div>{esc(n)}{external}<small>@{u} · {esc(c)}</small></div><strong>{number}<small>{esc(day)}</small></strong></a>'
  body=f'''<section class="paper explore"><h1>{heading}</h1><p>{summary}</p><div class="shortcuts">{switch}<a href="/bots/">한국어 가이드 {len(bots)}개</a></div>
  <div class="filterbar"><input type="search" id="findBot" placeholder="이름 또는 @아이디" aria-label="프로필 검색"><select aria-label="분류" id="group"><option value="">전체 분류</option>{opts}</select><select id="lang" aria-label="가이드와 언어"><option value="">전체 유형</option><option value="guide">한국어 가이드</option><option value="ko">한글 프로필</option></select></div>
  <p id="resultCount" role="status">상위 25개 미리보기</p><div id="entries">{initial}</div><div class="pages"><button id="prevPage" disabled>이전</button><strong id="current"></strong><button id="nextPage" disabled>다음</button></div>
  <details open><summary>자료 출처 및 분류 기준</summary><p>Telegram 공개 프로필의 monthly users를 조회한 시점의 값입니다. 검색 수집본과 현재 표시값은 다를 수 있습니다. 미공개·재확인 대상은 순위에서 제외하고 동점은 공동 순위로 표시합니다. 검색 결과에서도 선택한 분류의 순위를 유지합니다.</p><p>한글 프로필은 이름이나 소개에 한글이 있는 경우입니다. 한국어 메뉴 지원과 실제 작동은 별도 확인이 필요합니다. 가이드가 없는 항목은 이름과 공개 목록을 바탕으로 임시 분류했습니다. ↗ 표시는 외부 Telegram 링크입니다. 계정 정보와 인증번호를 공유하지 마세요.</p><p>후보 출처 · <a href="https://tg.bot/en/bots/">tg.bot</a> · <a href="https://tglist.info/bots">TGList</a> · <a href="https://telegramchannels.io/rankings/best-telegram-bots">TGDirectory</a> · <a href="https://tgfind.io/en/bots">TGfind</a> · <a href="/submit/">오류 신고</a></p></details></section><script defer src="/explore.js?v=5.1"></script>'''
  page('/ranking/' if ranking else '/explore/',heading+' | 텔레그램 봇',summary,body)
