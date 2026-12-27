import json,sys
F='file:///home/claude/tools/node_modules/@fontsource/'
HEAD=f'''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="{F}playfair-display/500.css"><link rel="stylesheet" href="{F}playfair-display/700.css"><link rel="stylesheet" href="{F}playfair-display/500-italic.css"><link rel="stylesheet" href="{F}montserrat/400.css"><link rel="stylesheet" href="{F}montserrat/500.css"><link rel="stylesheet" href="{F}montserrat/600.css"><link rel="stylesheet" href="{F}montserrat/700.css">
<style>
*{{box-sizing:border-box}}body{{margin:0}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Montserrat}}
.nv{{background:#0A1230;color:#F3EEE4}}.iv{{background:#F3EEE4;color:#0A1230}}
.top{{position:absolute;left:72px;right:72px;top:60px;display:flex;justify-content:space-between;align-items:center;font:600 22px/1 Montserrat;letter-spacing:.2em;text-transform:uppercase}}
.logo{{font:700 34px/1 'Playfair Display';letter-spacing:0;text-transform:none}}.logo em{{font-style:italic;font-weight:500}}
.k{{font:600 24px/1.2 Montserrat;letter-spacing:.2em;text-transform:uppercase}}
.h{{font:700 74px/1.07 'Playfair Display';margin:0}}.h em{{font-style:italic;font-weight:500}}
.t{{font:400 31px/1.5 Montserrat;margin:0}}
.ph{{position:absolute;left:72px;right:72px;overflow:hidden;border:3px solid #C9A24A}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.cr{{position:absolute;left:72px;right:72px;font:500 17px/1.3 Montserrat;opacity:.7}}
.ft{{position:absolute;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;font:600 20px/1 Montserrat;letter-spacing:.16em;text-transform:uppercase;opacity:.75}}
.line{{width:90px;height:3px;background:#C9A24A;margin:0 0 30px}}
</style></head><body>'''
def LOGO(c='#fff',z=34): return f'<span style="display:inline-flex;flex-direction:column;align-items:center;letter-spacing:.08em;text-transform:none;font:700 {z}px/0.95 \'Playfair Display\';color:{c}">SOL<span style="display:flex;align-items:center;gap:7px;margin:2px 0;color:#C9A24A;font:700 italic {round(z*.88)}px/1 \'Playfair Display\';letter-spacing:0"><i style="width:26px;height:2px;background:#C9A24A;display:block"></i>y<i style="width:26px;height:2px;background:#C9A24A;display:block"></i></span>SÓL</span>'
# od 27.12.2026: logo piętrowe (STANDARD sekcja 0); typ "file" = gotowy obraz (np. okładka z repo) – bez HTML
def top(n,tot,c='#fff'): return f'<div class="top" style="top:30px">{LOGO(c,25)}<span>{n:02d} / {tot:02d}</span></div>'
def foot(): return '<div class="ft"><span>solysol.pl</span><span>Przesuń →</span></div>'
S=json.load(open(sys.argv[1])); tot=len(S); out=sys.argv[2]
for i,s in enumerate(S,1):
    if s['type']=='file': continue
    gold='#C9A24A' if s['bg']=='nv' else '#A8811F'
    h=HEAD+f'<div class="s {s["bg"]}">'
    if s['type']=='cover':
        h+=f'''<img src="{s['img']}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{s.get('pos','center')}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.55) 0%,rgba(10,18,48,0) 22%,rgba(10,18,48,0) 38%,rgba(10,18,48,.92) 62%,#0A1230 100%)"></div>
<div class="top" style="color:#fff">{LOGO()}<span>Costa del Sol po polsku</span></div>
<div style="position:absolute;left:72px;right:72px;bottom:150px">
<div class="k" style="color:#C9A24A;margin-bottom:28px">{s['kicker']}</div>
<h1 class="h" style="font-size:94px;color:#fff">{s['title']}</h1>
<p class="t" style="margin-top:30px;color:#F3EEE4;font-size:33px">{s['sub']}</p></div>
<div style="position:absolute;right:72px;top:150px;width:230px;height:230px;border-radius:50%;border:3px solid #C9A24A;color:#C9A24A;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 19px/1.4 Montserrat;letter-spacing:.12em;text-align:center;background:rgba(10,18,48,.55)">{(s.get('badge') or ['8 WYBRZEŻY','przesuń →'])[0]}<br><span style="font:500 italic 30px 'Playfair Display';letter-spacing:0">{(s.get('badge') or ['8 WYBRZEŻY','przesuń →'])[1]}</span></div>
<div class="cr" style="bottom:52px;color:#fff">{s['credit']}</div>'''
    elif s['type']=='photo':
        h+=top(i,tot,'#fff' if s['bg']=='nv' else '#0A1230')+f'''<div class="ph" style="top:140px;height:540px"><img src="{s['img']}" style="object-position:{s.get('pos','center')}"></div>
<div class="cr" style="top:692px">{s['credit']}</div>
<div style="position:absolute;left:72px;right:72px;top:750px">
<div class="k" style="color:{gold};margin-bottom:18px">{s['kicker']}</div>
<h2 class="h" style="font-size:{s.get('hs',64)}px;margin-bottom:24px">{s['title']}</h2>
<p class="t" style="font-size:{s.get('ts',29)}px">{s['text']}</p></div>'''+foot()
    elif s['type']=='list':
        rows=''.join(f'<div style="display:flex;gap:30px;padding:26px 0;border-top:1px solid rgba(201,162,74,.45)"><div style="width:380px;font:700 40px/1.15 \'Playfair Display\';color:inherit">{a}</div><div style="flex:1;font:400 29px/1.45 Montserrat">{b}</div></div>' for a,b in s['rows'])
        h+=top(i,tot,'#fff' if s['bg']=='nv' else '#0A1230')+f'''<div style="position:absolute;left:72px;right:72px;top:190px"><div class="k" style="color:{gold};margin-bottom:22px">{s['kicker']}</div><h2 class="h" style="margin-bottom:44px">{s['title']}</h2>{rows}
{'<p class="t" style="margin-top:40px;font-size:27px;opacity:.85"><b style="color:#C9A24A">'+s.get('notelab','Zdaniem redakcji:')+'</b> '+s['note']+'</p>' if s.get('note') else ''}</div>'''+foot()
    elif s['type']=='big':
        h+=top(i,tot,'#fff' if s['bg']=='nv' else '#0A1230')+f'''<div class="ph" style="top:140px;height:470px"><img src="{s['img']}" style="object-position:{s.get('pos','center')}"></div>
<div class="cr" style="top:622px">{s['credit']}</div>
<div style="position:absolute;left:72px;right:72px;top:690px"><div class="k" style="color:{gold};margin-bottom:6px">{s['kicker']}</div>
<div style="font:700 180px/1 'Playfair Display';color:{gold}">{s['big']}</div>
<p class="t" style="margin-top:14px;font-size:29px">{s['text']}</p></div>'''+foot()
    elif s['type']=='src':
        li=''.join(f'<li style="margin-bottom:16px">{x}</li>' for x in s['src'])
        cr=''.join(f'<li style="margin-bottom:8px">{x}</li>' for x in s['credits'])
        h+=top(i,tot,'#fff' if s['bg']=='nv' else '#0A1230')+f'''<div style="position:absolute;left:72px;right:72px;top:170px"><div class="k" style="color:#C9A24A;margin-bottom:22px">Źródła · sprawdzono {s.get('checked','24.12.2026')}</div><h2 class="h" style="font-size:66px;margin-bottom:34px">Skąd to <em>wiemy</em></h2>
<ul style="font:400 25px/1.4 Montserrat;padding-left:30px;margin:0 0 30px">{li}</ul>
<div class="k" style="color:#C9A24A;font-size:19px;margin-bottom:12px">Zdjęcia – Wikimedia Commons</div><ul style="font:400 18px/1.35 Montserrat;padding-left:26px;margin:0;opacity:.8">{cr}</ul></div>
<div style="position:absolute;left:72px;right:72px;bottom:120px;border-top:3px solid #C9A24A;padding-top:30px;font:500 italic 40px/1.3 'Playfair Display'">{s.get('outro','Zapisz i wyślij komuś, kto myli Costa Blanca z Costa del Sol.')}</div>
<div class="ft"><span>solysol.pl</span><span>@solysol.pl</span></div>'''
    h+='</div></body></html>'
    open(f'{out}/s{i:02d}.html','w').write(h)
