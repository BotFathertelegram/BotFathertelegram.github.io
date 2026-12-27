(()=>{
const revision='?v='+Math.floor(Date.now()/3600000)
const get=id=>document.getElementById(id),q=get('findBot'),group=get('group'),lang=get('lang'),rank=location.pathname.startsWith('/ranking/'),params=new URLSearchParams(location.search)
let photos={};fetch('/photos.json'+revision,{cache:'no-cache'}).then(r=>r.json()).then(data=>{photos=data;if(rows.length)render()}).catch(()=>{})
const make=(tag,text)=>{const node=document.createElement(tag);node.textContent=text;return node}
let page=0,rows=[]
q.value=params.get('q')||''
group.value=params.get('cat')||''
if(group.selectedIndex<0)group.selectedIndex=0
function render(){
 const key=q.value.trim().toLowerCase().replace(/^@/,'')
 let prev=null,n=0
 const list=rows.filter(r=>!group.value||r[3]===group.value).map((r,i)=>{
 if(prev!==r[2])n=i+1
 prev=r[2];return [r,n]
 }).filter(([[u,name,m,c,date,ko,guide]])=>(lang.value==='ko'?ko:lang.value==='guide'?guide:true)&&(name+' '+u+' '+c).toLowerCase().includes(key))
 const size=Math.max(1,Math.ceil(list.length/25)),box=get('entries')
 get('resultCount').textContent=list.length?list.length.toLocaleString('ko-KR')+'개 · 월간 이용자 많은 순':'검색 결과가 없습니다. 이름이나 분류를 변경하세요.'
 box.replaceChildren()
 for(const [[u,name,m,c,date,ko,guide],pos] of list.slice(page*25,page*25+25)){
 const link=make('a',''),div=make('div',name+(guide?'':' ↗'))
 link.className='entry'
 link.href=guide?'/bots/'+u.toLowerCase()+'/':'https://t.me/'+u
 if(!guide){link.target='_blank';link.rel='noopener noreferrer'}
 const picture=photos[u.toLowerCase()];if(picture){const img=document.createElement('img');img.alt='';img.loading='lazy';img.referrerPolicy='no-referrer';img.onerror=()=>img.remove();img.src=picture;div.prepend(img)}
 div.append(make('small','@'+u+' · '+c+(guide?' · 가이드':'')+(ko?' · 한글 소개':'')))
 const val=make('strong',m?m.toLocaleString('ko-KR')+'명':'미공개')
 val.append(make('small',date))
 link.append(make('b',m?pos:'–'),div,val);box.append(link)
 }
 get('current').textContent=(page+1)+' / '+size
 get('prevPage').disabled=page===0;get('nextPage').disabled=page+1>=size
}
fetch('/index-data.json'+revision,{cache:'no-cache'}).then(r=>r.json()).then(data=>{
 const summary=document.querySelector('.explore h1 + p')
 if(summary)summary.textContent=rank?'공개 프로필 '+data.length.toLocaleString('ko-KR')+'개 중 월간 이용자 수가 표시된 '+data.filter(r=>r[2]).length.toLocaleString('ko-KR')+'개를 비교합니다.':'공개 프로필 '+data.length.toLocaleString('ko-KR')+'개를 검색하고 한국어 이용 가이드가 있는 봇을 골라보세요.'
 rows=data.filter(r=>!rank||r[2])
 q.oninput=lang.onchange=group.onchange=()=>{page=0;render()}
 for(const [id,d] of [['prevPage',-1],['nextPage',1]])get(id).onclick=()=>{page+=d;render();q.scrollIntoView({block:'center'})}
 render()
}).catch(()=>{get('resultCount').textContent='전체 목록을 불러오지 못해 미리보기만 표시합니다.'})
})()
