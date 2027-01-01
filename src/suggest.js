// Town search dropdown, shared by settlements and streams (their build.py puts it in place of /*SUGGEST*/).
// Our own list, because the browser's built-in one (datalist) does not open everywhere, for example inside the Claude app.
// Nothing before two letters, then names that start with what was typed, then names with a later word that does, A to Z.
// The names stories have the same dropdown over their own files (src/nehorai/page.html, src/nehorai/shapes/page.html).
// suggest(input, ul, names, pick) returns best(): the exact name typed, or else the first suggestion, or ''.
function suggest(q,sl,names,pick){
 const nz=s=>s.replace(/[\u0591-\u05BD\u05BF-\u05C7'"\u05F3\u05F4\u2019`]/g,'').replace(/[\s\-\u05BE()]+/g,' ').trim().toLowerCase();
 const all=names.slice().sort((a,b)=>a.localeCompare(b,document.documentElement.lang)).map(n=>[n,nz(n)]);let at=-1;
 const match=()=>{const v=nz(q.value);if(v.length<2)return[];return all.filter(x=>x[1].startsWith(v)).concat(all.filter(x=>!x[1].startsWith(v)&&x[1].includes(' '+v))).map(x=>x[0])};
 const best=()=>{const v=q.value.trim(),z=nz(v);if(!z)return'';return(all.find(x=>x[0]===v)||all.find(x=>x[1]===z)||[match()[0]||''])[0]};
 const mark=i=>{const c=sl.children;if(c[at]){c[at].classList.remove('on');c[at].setAttribute('aria-selected','false')}at=i;if(c[at]){c[at].classList.add('on');c[at].setAttribute('aria-selected','true');c[at].scrollIntoView({block:'nearest'});q.setAttribute('aria-activedescendant',c[at].id)}else q.removeAttribute('aria-activedescendant')};
 const close=()=>{sl.hidden=true;q.setAttribute('aria-expanded','false');mark(-1)};
 const go=n=>{if(!n)return;q.value=n;close();q.blur();pick(n)};
 const open=()=>{const a=match();mark(-1);sl.textContent='';a.slice(0,150).forEach((n,i)=>{const o=document.createElement('li');o.textContent=n;o.id=sl.id+i;o.setAttribute('role','option');o.setAttribute('aria-selected','false');o.onclick=()=>go(n);sl.append(o)});sl.scrollTop=0;sl.hidden=!a.length;q.setAttribute('aria-expanded',String(!sl.hidden))};
 for(const [k,v] of [['role','combobox'],['aria-autocomplete','list'],['aria-expanded','false'],['aria-controls',sl.id]])q.setAttribute(k,v);sl.setAttribute('role','listbox');
 q.addEventListener('input',open);q.addEventListener('click',()=>{if(sl.hidden)open()});q.addEventListener('blur',close);sl.addEventListener('mousedown',e=>e.preventDefault());
 q.addEventListener('keydown',e=>{const n=sl.children.length;if(e.key==='Escape'&&!sl.hidden){e.preventDefault();close()}else if((e.key==='ArrowDown'||e.key==='ArrowUp')&&!sl.hidden&&n){e.preventDefault();mark(e.key==='ArrowDown'?(at+1)%n:at<=0?n-1:at-1)}else if(e.key==='Enter'&&!e.isComposing){e.preventDefault();go(!sl.hidden&&at>=0?sl.children[at].textContent:best())}});
 return{best,go}}
