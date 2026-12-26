# Tablica – wariant JASNY (kremowe tło) – adaptacja _tools/tablica/board.py + page.py
# Ta sama mechanika: elementy przypinane po kolei, czerwona nitka, kamera za historią, napisy słowo po słowie.
import json, os, re, html, subprocess
from PIL import Image, ImageEnhance
B = '/home/claude/solysol-media/_photos/commons/'
F = 'file:///home/claude/tools/node_modules/@fontsource'
SP = 1.15
NAVY = '#0A1230'; GOLD = '#C9A24A'; RED = '#c0281b'

def nz(x): return re.sub(r'[^\wąćęłńóśźżÁáÓóÍíÑñéÉ]', '', x.lower())

def load(trfile, repl):
    W = [w for w in json.load(open(trfile))['words'] if w['type'] == 'word']
    RAW = [(w['text'], round(w['start'] / SP, 3), round(w['end'] / SP, 3)) for w in W]
    # napisy: bez myślników, z podmianą liczebników na cyfry
    toks = [r for r in RAW if r[0] not in ('–', '-')]
    out = []; i = 0
    keys = sorted(repl.items(), key=lambda kv: -len(kv[0].split()))
    while i < len(toks):
        hit = None
        for k, v in keys:
            n = len(k.split())
            seg = toks[i:i + n]
            if len(seg) == n and [nz(s[0]) for s in seg] == [nz(x) for x in k.split()]:
                tail = re.sub(r'^.*?([.,?!:…]*)$', r'\1', seg[-1][0])
                hit = (v + tail, seg[0][1], seg[-1][2], n); break
        if hit: out.append(hit[:3]); i += hit[3]
        else: out.append(toks[i]); i += 1
    return RAW, out

def wt(RAW, word, after=0.0, end=False):
    k = nz(word)
    for d, a, b in RAW:
        if a >= after - 0.01 and nz(d).startswith(k): return b if end else a
    raise Exception('no word ' + word)

def caps(T):
    out = []; cur = []
    for d, a, b in T:
        cur.append([d, a, b])
        if len(' '.join(c[0] for c in cur)) > 20 or re.search(r'[.?!:]$', d): out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def prep(f, out, color=True):
    im = Image.open(B + f + '.jpg').convert('RGB'); W, H = im.size; r = 4 / 3
    if W / H > r: nw = int(H * r); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else: nh = int(W / r); top = int((H - nh) * 0.4); im = im.crop((0, top, W, top + nh))
    im = im.resize((960, 720), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.08); im = ImageEnhance.Contrast(im).enhance(1.05)
    im.save(out, quality=86)

def cred(f):
    d, fn = f.split('/')
    for c in json.load(open(B + d + '/credits.json')):
        if c['file'] == fn + '.jpg':
            a = re.sub(r'<[^>]+>', '', c['author'].split('\n')[0]).replace('This Photo was taken by ', '').strip()[:40]
            return dict(author=a, license=c['license'], file=f)
    return dict(author='?', license='?', file=f)

