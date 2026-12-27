(()=>{
const el=id=>document.getElementById(id), out=el('result')
const on=(id,fn)=>{if(el(id))el(id).onclick=fn}
const note=t=>el('notice').textContent=t
function show(value,desc=''){
 const row=document.createElement('div'), pre=document.createElement('pre'),btn=document.createElement('button')
 pre.textContent=value
 btn.dataset.copy=value;btn.textContent='복사'
 row.append(desc,pre,btn);out.append(row)
}
document.addEventListener('click',async e=>{
 const v=e.target.dataset.copy
 if(v)try{await navigator.clipboard.writeText(v);note('복사했습니다.')}catch{note('직접 선택해 복사하세요.')}
})
if(el('lookup'))el('lookup').oninput=e=>{
 const rows=[...document.querySelectorAll('.cmd')]
 for(const row of rows)row.hidden=!row.textContent.toLowerCase().includes(e.target.value.trim().toLowerCase())
 note(rows.every(x=>x.hidden)?'검색 결과가 없습니다.':'')
}
const token=/\d{6,}:[\w-]{25,}/
function read(pretty){
 out.replaceChildren();note('')
 const text=el('raw').value
 if(token.test(text))return note('토큰으로 보이는 문자열을 제거하세요.')
 try{
 const obj=JSON.parse(text)
 if(pretty)return show(JSON.stringify(obj,null,2))
 const list=obj?.result??obj,seen=new Set()
 for(const entry of Array.isArray(list)?list:[list]){
 const choices=[entry?.chat,entry?.message?.chat,entry?.edited_message?.chat,entry?.channel_post?.chat,entry?.edited_channel_post?.chat,entry?.callback_query?.message?.chat,entry?.my_chat_member?.chat,entry?.chat_member?.chat,entry?.chat_join_request?.chat,entry]
 for(const c of choices){
 const id=String(c?.id)
 if(!['private','group','supergroup','channel'].includes(c?.type)||!valid(id)||seen.has(id))continue
 seen.add(id);show(id,c.type)
 }}
 if(!seen.size)note('대화 ID가 없습니다. 새 메시지를 보낸 후 chat.id와 type이 있는지 확인하세요.')
 }catch{note('JSON 형식에 오류가 있습니다. 따옴표와 괄호를 확인하세요.')}
}
function valid(id){return /^-?[1-9]\d*$/.test(id)&&Number.isSafeInteger(Number(id))}
on('extract',()=>read(false));on('pretty',()=>read(true))
on('clear',()=>{el('raw').value='';out.replaceChildren();note('')})
on('sample',()=>{el('clear').click();el('raw').value=JSON.stringify({result:[{message:{from:{id:77},chat:{id:101,type:'private'}}},{message:{chat:{id:-202,type:'group'}}},{channel_post:{chat:{id:-100303,type:'channel'}}}]},null,2)})
on('codegen',()=>{
 const id=el('cid').value.trim(),msg=el('msg').value
 out.replaceChildren();note('')
 if(!valid(id)||!msg.trim()||token.test(msg))return note('숫자 ID와 토큰을 제외한 문구를 입력하세요.')
 show('import json, os, urllib.request, urllib.error\nurl = "https://api.telegram.org/bot" + os.environ["BOT_TOKEN"] + "/sendMessage"\nbody = json.dumps('+JSON.stringify({chat_id:id,text:msg})+').encode()\nreq = urllib.request.Request(url, body, {"Content-Type": "application/json"})\ntry:\n    with urllib.request.urlopen(req, timeout=15) as res:\n        print(json.load(res)["ok"])\nexcept urllib.error.HTTPError as err:\n    print("HTTP", err.code)\nexcept Exception:\n    print("연결 상태를 확인하세요.")')
})
const handle=s=>s.trim().replace(/^@/,'')
const ok=s=>/^[a-z][a-z0-9_]{2,31}$/i.test(s)
on('linkgen',()=>{
 const u=handle(el('username').value),v=el('start').value.trim()
 out.replaceChildren();note('')
 if(!ok(u)||!/^[a-zA-Z0-9_-]{0,64}$/.test(v))return note('사용자 이름과 시작 값(영문·숫자·밑줄·하이픈 64자 이내)을 확인하세요.')
 show('https://t.me/'+u+(v?'?start='+v:''))
})
if(el('handle')){
 const bot=new URLSearchParams(location.search).get('bot')
 if(bot&&ok(bot)){el('handle').value='@'+bot;el('kind').selectedIndex=1}
 const a=el('submitBot'),base=a.href
 a.onclick=e=>{
 const u=handle(el('handle').value)
 if(!ok(u)){e.preventDefault();return note('공개 사용자 이름을 확인하세요.')}
 note('');a.href=base+'?'+new URLSearchParams({title:'['+el('kind').value+'] @'+u,body:'https://t.me/'+u+'\n\n공개적으로 확인 가능한 기능 또는 수정 사유를 적어 주세요. 개인정보와 토큰은 제외하세요.'})
 }}
})()
