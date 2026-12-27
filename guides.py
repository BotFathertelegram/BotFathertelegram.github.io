def publish(page,bots,card,issue):
 def guide(path,title,desc,body):
  page('/'+path+'/',title+' | 텔레그램 봇',desc,f'<section class="paper guide"><a href="/">홈</a>　/　<a href="/tools/">무료 도구와 가이드</a><h1>{title}</h1><p>{desc}</p>{body}<div class="shortcuts"><a href="/create-bot/">봇 만들기</a><a href="/commands/">명령어</a><a href="/chat-id/">Chat ID 확인</a><a href="/bot-api/">API 예제</a></div></section>')
 def links(rows):
  return '<div class="grid">'+''.join(f'<a class="tile" href="/{u}/"><strong>{n} ↗</strong><p>{d}</p></a>' for u,n,d in rows)+'</div>'
 guide('tools','무료 도구와 제작 가이드','봇을 처음 만든다면 왼쪽 첫 단계부터 시작하세요. 도구에 실제 토큰을 입력할 필요가 없습니다.',links([
 ('create-bot','01　봇 만들기','생성부터 첫 메시지 전송까지'),('bots/botfather','02　봇파더 설정','소개와 명령어 메뉴 설정'),('bot-token','03　토큰 관리','환경변수 설정과 토큰 교체'),('chat-id','04　Chat ID 추출기','개인·그룹·채널 주소 확인'),('bot-api','05　API 코드 생성기','Python 메시지 전송 예제'),('commands','명령어 사전','한글 검색과 원클릭 복사'),('tools/json','JSON 정렬기','응답 데이터의 구조와 문법 확인'),('tools/link','봇 링크 생성기','사용자 이름으로 시작 링크 만들기')]))
 guide('create-bot','텔레그램 봇 만들기','봇파더에서 봇을 등록한 다음 내 계정으로 첫 알림을 받아 봅니다. 컴퓨터와 Python 3을 준비하세요.','''
 <h2>1. 봇 계정 만들기</h2><p><a href="https://t.me/BotFather">@BotFather</a>를 열고 시작을 누른 뒤 /newbot을 보내세요. 표시 이름은 ‘내 일정 알림’처럼 정합니다. 사용자 이름은 영문, 숫자, 밑줄로 구성하고 bot으로 끝내세요. 이미 등록된 이름이면 앞부분을 바꿔 다시 시도하세요.</p>
 <h2>2. 토큰 보관과 대화 시작</h2><p>발급받은 키를 <a href="/bot-token/">환경변수에 저장</a>하세요. 봇파더가 보내 준 새 봇 링크를 열고 시작을 누르세요. 사용자가 먼저 대화를 시작해야 봇이 개인 메시지를 보낼 수 있습니다.</p>
 <h2>3. 메시지 수신자 확인</h2><p>새 봇에 ‘테스트’를 보내고 <a href="/chat-id/">Chat ID 확인 예제</a>를 실행하세요. private으로 표시된 대화를 골라 숫자 ID를 복사하세요.</p>
 <h2>4. 첫 알림 전송</h2><p><a href="/bot-api/">API 코드 생성기</a>에 ID와 ‘알림 연결 완료’를 입력하고 코드를 실행하세요. 텔레그램에 문구가 도착하면 연결이 끝납니다. 매일 같은 시간에 받으려면 실행할 컴퓨터에서 작업 스케줄러로 프로그램을 예약하세요.</p>
 <a href="https://core.telegram.org/bots/tutorial">공식 튜토리얼 ↗</a>''')
 guide('bot-token','텔레그램 봇 토큰 발급·관리','토큰은 봇을 제어하는 비밀 키입니다. 사이트 입력란, 공개 저장소, 문의 글에 붙여 넣지 마세요.','''
 <h2>발급과 보관</h2><p>@BotFather에서 /newbot으로 새 봇을 만들거나 /token으로 기존 봇을 선택하세요. 다음 예시는 현재 터미널에서만 키를 사용합니다. 입력한 키가 명령 기록에 남지 않도록 숨김 입력을 사용합니다.</p>
 <h2>Windows PowerShell</h2><pre>$env:BOT_TOKEN = [System.Net.NetworkCredential]::new('', (Read-Host 'Token' -AsSecureString)).Password</pre>
 <h2>macOS · Linux (Bash)</h2><pre>read -rs BOT_TOKEN
export BOT_TOKEN</pre><p>같은 창에서 Python 코드를 실행하세요. 작업이 끝나면 창을 닫으세요.</p>
 <h2>키가 노출됐다면</h2><p>즉시 /revoke로 해당 봇의 키를 폐기하세요. 새 토큰으로 실행 환경을 갱신하고 봇을 재시작하세요. 이전 키가 남은 로그와 공개 게시물도 정리하세요.</p><a href="https://core.telegram.org/bots/features#botfather">공식 봇파더 안내 ↗</a>''')
 cmds='newbot 새 봇 생성|mybots 내 봇 목록과 설정|setname 표시 이름 변경|setdescription 대화 시작 전 설명|setabouttext 프로필 소개|setuserpic 프로필 사진|setcommands 명령어 메뉴 편집|setprivacy 그룹 메시지 수신 범위|setjoingroups 그룹 초대 허용 설정|setinline 인라인 검색 설정|token 토큰 발급|revoke 기존 토큰 무효화 · 실행 중인 봇 연결 중단 주의|deletebot 봇 영구 삭제 · 복구 불가'.split('|')
 guide('commands','텔레그램 봇파더 명령어 사전','명령어나 한글 기능을 검색하고 복사한 뒤 @BotFather 대화에서 사용하세요.','<input id="lookup" aria-label="명령어 검색" placeholder="예: 프로필, /newbot">'+''.join('<div class="cmd"><code>/'+k+'</code> '+v+'<button data-copy="/'+k+'">복사</button></div>' for k,v in [x.split(' ',1) for x in cmds])+'<p id="notice" role="status"></p><a href="https://t.me/BotFather">봇파더 열기 ↗</a>')
 def box(mode,button):
  return f'''<p>이 브라우저에서만 처리합니다. 토큰과 개인정보는 지우고 붙여 넣으세요.</p><textarea spellcheck="false" id="raw" autocomplete="off" aria-label="JSON 입력" placeholder="JSON 응답 붙여넣기"></textarea><button class="go" id="{mode}">{button}</button> <button id="sample">예제 넣기</button> <button id="clear">초기화</button><div id="result" role="status"></div><p id="notice" role="status"></p>'''
 guide('tools/json','JSON 정렬기','들여쓰기를 적용해 Telegram API 응답의 구조를 확인하세요. 큰 정수는 자바스크립트에서 반올림될 수 있습니다.',box('pretty','정렬하기'))
 guide('chat-id','텔레그램 Chat ID 확인','개인·그룹·채널의 업데이트 JSON에서 chat.id를 추출합니다. 발신자 번호인 from.id와 구분하세요.',box('extract','ID 추출')+'''
 <h2>응답을 가져오는 방법</h2><p>개인 대화는 시작 후 메시지를 보내세요. 그룹에서는 봇을 초대하고 /help@봇사용자이름을 보내세요. 채널은 봇을 관리자로 추가하고 새 글을 게시하세요. 그룹과 채널 ID 앞의 음수 부호를 유지하세요.</p>
 <p>새 테스트 봇으로 <a href="/bot-token/">BOT_TOKEN을 설정</a>한 뒤 아래 내용을 updates.py로 저장하고 같은 터미널에서 python updates.py를 실행하세요. 출력에는 대화 유형과 ID만 남습니다.</p><pre>import os, json, urllib.request
url = "https://api.telegram.org/bot" + os.environ["BOT_TOKEN"]
try:
    data = json.load(urllib.request.urlopen(url + "/getUpdates", timeout=15))
    chats = [v["chat"] for u in data["result"] for v in u.values()
             if isinstance(v, dict) and "chat" in v]
    print(json.dumps([dict(id=c["id"], type=c["type"]) for c in chats]))
except Exception:
    print("토큰, 웹훅 및 연결 상태를 확인하세요.")</pre>
 <p>빈 배열이면 새 메시지를 보내고 다시 실행하세요. 웹훅이 활성화된 봇은 getUpdates를 사용할 수 없습니다. 운영 중인 웹훅은 유지하고 기존 이벤트의 message.chat 또는 channel_post.chat을 확인하세요.</p><a href="https://core.telegram.org/bots/api#getupdates">getUpdates 공식 문서 ↗</a>''')
 guide('bot-api','텔레그램 Bot API 사용법과 코드 생성기','숫자 Chat ID와 메시지를 입력하면 Python 3 표준 라이브러리로 실행하는 sendMessage 코드를 만듭니다. 이 페이지에서는 발송하지 않습니다.','''
 <input id="cid" aria-label="숫자 Chat ID" placeholder="숫자 Chat ID"><textarea id="msg" aria-label="전송 문구" maxlength="4096" placeholder="전송 문구"></textarea><button class="go" id="codegen">Python 코드 생성</button><div id="result" role="status"></div><p id="notice" role="status"></p>
 <h2>실행과 오류 해결</h2><p>생성한 코드를 send.py로 저장하고 <a href="/bot-token/">BOT_TOKEN을 설정</a>한 창에서 python send.py를 실행하세요. 400이면 대상 ID를, 401이면 토큰을, 403이면 봇 차단 여부와 게시 권한을 확인하세요.</p><a href="https://core.telegram.org/bots/api#sendmessage">sendMessage 공식 문서 ↗</a>''')
 guide('tools/link','텔레그램 봇 링크 생성기','공개 사용자 이름과 선택적인 시작 값을 입력하세요. 링크에 비밀번호나 개인정보를 넣지 마세요.','<input id="username" aria-label="봇 사용자 이름" placeholder="@ExampleBot"><input id="start" aria-label="시작 값" placeholder="시작 값 (선택) 예: newsletter"><button id="linkgen" class="go">링크 생성</button><div id="result" role="status"></div><p id="notice" role="status"></p>')
 guide('recommended','목적별 텔레그램 봇 추천','사용할 상황에 맞춰 두 가지 도구의 기능을 비교해 보세요. 편집자가 고른 조합입니다.',''.join('<h2>'+name+'</h2><p>'+why+'</p><div class="grid">'+card(bots[i])+card(bots[j])+'</div>' for name,why,i,j in [
 ('새 글과 일정 알림','새 글이 올라오면 Feed Reader, 지정한 시간에 알림이 필요하면 Skeddy를 선택하세요.',3,5),('그룹 운영','규칙 안내에는 Rose, 신규 가입자 확인에는 Shieldy를 검토하세요.',4,28),('모임과 수업','의견을 모을 때는 VoteBot, 정답이 있는 평가에는 Quiz Bot이 적합합니다.',6,1),('채널 발행','게시물을 꾸밀 때는 Controller Bot, 긴 글을 별도 페이지로 공유할 때는 Telegraph를 확인하세요.',11,26)]))
 guide('submit','봇 등록 및 정보 신고','GitHub 공개 이슈로 접수합니다. 로그인 후 작성 내용을 검토하고 직접 제출하세요. 개인정보, 토큰, 비공개 초대 링크는 제외하세요.',f'''<select id="kind" aria-label="요청 유형"><option>신규 봇 등록</option><option>정보 수정</option><option>작동 오류 신고</option><option>사칭·스팸 신고</option></select><input id="handle" aria-label="공개 사용자 이름" placeholder="@BotFather"><a class="go" id="submitBot" href="{issue}" target="_blank" rel="noopener noreferrer">GitHub 작성 화면 열기 ↗</a><p role="status" id="notice"></p>''')