def build(beats, outdir, Wd=1080):
    els = []; strings = []; cams = []; js = []; creds = []
    y = 300; side = 0; prev = None; last = (100, 300, 860, 300)
    for i, b in enumerate(beats):
        t = b['t']; k = b['k']; eid = f'e{i}'
        if k == 'head':
            fs = b.get('fs', 112)
            els.append(f'<div class=e id={eid}a style="left:120px;right:90px;top:{y}px;font-family:A;color:{NAVY};font-size:{fs}px;line-height:1.02;text-transform:uppercase"></div>'
                       f'<div class=e id={eid}b style="left:124px;top:{y + int(fs * 1.02 * b.get("lines", 1)) + 24}px;font-family:PF;font-style:italic;color:{GOLD};font-size:64px"></div>')
            js.append(f"typ('{eid}a',{json.dumps(b['a'])},{t},{b.get('da', 0.5)},t,0);typ('{eid}b',{json.dumps(b.get('b', ''))},{b.get('tb', t + 0.7)},0.5,t,0);")
            hh = int(fs * 1.02 * b.get('lines', 1)) + 120
            cams.append((t - 0.3, y + hh / 2 + b.get('camoff', 200))); prev = (Wd // 2, y + hh); last = (70, y, 940, hh); y += hh + 110; continue
        if k in ('photo', 'note', 'dark', 'list', 'count', 'rank', 'clip'):
            if k == 'photo': w = b.get('w', 820)
            elif k == 'rank': w = 620
            else: w = b.get('w', 880)
            x = b.get('x', (110 if side == 0 else Wd - w - 110) if k in ('photo', 'rank') else (Wd - w) // 2)
            rot = b.get('rot', (-2.2 if side == 0 else 2.2)); side ^= 1
            pad = '44px 50px'
            if k == 'photo':
                fn = f'p{i}.jpg'; prep(b['f'], f'{outdir}/img/{fn}'); creds.append(cred(b['f']))
                h = int((w - 52) * 0.75) + 26 + 96
                inner = f'<img src="img/{fn}" style="width:100%;display:block"><div class=pc>{html.escape(b["cap"])}</div>'
                pad = '26px 26px 96px'
            elif k == 'list':
                h = 150 + len(b['items']) * 92
                inner = f'<div style="font-family:M;font-weight:800;font-size:38px;letter-spacing:.12em;color:{GOLD}">{b["title"]}</div>' + ''.join(
                    f'<div class=li id={eid}l{j} style="opacity:0"><span style="color:{RED if n.startswith("✗") else "#1f7a3a" if n.startswith("✓") else GOLD}">{n[0] if n[0] in "✓✗" else "●"}</span> {html.escape(n[1:].strip() if n[0] in "✓✗" else n)}</div>' for j, (n, _) in enumerate(b['items']))
                for j, (n, tt) in enumerate(b['items']): js.append(f"pop('{eid}l{j}',{tt},t,1.4);")
            elif k == 'count':
                h = 400
                inner = (f'<div style="font-family:M;font-weight:800;font-size:36px;letter-spacing:.12em;color:{GOLD}">{html.escape(b["title"])}</div>'
                         f'<div id={eid}n style="font-family:A;font-size:{b.get("fs", 190)}px;line-height:1;color:{NAVY};margin-top:18px">0</div>'
                         f'<div style="font-family:T;font-size:44px;margin-top:6px">{html.escape(b.get("unit", ""))}</div>')
                a0, a1 = b.get('from', b.get('from_', 0)), b['n']; dur = b.get('dur', 1.4)
                js.append(f"{{const k=E({t + 0.25},{dur},t);const v=Math.round({a0}+({a1}-{a0})*k);document.getElementById('{eid}n').textContent={'String(v)' if b.get('plain') else 'v.toLocaleString(\"pl-PL\").replace(/\\u00a0/g,\" \")'};}}")
            elif k == 'rank':
                h = 330
                inner = (f'<div style="display:flex;align-items:center;gap:34px"><div id={eid}c style="flex:none;width:220px;height:220px;border-radius:50%;background:{NAVY};color:{GOLD};display:flex;align-items:center;justify-content:center;font-family:PF;font-weight:900;font-size:130px;line-height:1">{b["n"]}</div>'
                         f'<div style="font-family:M;font-weight:800;font-size:34px;letter-spacing:.14em;color:{NAVY};line-height:1.3">NUMER<br><span style="font-family:PF;font-style:italic;font-weight:700;letter-spacing:0;font-size:46px;color:{GOLD}">{html.escape(b.get("lab", ""))}</span></div></div>')
                pad = '40px 44px'
            elif k == 'clip':
                h = b.get('h', 360)
                inner = (f'<div style="font-family:PF;font-weight:900;font-size:30px;letter-spacing:.2em;border-bottom:3px double {NAVY};padding-bottom:10px">{html.escape(b.get("mast", "PRASA"))}</div>'
                         f'<div id={eid}q style="font-family:PF;font-weight:700;font-size:{b.get("fs", 62)}px;line-height:1.12;margin-top:20px;min-height:60px"></div>')
                js.append(f"typ('{eid}q',{json.dumps(b['text'])},{b.get('tt', t + 0.3)},{b.get('td', 1.2)},t,1);")
            else:
                h = b.get('h', 300)
                lab = f'<div style="font-family:M;font-weight:700;font-size:32px;letter-spacing:.06em;opacity:.8">{html.escape(b.get("lab", ""))}</div>' if b.get('lab') else ''
                inner = lab + f'<div id={eid}q style="font-size:{b.get("fs", 58)}px;line-height:1.2;margin-top:14px;min-height:60px"></div>'
                js.append(f"typ('{eid}q',{json.dumps(b['text'])},{b.get('tt', t + 0.3)},{b.get('td', 1.2)},t,1);")
            cls = {'dark': 'paper dark', 'clip': 'paper clip'}.get(k, 'paper')
            els.append(f'<div class="e {cls}" id={eid} style="left:{x}px;top:{y}px;width:{w}px;padding:{pad};box-sizing:border-box;transform:rotate({rot}deg)"><div class=pin></div>{inner}</div>')
            js.append(f"pop('{eid}',{t},t,1.12);")
            pin = (x + w // 2, y + 6)
            if prev:
                sid = f's{i}'; x1, y1 = prev; x2, y2 = pin; cx = (x1 + x2) / 2 + (160 if side else -160)
                strings.append(f'<path id={sid} d="M{x1} {y1} C {cx} {y1 + 120}, {cx} {y2 - 120}, {x2} {y2}" stroke="{RED}" stroke-width=4 fill=none />')
                js.append(f"str('{sid}',{t - 0.45},0.4,t);")
            if not b.get('nocam'): cams.append((t - 0.45, eid))
            prev = pin; last = (x, y, w, h)
            if b.get('sub'):
                s = b['sub']; fn = f'q{i}.jpg'; prep(s['f'], f'{outdir}/img/{fn}'); creds.append(cred(s['f']))
                sw = 430; sx = Wd - sw - 40 if x < Wd / 2 - w / 2 else 40; sy = y + h - 250
                els.append(f'<div class="e paper" id={eid}s style="left:{sx}px;top:{sy}px;width:{sw}px;padding:18px 18px 64px;box-sizing:border-box;transform:rotate({-rot * 1.6}deg);z-index:3"><div class=pin></div><img src="img/{fn}" style="width:100%;display:block"><div class=pc style="font-size:28px;bottom:16px">{html.escape(s["cap"])}</div></div>')
                js.append(f"pop('{eid}s',{s['t']},t,1.2);"); h = max(h, sy - y + int((sw - 36) * 0.75) + 82)
            y += h + b.get('gap', 140); continue
        if k in ('stamp', 'sticker'):
            x, yy, w, h = last
            if k == 'stamp':
                col = b.get('col', RED)
                els.append(f'<div class="e stamp" id={eid} style="left:{b.get("sx", x + w - b.get("dx", 420))}px;top:{yy + b.get("dy", 40)}px;color:{col};font-size:{b.get("fs", 52)}px;transform:rotate({b.get("r", 9)}deg);z-index:4">{html.escape(b["text"])}</div>')
                js.append(f"pop('{eid}',{t},t,2.2);")
            else:
                els.append(f'<div class="e" id={eid} style="left:{b.get("x", max(40, x + w - 420))}px;top:{yy + h - 185}px;transform:rotate({b.get("r", -3)}deg);background:{b.get("bg", "#F6C343")};color:{b.get("fg", NAVY)};font-family:M;font-weight:800;font-size:{b.get("fs", 44)}px;padding:12px 26px;box-shadow:5px 10px 20px rgba(60,40,20,.35);z-index:4;max-width:880px;line-height:1.15">{html.escape(b["text"])}</div>')
                js.append(f"pop('{eid}',{t},t,1.6);")
    return els, strings, cams, js, creds, y + 1000

def page(els, strings, cams, js, BH, capsl, top_r, endT, endq, Wd=1080, Hd=1920):
    ff = lambda fam, pkg, w, st='normal': ''.join(f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};src:url({F}/{pkg}/files/{pkg}-{sub}-{w}-{st}.woff2)}}" for sub in ('latin-ext', 'latin'))
    css = (ff('T', 'special-elite', 400) + ff('I', 'inter', 900) + ff('I', 'inter', 800) + ff('A', 'anton', 400) + ff('PF', 'playfair-display', 700) +
           ff('PF', 'playfair-display', 900) + ff('PF', 'playfair-display', 700, 'italic') + ff('M', 'montserrat', 700) + ff('M', 'montserrat', 800) + f'''
html,body{{margin:0;width:{Wd}px;height:{Hd}px;overflow:hidden;background:#efe4cf;font-family:I}}
#board{{position:absolute;left:0;top:0;width:{Wd}px;height:{BH}px;transform-origin:{Wd // 2}px 0;background:#f1e7d3}}
#board:before{{content:"";position:absolute;inset:0;opacity:.22;background-image:radial-gradient(#8a6a3c 1px,transparent 1.5px);background-size:9px 9px}}
#board:after{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(150,120,70,.05) 0 2px,transparent 2px 120px)}}
.e{{position:absolute;opacity:0}}
.pin{{position:absolute;width:26px;height:26px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff6b5a,#a3150c);box-shadow:2px 4px 6px rgba(60,30,10,.45);left:50%;top:-12px;margin-left:-13px;z-index:2}}
.paper{{background:#fffdf6;color:{NAVY};box-shadow:4px 12px 26px rgba(70,45,15,.32);font-family:T}}
.clip{{background:#f6f0e2;color:#111;background-image:linear-gradient(transparent 95%,rgba(0,0,0,.03) 95%);background-size:100% 26px}}
.dark{{background:{NAVY};color:#f3eee4}}
.pc{{position:absolute;left:30px;right:30px;bottom:26px;font-size:38px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.li{{font-size:52px;margin-top:22px}}
.stamp{{font-family:I;font-weight:900;border:8px solid;padding:6px 26px;letter-spacing:.06em;border-radius:8px;white-space:nowrap;background:rgba(255,253,246,.88);box-shadow:3px 6px 14px rgba(0,0,0,.25)}}
#vig{{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,transparent 58%,rgba(90,60,25,.32) 100%)}}
#top{{position:absolute;left:0;right:0;top:0;height:210px;background:linear-gradient(180deg,#0A1230 0,#0A1230 120px,rgba(10,18,48,0) 210px);display:flex;justify-content:space-between;align-items:flex-start;padding:62px 64px 0;box-sizing:border-box;color:#f3eee4;font-family:M;font-weight:700;font-size:23px;letter-spacing:.2em}}
#top .b{{font-family:PF;font-weight:700;font-size:40px;letter-spacing:.02em}}#top .b i{{color:{GOLD}}}
#cap{{position:absolute;left:60px;right:60px;bottom:250px;text-align:center;font-weight:900;font-size:58px;line-height:1.15;text-transform:uppercase;background:rgba(10,18,48,.9);color:#fff;padding:22px 26px;border-radius:12px}}
#cr{{position:absolute;right:14px;top:300px;writing-mode:vertical-rl;font-family:M;font-weight:700;font-size:15px;color:{NAVY};opacity:.5;white-space:nowrap;letter-spacing:.08em}}
#end{{position:absolute;left:80px;right:80px;top:640px;opacity:0;text-align:center;color:#f3eee4;background:{NAVY};padding:64px 44px;border-radius:16px;border:3px solid {GOLD};box-shadow:0 30px 60px rgba(10,18,48,.45)}}
''')
    body = f'''<div id=board><svg width={Wd} height={BH} style="position:absolute;left:0;top:0;z-index:1">{''.join(strings)}</svg>{''.join(els)}</div>
<div id=vig></div><div id=top><span class=b>SOL <i>y</i> SÓL</span><span>{top_r}</span></div>
<div id=cr>FOT. WIKIMEDIA COMMONS · AUTORZY W OPISIE · ZDJĘCIA ILUSTRACYJNE</div>
<div id=cap></div>
<div id=end><div style="font-family:PF;font-weight:700;font-size:68px">SOL <i style="color:{GOLD}">y</i> SÓL</div><div style="font-weight:900;font-size:60px;margin-top:22px">Obserwuj @solysol.pl</div><div style="margin-top:30px;display:inline-block;background:#F6C343;color:{NAVY};font-family:M;font-weight:800;font-size:40px;padding:14px 28px;line-height:1.2">{endq}</div><div style="font-family:M;font-weight:700;font-size:32px;margin-top:22px;opacity:.85">Costa del Sol po polsku · solysol.pl</div></div>'''
    cams.sort(key=lambda q: q[0])
    script = f'''<script>
const E=(a,b,t)=>{{let x=Math.max(0,Math.min(1,(t-a)/b));return x*x*(3-2*x)}};
const typ=(id,txt,a,dur,t,cur)=>{{const n=Math.floor(txt.length*Math.max(0,Math.min(1,(t-a)/dur)));const el=document.getElementById(id);el.style.opacity=t>=a?1:0;el.textContent=txt.slice(0,n)+(cur&&t>=a&&t<a+dur+0.6&&Math.floor(t*3)%2?'_':'')}};
function pop(id,a,t,sc0){{const el=document.getElementById(id);const k=E(a,0.3,t);el.style.opacity=k;const base=el.dataset.tr!==undefined?el.dataset.tr:(el.dataset.tr=el.style.transform||'');el.style.transform=base+' scale('+(sc0+(1-sc0)*k)+')'}}
function str(id,a,dur,t){{const p=document.getElementById(id);const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E(a,dur,t))}}
const C={json.dumps([[round(a, 2), c] for a, c in cams])};for(const q of C){{if(typeof q[1]=='string'){{const el=document.getElementById(q[1]);const sb=document.getElementById(q[1]+'s');let h=el.offsetHeight;if(sb)h=Math.max(h,sb.offsetTop+sb.offsetHeight-el.offsetTop);q[1]=el.offsetTop+Math.min(h,{Hd}*0.8)/2}}}}const HC={Hd * 0.43};
function cam(t){{let c=C[0][1];for(let i=0;i<C.length;i++){{if(t>=C[i][0]){{const pc=i?C[i-1][1]:C[0][1];const k=E(C[i][0],0.45,t);c=pc+(C[i][1]-pc)*k}}}}const z=1.12+0.025*Math.sin(t*0.25);document.getElementById('board').style.transform='translateY('+(HC-c*z)+'px) scale('+z+')'}}
const PH={json.dumps(capsl, ensure_ascii=False)};
function caps(t){{const c=document.getElementById('cap');let p=null;for(const q of PH){{if(t>=q[0][1]-0.05&&t<=q[q.length-1][2]+0.25)p=q}}if(!p||t>{endT}){{c.innerHTML='';c.style.opacity=0;return}}c.style.opacity=1;c.innerHTML=p.map(w=>'<span style="color:'+(t>=w[1]-0.02?'#F6C343':'#fff')+'">'+w[0]+'</span>').join(' ')}}
window.setT=function(t){{cam(t);caps(t);
{''.join(js)}
document.getElementById('board').style.opacity=1-0.55*E({endT},0.4,t);const en=document.getElementById('end');en.style.opacity=E({endT},0.4,t);en.style.transform='translateY('+(80*(1-E({endT},0.4,t)))+'px)'}};
</script>'''
    return f'<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body>{body}{script}</body></html>'

def render(name, trfile, repl, beats_fn, top_r, endq, audio):
    RAW, T = load(trfile, repl)
    out = f'/home/claude/agents/reele/{name}'; os.makedirs(out + '/img', exist_ok=True)
    beats = beats_fn(lambda w, a=0.0, end=False: round(wt(RAW, w, a / SP, end), 2))
    endT = wt(RAW, "Obserwuj", 40)
    els, strings, cams, js, creds, BH = build(beats, out)
    open(out + '/index.html', 'w').write(page(els, strings, cams, js, BH, caps(T), top_r, endT, endq))
    dur = round(RAW[-1][2] + 1.8, 2)
    json.dump(dict(creds=creds, dur=dur, n=len(beats), photos=sum(1 for b in beats if b['k'] == 'photo') + sum(1 for b in beats if b.get('sub'))), open(out + '/meta.json', 'w'), ensure_ascii=False, indent=1)
    print(name, 'beats', len(beats), 'BH', BH, 'dur', dur)
    return out, dur
