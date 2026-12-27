import re,json
from pathlib import Path
checks=json.loads(Path('verified.json').read_text())
ko={k for k,v in json.loads(Path('profiles.json').read_text()).items() if v[5]}
sources={'skeddybot':'https://skeddy.me/','livegrambot':'https://livegram.io/','missrose_bot':'https://missrose.org/FAQ/','ifttt':'https://ifttt.com/plans','grouphelpbot':'https://www.grouphelp.top/','botfather':'https://core.telegram.org/bots'}
clusters=[
 'myidbot getmyid_bot getidsbot userinfobot showjsonbot idstickerbot',
 'botfather manybot chatfuelbot livegrambot durgerkingbot',
 'chatkeeperbot missrose_bot combot groupbutler_bot grouphelpbot grouphelp_ko_bot welcomebot shieldy_bot protectronbot drwebbot',
 'timerxbot skeddybot pomodoro_timer_bot delorean_bot alertbot bestpricechoice_bot',
 'stickers fstikbot stickerdownloadbot stickers_to_image_bot stickersearchbot idstickerbot',
 'quizbot quizariumbot triviabot andyrobot hangbot hangmanbot',
 'chessbot chessy_bot gamefactorybot gamebot unobot werewolfbot chatwarsbot',
 'gamebot gamefactorybot hangbot unobot',
 'imagebot gif pic reversesearchbot memingbot',
 'vote pollbot like discussbot',
 'postbot controllerbot telegraph fleepbot like',
 'vid roundvideobot videotogifconverterbot whatanimebot imdb',
 'voicy voicybot ttsbot auddbot songidbot',
 'storebot botlistbot wiki imdb telegramjobs jobs_bot contestbot',
 'spambot verifybot shieldy_bot protectronbot',
 'donate premiumbot verifybot',
 'metricsbot combot chatkeeperbot',
 'premiumbot telegramjobs jobs_bot botfather',
 'welcomeBot discussbot grouphelpbot',
 'ifttt githubbot trello_bot thefeedreaderbot',
 'jh_python_bot cryptowhalebot exchangeratesbot currencyconverterbot',
 'pdfbot newfileconverterbot videotogifconverterbot',
 'bold textmagicbot telegraph postbot',
 'spotybot auddbot songidbot',
 'gmailbot dropmailbot tempmail_org_bot']
groups=[s.lower().split() for s in clusters]
def related(b,others):
 def score(x):
  u,v=b['u'].lower(),x['u'].lower()
  return 5*(b['c']==x['c'])+sum(9 for g in groups if u in g and v in g)+len(set(b['d'].split())&set(x['d'].split()))
 return sorted(others,key=score,reverse=True)
def validate(bots):
 seen=set()
 for b in bots:
  key=b['u'].lower()
  if key in seen or not re.fullmatch('[a-z][a-z0-9_]{2,31}',key): raise ValueError('중복 또는 형식 오류 '+key)
  if b['f'] not in ('무료','부분 무료','유료','요금 미확인') or any(not s.strip() or '<' in s or '>' in s or '"' in s for s in b.values()): raise ValueError(key)
  seen.add(key)
def badge(u):
 return '<span class="ko">한국어 소개</span>' if u.lower() in ko else ''
def details(u,fee):
 key=u.lower()
 lang='한국어 프로필 확인 · 메뉴 지원 미확인' if key in ko else '한국어 지원 미확인'
 src='<a class="blue" href="'+sources[key]+'">운영자 안내 ↗</a>' if key in sources else ''
 return f'<div class="facts">{lang} · 공개 프로필 확인 {checks.get(key,"대기")}<br>{"현재 요금은 공개 자료에서 확인되지 않았습니다. " if fee=="요금 미확인" else ""}프로필 확인과 실제 작동 검증은 별개입니다.{src}</div>'
