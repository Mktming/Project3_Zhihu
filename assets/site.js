"use strict";
const $ = q => document.querySelector(q);
const all = q => Array.from(document.querySelectorAll(q));
const nav = $('#nav'), menu = $('#navtoggle'), drawer = $('#directory');
function openMenu(value) {
  nav.classList.toggle('open', value);
  menu.setAttribute('aria-expanded', value);
  menu.querySelector('use').setAttribute('href', value?'#i-close':'#i-menu');
}
function openToc(value) {
  document.body.classList.toggle('drawer', value);
  drawer.setAttribute('aria-expanded',value);
  $('#shade').hidden=!value;
  if(value){openMenu(false);$('#tocclose').focus()} 
}
menu.onclick = () => openMenu(!nav.classList.contains('open'));
drawer.onclick = () => openToc(true);
$('#tocclose').onclick=$('#shade').onclick=()=>{openToc(false);drawer.focus()};
$('#toc nav').addEventListener('click',()=>openToc(false));
document.addEventListener('click',event=>{if(!menu.contains(event.target)) openMenu(false)});
document.addEventListener('keydown',event=>{
  if(event.key==='Escape'){openMenu(false);if(document.body.classList.contains('drawer')){openToc(false);drawer.focus()}}
  if(event.key==='Tab' && document.body.classList.contains('drawer')){
    let first=$('#tocclose'),last=all('#toc nav a').at(-1);
    if(event.shiftKey&&document.activeElement===first){event.preventDefault();last.focus()}
    if(!event.shiftKey&&document.activeElement===last){event.preventDefault();first.focus()}
  }
});
const tocLinks=all('#toc a'), anchors=tocLinks.map(a=>$(a.hash)), topLinks=all('#nav a[href^="#"]');
let active, waiting=false;
function follow(){
  waiting=false;
  const root=document.documentElement;
  const range=root.scrollHeight-innerHeight;
  const pos=scrollY/Math.max(1,range);
  $('#progress').style.width=Math.max(0,Math.min(100,100*pos))+'%';
  $('.back').hidden=scrollY<550;
  const edge=innerWidth<=900?142:122;
  let index=0;
  for(let i=0;i<anchors.length;i++) if(anchors[i].getBoundingClientRect().top<=edge)index=i;
  if(pos>=.999)index=anchors.length-1;
  const a=tocLinks[index];
  if(active===a)return;
  active=a;
  tocLinks.forEach(t=>{t.classList.toggle('on',t===a);if(t===a)t.setAttribute('aria-current','location');else t.removeAttribute('aria-current')});
  $('#now').textContent=a.textContent;
  const name=['#resources','#ai','#backtest'].includes(a.hash)?a.hash:'#abstract';
  topLinks.forEach(t=>t.classList.toggle('current',t.hash===name));
  const rail=$('#toc');
  if(rail.offsetHeight && !rail.matches(':hover')){
    if(a.offsetTop+a.offsetHeight>rail.scrollTop+rail.clientHeight-10 || a.offsetTop<rail.scrollTop+4)
      rail.scrollTop=Math.max(0,a.offsetTop-rail.clientHeight*.35);
    if(index===0)rail.scrollTop=0;
  }
}
function repaint(){if(!waiting){waiting=true;requestAnimationFrame(follow)}}
addEventListener('scroll',repaint,{passive:true});
addEventListener('resize',()=>{if(innerWidth>900){openToc(false);openMenu(false)}repaint()});
addEventListener('pageshow',repaint); follow();
let noteTimer;
function notify(text){let note=$('#note');note.hidden=false;note.textContent=text;clearTimeout(noteTimer);noteTimer=setTimeout(()=>note.hidden=true,2100)}
let large=false;
$('#size').onclick=()=>{
  large=!large;
  document.documentElement.style.setProperty('--body',large?'20px':'');
  $('#size span').textContent=large?'−':'+';
  $('#size').setAttribute('aria-pressed',large);
  notify(large?'已放大正文':'已恢复默认字号');repaint();
};
$('#copy').onclick=async()=>{
  const u=new URL(location.href);u.hash=active.hash;
  try{await navigator.clipboard.writeText(u.toString());notify('已复制章节链接')}
  catch{prompt('复制章节链接',u.toString())}
};
const plot=$('#plot'),prices=JSON.parse(plot.dataset.series),tip=$('#price-tip'),cursor=$('#cursor');
let point=prices.length-1;
const percentage=n=>(n>0?'+':'')+n.toFixed(2).replace('-','−')+'%';
function inspect(i){
  point=Math.max(0,Math.min(prices.length-1,i));
  const row=prices[point], x=52+445*point/17;
  cursor.setAttribute('visibility','visible');cursor.setAttribute('transform','translate('+x+',0)');
  all('#cursor circle').forEach((c,j)=>c.setAttribute('cy',109-row[j+1]*3.55));
  tip.replaceChildren();
  const date=document.createElement('b');date.textContent='2026/'+row[0];tip.append(date);
  ['ZH','KWEB','SGOV'].forEach((label,k)=>{
    const line=document.createElement('span'),v=document.createElement('b');
    v.textContent=percentage(row[k+1]);line.append(label,v);tip.append(line);
  });
  tip.hidden=false;tip.style.left=x>263?'1%':'auto';tip.style.right=x>263?'auto':'1%';
}
function at(e){const r=plot.getBoundingClientRect();inspect(Math.round((((e.clientX-r.left)*524/r.width)-52)*17/445))}
function hide(){tip.hidden=true;cursor.setAttribute('visibility','hidden')}
plot.onpointermove=at;plot.onpointerdown=at;plot.onpointerleave=e=>{if(e.pointerType==='mouse')hide()};
plot.onblur=hide;
plot.onkeydown=e=>{if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();inspect(point+(e.key==='ArrowRight'?1:-1))}if(e.key==='Escape')hide()};
document.addEventListener('pointerdown',e=>{if(!plot.contains(e.target))hide()});
const result=JSON.parse($('#compare').dataset.rows);
function update(){
  const selected=result.filter(r=>r[0]===$('#entry').value&&r[3]===$('#fees').value);
  $('#period').textContent=selected[0][2]+' 个日收益';
  const tbody=$('#compare tbody');tbody.replaceChildren();
  selected.forEach(r=>{const row=tbody.insertRow();
    [r[4],r[5],percentage(Number(r[6])*100).replace('+',''),percentage(Number(r[7])*100)].forEach(t=>row.insertCell().textContent=t);
  })
}
$('#fees').onchange=$('#entry').onchange=update;update();
const viewer=$('#viewer'),stage=$('#stage'),image=$('#stage img'),figs=all('.enlarge img');
let which=0,scale=1;
function resize(){
  const fit=Math.min(stage.clientWidth/image.naturalWidth,stage.clientHeight/image.naturalHeight);
  const w=image.naturalWidth*fit*scale;
  if(w>0)image.style.width=w+'px';
}
function show(i){
  which=(i+figs.length)%figs.length;scale=1;
  if(!viewer.open)viewer.showModal();
  let src=figs[which];
  image.alt=src.alt;image.style.width='';image.onload=()=>{resize();stage.scrollTo(0,0)};
  image.src=src.src;
  $('#imgname').textContent=src.alt.replace(/　\d+$/,'');$('#counter').textContent=(which+1)+' / '+figs.length;
  $('#dismiss').focus();
}
function zoom(factor){
  let old=scale;scale=Math.max(1,Math.min(6,scale*factor));
  let x=(stage.scrollLeft+stage.clientWidth/2)/Math.max(image.clientWidth,stage.clientWidth);
  let y=(stage.scrollTop+stage.clientHeight/2)/Math.max(image.clientHeight,stage.clientHeight);
  resize();
  if(old!==scale)stage.scrollTo(x*image.clientWidth-stage.clientWidth/2,y*image.clientHeight-stage.clientHeight/2);
}
figs.forEach((f,i)=>f.closest('a').onclick=e=>{if(!e.metaKey&&!e.ctrlKey&&viewer.showModal){e.preventDefault();show(i)}});
$('#dismiss').onclick=()=>viewer.close();$('#previous').onclick=()=>show(which-1);$('#next').onclick=()=>show(which+1);
$('#zoomin').onclick=()=>zoom(1.5);$('#zoomout').onclick=()=>zoom(1/1.5);
stage.onclick=e=>{if(e.target===stage)viewer.close();else zoom(scale>1?1/scale:2)};
viewer.onkeydown=e=>{if(e.key==='ArrowRight')show(which+1);if(e.key==='ArrowLeft')show(which-1);if(e.key==='+')zoom(1.5);if(e.key==='-')zoom(1/1.5)};
addEventListener('resize',()=>{if(viewer.open)resize()});

