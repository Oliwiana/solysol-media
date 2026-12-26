// Sol y Sól – reel_tablica runtime: układ tablicy, nitka, kamera, animacje, napisy.
// Wszystko jest czystą funkcją czasu: window.setT(t) rysuje klatkę dla sekundy t.
function INIT(){
const C=window.CFG, W=C.W, H=C.H;
const cl=x=>x<0?0:x>1?1:x;
const E=(a,d,t)=>{const x=cl((t-a)/d);return x*x*(3-2*x)};               // smoothstep
const EIO=(a,d,t)=>{const x=cl((t-a)/d);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}; // easeInOutCubic
const EO=(a,d,t)=>{const x=cl((t-a)/d);return 1-Math.pow(1-x,3)};
const BACK=(a,d,t)=>{const x=cl((t-a)/d);const c1=1.6,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
const board=$('board');
const ROT=[-2.4,2.1,-1.6,2.8,-3,1.4,-2,2.5];
const HC=C.HC; // ekranowa wysokość środka kadru (pomiędzy paskiem górnym a napisami)

// ---------- UKŁAD ----------
const mains=[]; let rows=[]; let row=null; let side=0; let y=C.y0; let mi=0;
for(const b of C.beats){
  if(b.k==='end') continue;
  const el=$(b.id); b.el=el;
  if(b.attach){
    const p=C.beats.find(q=>q.id===b.parent); if(!p||!p.box) continue;
    const sw=el.offsetWidth, sh=el.offsetHeight; let x,yy;
    const pk=(C.beats.find(q=>q.id===b.parent)||{}).k;
    const pos=b.pos||(b.k==='stamp'?(pk==='photo'||pk==='map'?['tr','ml','mr'][b.n%3]:'out'):(['bc','bl','br'][b.n%3]));
    const P=p.box;
    if(pos==='tr'){x=P.x+P.w-sw*0.85; yy=P.y+Math.min(P.h*0.12,60)}
    else if(pos==='tl'){x=P.x-sw*0.15; yy=P.y+P.h*0.1}
    else if(pos==='bl'){x=P.x-sw*0.12; yy=P.y+P.h-sh*1.1}
    else if(pos==='br'){x=P.x+P.w-sw*0.85; yy=P.y+P.h-sh*1.15}
    else if(pos==='out'){x=P.x+P.w-sw*0.62; yy=P.y-sh*0.42}
    else if(pos==='ml'){x=P.x+P.w*0.06; yy=P.y+P.h*0.42}
    else if(pos==='mr'){x=P.x+P.w*0.94-sw; yy=P.y+P.h*0.38}
    else if(pos==='c'){x=P.x+(P.w-sw)/2; yy=P.y+(P.h-sh)/2}
    else {x=P.x+(P.w-sw)/2+(b.n%2?90:-90); yy=P.y+P.h-sh*0.45} // bc – naklejka na dolnej krawędzi
    if(b.dx) x+=b.dx; if(b.dy) yy+=b.dy;
    x=Math.max(18,Math.min(W-sw-18,x));
    el.style.left=x+'px'; el.style.top=yy+'px';
    const r=b.rot!=null?b.rot:(b.k==='stamp'?(b.n%2?-9:11):(b.n%2?3:-4));
    el.dataset.rot=r;
    b.box={x,y:yy,w:sw,h:sh};
    if(p.row){p.row.bottom=Math.max(p.row.bottom,yy+sh);p.row.bb=uni(p.row.bb,b.box)}
    continue;
  }
  const w=el.offsetWidth, h=el.offsetHeight;
  const r=b.rot!=null?b.rot:ROT[mi%ROT.length]; mi++;
  let x,top;
  const canPair=row&&row.items.length===1&&!b.newrow&&row.items[0].pairable&&b.pairable&&(row.items[0].box.w+w+40<=W-60);
  if(canPair){
    const a=row.items[0]; const leftSide=a.box.x+a.box.w/2>W/2; // a stoi po prawej → nowy po lewej
    x=leftSide?Math.max(26,a.box.x-w-30):Math.min(W-w-26,a.box.x+a.box.w+30);
    top=row.top+(b.dy!=null?b.dy:70);
    row.items.push(b);
  } else {
    top=row?row.bottom+(b.gap!=null?b.gap:C.gap):y;
    if(w>=W-200) x=(W-w)/2;
    else { const m=40+((mi*37)%50); x=side?W-w-m:m; side^=1; }
    if(b.x!=null) x=b.x;
    row={top,bottom:top,items:[b],bb:null}; rows.push(row);
  }
  el.style.left=x+'px'; el.style.top=top+'px'; el.dataset.rot=r;
  b.box={x,y:top,w,h}; b.row=row;
  row.bottom=Math.max(row.bottom,top+h); row.bb=uni(row.bb,b.box);
  const rr=r*Math.PI/180, cx=x+w/2, cy=top+h/2, d=h/2-10;
  b.pin={x:cx+d*Math.sin(rr), y:cy-d*Math.cos(rr)};
  mains.push(b);
}
function uni(a,b){if(!a)return {x:b.x,y:b.y,w:b.w,h:b.h};const x=Math.min(a.x,b.x),y=Math.min(a.y,b.y);return {x,y,w:Math.max(a.x+a.w,b.x+b.w)-x,h:Math.max(a.y+a.h,b.y+b.h)-y}}
const BH=(rows.length?rows[rows.length-1].bottom:y)+1400;
board.style.height=BH+'px';

// ---------- NITKA ----------
const svg=$('threads'); svg.setAttribute('height',BH);
const TH=[];
for(let i=1;i<mains.length;i++){
  const a=mains[i-1].pin, b=mains[i].pin; const dx=b.x-a.x, dy=b.y-a.y;
  const L=Math.hypot(dx,dy), sag=Math.min(220,40+L*0.22);
  const d=`M${a.x} ${a.y} C ${a.x+dx*0.2} ${a.y+dy*0.35+sag}, ${a.x+dx*0.8} ${b.y-dy*0.1+sag*0.6}, ${b.x} ${b.y}`;
  const sh=document.createElementNS('http://www.w3.org/2000/svg','path'); sh.setAttribute('d',d); sh.setAttribute('class','ths'); sh.setAttribute('transform','translate(4,7)');
  const p=document.createElementNS('http://www.w3.org/2000/svg','path'); p.setAttribute('d',d); p.setAttribute('class','th');
  svg.appendChild(sh); svg.appendChild(p);
  const len=p.getTotalLength(); for(const q of [p,sh]){q.style.strokeDasharray=len;q.style.strokeDashoffset=len}
  TH.push({p,sh,len,t:mains[i].t});
}

// ---------- KAMERA ----------
const K=[];
const VIS=C.VIS; // wysokość widocznego pasa (px ekranu) między paskiem a napisami
for(const b of mains){
  if(b.row.items[0]!==b && b.row.items.length>1){ // druga w parze – kamera obejmuje cały rząd
    K.push(frame(b.row.bb,b.t-0.4,b.cam)); continue;
  }
  K.push(frame(b.row.items.length>1?b.box:b.row.bb,b.t-0.45,b.cam));
}
function frame(bb,t,cam){
  cam=cam||{};
  let z=Math.min(C.zmax,(W-170)/bb.w,(VIS)/(bb.h+40)); z=Math.max(C.zmin,z);
  if(cam.zoom) z*=cam.zoom;
  let cx=bb.x+bb.w/2; cx=W/2+(cx-W/2)*(bb.w*z>W*0.72?1:0.7);
  const visH=VIS/z; let cy=bb.h+40>visH? bb.y-20+visH/2 : bb.y+bb.h/2;
  return {t,cx,cy,z,d:cam.dur||0.75};
}
const END=C.endT;
if(mains.length){
  const last=rows[rows.length-1]; const zEnd=0.56;
  K.push({t:END-0.25,cx:W/2,cy:last.bottom-(H*0.55)/zEnd*0.5,z:zEnd,d:1.1});
}
const SHAKE=C.beats.filter(b=>b.k==='stamp').map(b=>b.t+0.18);
function cam(t){
  if(!K.length) return;
  let s={cx:K[0].cx,cy:K[0].cy,z:K[0].z};
  for(const k of K){ if(t<k.t) break; const e=EIO(k.t,k.d,t); s={cx:s.cx+(k.cx-s.cx)*e, cy:s.cy+(k.cy-s.cy)*e, z:s.z+(k.z-s.z)*e}; }
  const br=1+0.018*Math.sin(t*0.55); // „oddech” kamery
  let z=s.z*br, cx=s.cx+10*Math.sin(t*0.37), cy=s.cy+14*Math.sin(t*0.29+1);
  let sx=0,sy=0; for(const a of SHAKE){ if(t>a&&t<a+0.35){const k=1-(t-a)/0.35; sx+=Math.sin((t-a)*70)*9*k; sy+=Math.cos((t-a)*55)*7*k} }
  board.style.transform=`translate(${(W/2-cx*z+sx).toFixed(2)}px,${(HC-cy*z+sy).toFixed(2)}px) scale(${z.toFixed(4)})`;
}

// ---------- ELEMENTY ----------
const typ=(el,txt,a,dur,t,cursor=true)=>{ if(!el) return; const n=Math.floor(txt.length*cl((t-a)/dur)); const c=(cursor&&t>=a&&t<a+dur+0.5&&Math.floor(t*3.3)%2)?'▌':''; const s=t>=a?txt.slice(0,n):''; if(el._s!==s+c){el._s=s+c; el.textContent=s+c;} el.style.visibility=t>=a?'visible':'hidden' };
const tdur=s=>Math.min(1.6,Math.max(0.35,s.length*0.045));
function pinIn(el,t,a){ const p=el.querySelector(':scope>.pin'); if(!p) return; const k=EO(a+0.18,0.22,t); p.style.opacity=k; p.style.transform=`translateY(${(-26*(1-k)).toFixed(1)}px) scale(${(1.6-0.6*k).toFixed(3)})`; }
function popMain(b,t){
  const el=b.el, a=b.t, r=+el.dataset.rot;
  const k=EO(a,0.42,t), kb=BACK(a,0.5,t);
  el.style.opacity=cl((t-a)/0.18);
  const sc=1.18-0.18*kb, ry=-60*(1-k);
  el.style.transform=`translateY(${ry.toFixed(1)}px) rotate(${(r+(1-k)*(r>0?-5:5)).toFixed(2)}deg) scale(${sc.toFixed(4)})`;
  el.style.boxShadow=`${(6+10*(1-k)).toFixed(1)}px ${(14+30*(1-k)).toFixed(1)}px ${(28+30*(1-k)).toFixed(1)}px rgba(0,0,0,${(C.shadow*(0.6+0.4*k)).toFixed(2)})`;
  pinIn(el,t,a);
}
function popAttach(b,t){
  const el=b.el, a=b.t, r=+el.dataset.rot;
  if(b.k==='stamp'){ const k=EO(a,0.22,t); el.style.opacity=cl((t-a)/0.08)*0.95; el.style.transform=`rotate(${r}deg) scale(${(2.4-1.4*k).toFixed(3)})`; }
  else { const k=BACK(a,0.4,t); el.style.opacity=cl((t-a)/0.12); el.style.transform=`rotate(${r}deg) scale(${(0.3+0.7*k).toFixed(3)})`; el.style.clipPath=`inset(0 ${(100-100*EO(a,0.3,t)).toFixed(1)}% 0 0)`; }
}
const H_={};
H_.photo=(b,t)=>{ popMain(b,t); typ(b.el.querySelector('.cap'),b.cap||'',b.t+0.4,tdur(b.cap||''),t,false);
  const im=b.el.querySelector('img'); if(im){const k=cl((t-b.t)/4); im.style.transform=`scale(${(1.08-0.08*k).toFixed(4)})`; im.style.filter=C.photoFilter+` brightness(${(1.6-0.6*EO(b.t,0.5,t)).toFixed(3)})`;} };
H_.note=(b,t)=>{ popMain(b,t); typ(b.el.querySelector('.lab'),b.lab||'',b.t+0.25,Math.min(0.7,tdur(b.lab||'')),t,false); typ(b.el.querySelector('.txt'),b.text,b.tt,b.td,t); };
H_.counter=(b,t)=>{ popMain(b,t); const k=EO(b.tt,b.td,t); const v=b.from+(b.to-b.from)*k; const el=b.el.querySelector('.num');
  const s=fmt(t<b.tt?b.from:v,b.dec); if(el._s!==s){el._s=s;el.textContent=s;} el.style.color=k>=1?C.red:C.ink;
  const cells=b.el.querySelectorAll('.cell'); const n=cells.length; cells.forEach((c,i)=>{const a=b.tt+b.td*(i/n)*0.95; const q=E(a,0.15,t); c.style.opacity=q; c.style.transform=`scale(${q.toFixed(3)})`}); };
function fmt(v,dec){ const r=(dec?v.toFixed(dec):Math.round(v).toString()).replace('.',','); return Math.abs(v)<10000?r:r.replace(/\B(?=(\d{3})+(?!\d))/g,' ') }
H_.list=(b,t)=>{ popMain(b,t); b.items.forEach((it,i)=>{ const li=b.el.querySelector('#'+b.id+'i'+i); const a=it.t; li.style.opacity=cl((t-a)/0.15); li.style.transform=`translateX(${(-30*(1-EO(a,0.3,t))).toFixed(1)}px)`;
  typ(li.querySelector('.it'),it.text,a,Math.min(0.5,tdur(it.text)),t,false); const ck=li.querySelector('.ck path'); const L=60; ck.style.strokeDasharray=L; ck.style.strokeDashoffset=L*(1-EO(a+0.12,0.25,t)); }); };
H_.map=(b,t)=>{ popMain(b,t); const g=b.el;
  b.pins.forEach((p,i)=>{ const pe=g.querySelector('#'+b.id+'p'+i); const k=BACK(p.t,0.35,t); pe.style.opacity=cl((p.t-t)<0?1:0)*cl((t-p.t)/0.1); pe.setAttribute('transform',`translate(${p.x} ${p.y}) scale(${Math.max(0,k).toFixed(3)})`);
    typ(g.querySelector('#'+b.id+'l'+i),p.label,p.t+0.15,Math.min(0.6,tdur(p.label)),t,false); });
  (b.routes||[]).forEach((r,i)=>{ const pe=g.querySelector('#'+b.id+'r'+i); const k=EIO(r.t,0.7,t);
    pe.setAttribute('x2',(r.ax+(r.bx-r.ax)*k).toFixed(1)); pe.setAttribute('y2',(r.ay+(r.by-r.ay)*k).toFixed(1)); pe.style.opacity=t>=r.t?1:0;
    const lab=g.querySelector('#'+b.id+'rl'+i); if(lab){const q=BACK(r.t+0.5,0.35,t); lab.style.opacity=cl((t-r.t-0.5)/0.1); lab.setAttribute('transform',`translate(${r.mx} ${r.my}) rotate(-3) scale(${Math.max(0,q).toFixed(3)})`)} }); };
H_.timeline=(b,t)=>{ popMain(b,t); const ln=b.el.querySelector('.tl-line'); const k=EIO(b.t+0.2,Math.max(0.6,(b.items.length?b.items[b.items.length-1].t-b.t:1)),t); ln.style.transform=`scaleX(${k.toFixed(4)})`;
  b.items.forEach((it,i)=>{ const e=b.el.querySelector('#'+b.id+'i'+i); const q=BACK(it.t,0.4,t); e.style.opacity=cl((t-it.t)/0.12); e.style.transform=`translateX(-50%) rotate(${i%2?2:-2}deg) scale(${Math.max(0,q).toFixed(3)})`;
    typ(e.querySelector('.tl-lab'),it.label||'',it.t+0.2,Math.min(0.6,tdur(it.label||'')),t,false); }); };
H_.money=(b,t)=>{ popMain(b,t); b.el.querySelectorAll('.note-b').forEach((n,i)=>{const a=b.t+0.15+i*0.16; const k=BACK(a,0.35,t); n.style.opacity=cl((t-a)/0.1); n.style.transform=`rotate(${n.dataset.r}deg) translateY(${(-80*(1-EO(a,0.35,t))).toFixed(1)}px) scale(${Math.max(0,k).toFixed(3)})`});
  const hl=b.el.querySelector('.clip-h'); if(hl) typ(hl,b.headline||'',b.t+0.3,tdur(b.headline||''),t);
  const am=b.el.querySelector('.amount'); if(am){const a=b.amount_t; const k=BACK(a,0.4,t); am.style.opacity=cl((t-a)/0.1); am.style.transform=`rotate(-4deg) scale(${Math.max(0,k).toFixed(3)})`} };
H_.stamp=(b,t)=>popAttach(b,t);
H_.sticker=(b,t)=>popAttach(b,t);

// ---------- NAPISY ----------
const capEl=$('cap');
function caps(t){
  let p=null; for(const q of C.phrases){ if(t>=q[0][1]-0.06&&t<=q[q.length-1][2]+0.3) p=q; }
  if(!p||t<C.capFrom||t>END-0.05){ capEl.style.opacity=0; return }
  capEl.style.opacity=1;
  const key=p[0][1]+'|'+p.map(w=>t>=w[1]-0.03?1:0).join('');
  if(capEl._k!==key){capEl._k=key; capEl.innerHTML=p.map(w=>`<span class="${t>=w[1]-0.03?'on':''}">${w[0]}</span>`).join(' ');}
  const a=p[0][1]-0.06; const k=EO(a,0.16,t); capEl.style.transform=`translateX(-50%) scale(${(0.92+0.08*k).toFixed(3)})`;
}

// ---------- HAK + KONIEC ----------
const hook=$('hook');
(function fit(){const h1=document.querySelector('#hook h1'); if(!h1) return; let fs=parseFloat(getComputedStyle(h1).fontSize);
  const maxH=C.hookMaxH; for(let i=0;i<40;i++){ const wide=Math.max(...[...h1.querySelectorAll('.hw')].map(l=>l.offsetWidth)); if(h1.offsetHeight<=maxH&&wide<=W-128) break; fs-=4; h1.style.fontSize=fs+'px'; } })();
function hookF(t){
  if(!hook) return; const he=C.hookEnd;
  const out=EIO(he-0.05,0.45,t); hook.style.opacity=1-out; hook.style.transform=`translateY(${(-H*0.12*out).toFixed(1)}px)`;
  hook.style.display=t>he+0.5?'none':'block';
  const bg=$('hbg'); if(bg) bg.style.transform=`scale(${(1.04+0.05*cl(t/Math.max(1,he))).toFixed(4)})`;
  document.querySelectorAll('#hook .hw').forEach((w,i)=>{const a=0.05+i*0.07; const k=EO(a,0.3,t); w.style.opacity=t<=0?1:Math.max(0.0,k); w.style.transform=`translateY(${(30*(1-k)).toFixed(1)}px)`; if(t<=0.001){w.style.opacity=1;w.style.transform='none'}});
  const sc=$('hscrap'); if(sc){const k=BACK(0.15,0.5,t); sc.style.transform=`rotate(5deg) scale(${t<=0.001?1:(0.85+0.15*k).toFixed(3)})`}
}
const endEl=$('end'), dim=$('dim');
function endF(t){
  const k=E(END,0.45,t); dim.style.opacity=0.74*k; board.style.filter=k>0?`blur(${(5*k).toFixed(2)}px)`:'';
  endEl.style.opacity=k; endEl.style.transform=`translate(-50%,${(70*(1-EO(END,0.5,t))).toFixed(1)}px)`;
  const q=$('endq'); if(q){const a=END+0.5; const kk=BACK(a,0.45,t); q.style.opacity=cl((t-a)/0.12); q.style.transform=`rotate(-2deg) scale(${Math.max(0,kk).toFixed(3)})`}
  const ar=$('enda'); if(ar){ar.style.opacity=E(END+0.9,0.3,t); ar.style.transform=`translateY(${(10*Math.sin(t*6)).toFixed(1)}px)`}
}

window.setT=function(t){
  cam(t);
  for(const T of TH){ const k=EIO(T.t-0.55,0.5,t); const o=T.len*(1-k); T.p.style.strokeDashoffset=o; T.sh.style.strokeDashoffset=o; }
  for(const b of C.beats){ if(b.k==='end'||!b.el) continue; if(t<b.t-0.01){ if(b.el._h!==1){b.el.style.opacity=0;b.el._h=1;} continue; } b.el._h=0; H_[b.k](b,t); }
  caps(t); hookF(t); endF(t);
};
window.READY=true;
}
Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>{}))]).then(()=>document.fonts.ready).then(INIT);
