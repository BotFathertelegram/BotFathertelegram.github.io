const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)]
let saved=new Set()
try{saved=new Set(JSON.parse(localStorage.getItem('bot-hearts')||'[]'))}catch{}
const cards=all('article'), q=$('input[type=search]'),cat=$('#cat'),fee=$('#fee'),sort=$('#sort')
function render(){
 for(const h of all('[data-id]')){
 const on=saved.has(h.dataset.id)
 h.textContent=on?'♥':'♡'
 h.setAttribute('aria-pressed',on)
 }
 if(!q)return
 const norm=x=>x.toLowerCase().replace(/[\s@·]/g,'')
 const key=norm(q.value)
 $('#globalLink').href='/explore/?q='+encodeURIComponent(q.value)
 const onlyKo=$('#korean')?.getAttribute?.('aria-pressed')==='true'
 let count=0
 for(const el of cards){
 const d=el.dataset
 el.hidden=!!((onlyKo&&!el.querySelector('.ko'))||(location.pathname.startsWith('/favorites')&&!saved.has(d.key))||(cat.value&&cat.value!==d.cat)||(fee.value&&fee.value!==d.price)||!norm(el.textContent).includes(key))
 if(!el.hidden)count++
 }
 $('#total').textContent=count
 $('#empty').hidden=count>0
}
for(const h of all('[data-id]'))h.onclick=()=>{
 const k=h.dataset.id
 if(saved.has(k))saved.delete(k);else saved.add(k)
 try{localStorage.setItem('bot-hearts',JSON.stringify([...saved]))}catch{alert('브라우저 저장소를 사용할 수 없어 이 화면에서만 유지됩니다.')}
 render()
}
if(q){
 const korean=$('#korean')
 korean.onclick=()=>{korean.setAttribute('aria-pressed',korean.getAttribute('aria-pressed')!=='true');render()}
 $('#resetAll').onclick=()=>{korean.setAttribute('aria-pressed','false');q.value=fee.value=cat.value='';sort.selectedIndex=0;sort.onchange();render()}
 q.oninput=cat.onchange=fee.onchange=render
 sort.onchange=()=>{for(const el of sort.selectedIndex===2?[...cards].sort((a,b)=>b.dataset.order-a.dataset.order):sort.selectedIndex?[...cards].sort((a,b)=>a.dataset.name.localeCompare(b.dataset.name)):cards)$('.grid').append(el)}
 for(const t of all('.tags button'))t.onclick=()=>{
 if(location.pathname!='/'){location.href='/?q='+encodeURIComponent(t.textContent);return}
 korean.setAttribute('aria-pressed','false');q.value=t.textContent;cat.value=fee.value='';render();q.focus()
 }
 q.value=new URLSearchParams(location.search).get('q')||''
}
window.onpageshow=()=>{try{saved=new Set(JSON.parse(localStorage.getItem('bot-hearts')||'[]'))}catch{}render()}
render()
if(q){
 q.addEventListener('keydown',e=>{
  if(e.key==='Enter'&&!e.isComposing&&q.value.trim()){e.preventDefault();location.href='/explore/?q='+encodeURIComponent(q.value.trim())}
 })
}
