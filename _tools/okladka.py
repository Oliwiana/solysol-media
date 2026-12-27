# Logo od 26.12.2026: piętrowe SOL / – y – / SÓL (wybór Oliwii). Gradient lżejszy – więcej zdjęcia.
# STANDARD OKŁADKI Sol y Sól od 25.12.2026 (wybór Oliwii: okładka „Skąd się wzięły nazwy hiszpańskich wybrzeży?” z 24.12).
# Kolorowe pełne zdjęcie, granat #0A1230 od dołu, złoto #C9A24A, Playfair Display (tytuł z kursywą <em>), Montserrat.
# Użycie: python3 okladka.py dane.json out_dir
# dane.json: {"img": ścieżka bezwzględna, "pos": "center 50%", "kicker": "– Czy wiesz · 24.12.2026",
#   "title": "Skąd się wzięły <em>nazwy</em> hiszpańskich wybrzeży?", "sub": "1 zdanie (do ~110 znaków)",
#   "badge": ["8 WYBRZEŻY", "przesuń →"]  (reel: ["▶ FILM", "z dźwiękiem"]), "credit": "Miejsce · Fot. Autor / Wikimedia Commons, licencja",
#   "formats": ["feed", "reel"]}  -> out_dir/cover-feed.jpg (1080×1350), out_dir/cover-reel.jpg (1080×1920, tekst w strefie 4:5)
#   format "yt" -> out_dir/cover-yt.jpg (1280×720, miniatura YouTube: tekst po lewej, granat od lewej). Opcjonalne klucze
#   tylko dla yt: "pos_yt", "title_yt", "sub_yt", "badge_yt", "ts_yt" (gdy brak – używane są pos/title/sub/badge).
#   yt od 27.12: logo piętrowe jak w feed/reel; "big"/"big_note"/"mitfakt" działają też w yt ("big_size_yt", domyślnie 150), "ks_yt" – rozmiar kickera.
# Zasady: tytuł 4–9 słów, jedno słowo w <em>; krótki myślnik „–”; zdjęcie kolorowe, jasne, pokazuje temat; bez naklejek i rastrów.
import json, sys, os, subprocess, html
F = 'file:///home/claude/tools/node_modules/@fontsource/'
CSS = ''.join(f'<link rel="stylesheet" href="{F}{x}.css">' for x in
              ['playfair-display/500', 'playfair-display/700', 'playfair-display/500-italic', 'montserrat/500', 'montserrat/600', 'montserrat/700'])
def big_html(d):
    out=''
    if d.get('mitfakt'):
        out+='<div style="display:flex;gap:18px;margin-bottom:34px"><span style="font:700 30px/1 Montserrat;letter-spacing:.18em;padding:16px 26px;border:3px solid #fff;color:#fff;background:rgba(10,18,48,.35)">MIT?</span><span style="font:700 30px/1 Montserrat;letter-spacing:.18em;padding:16px 26px;background:#C9A24A;color:#0A1230">FAKT?</span></div>'
    if d.get('big'):
        sz=d.get('big_size',260)
        out+=f'<div style="font:700 {sz}px/0.85 \'Playfair Display\';color:#E2BE62;letter-spacing:-.02em;margin:0 0 26px -6px;text-shadow:0 6px 40px rgba(10,18,48,.55)">{d["big"]}</div>'
        if d.get('big_note'): out=out[:-6]+f'<span style="font:500 italic 54px \'Playfair Display\';color:#fff;letter-spacing:0;margin-left:18px">{d["big_note"]}</span></div>'
    return out
def page(d, W=1080, H=1350):
    off = (H - 1350) // 2  # w reelu treść trzymamy w środkowym kadrze 4:5 (siatka IG)
    b1, b2 = (d.get('badge') or ['', ''])[:2]
    ts = d.get('ts') or (94 if len(html.unescape(d['title'])) < 48 else 82)
    badge = '' if not b1 else f'''<div style="position:absolute;right:72px;top:{off+150}px;width:230px;height:230px;border-radius:50%;border:3px solid #C9A24A;color:#C9A24A;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 19px/1.4 Montserrat;letter-spacing:.12em;text-align:center;background:rgba(10,18,48,.55)">{b1}<br><span style="font:500 italic 30px 'Playfair Display';letter-spacing:0">{b2}</span></div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8">{CSS}<style>*{{box-sizing:border-box}}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#0A1230;font-family:Montserrat}}
.logo{{font:700 34px/1 'Playfair Display'}}.logo em{{font-style:italic;font-weight:500}}h1 em{{font-style:italic;font-weight:500}}</style></head><body>
<img src="file://{d['img']}" style="position:absolute;left:0;top:0;width:100%;height:{H}px;object-fit:cover;object-position:{d.get('pos','center')}">
<div style="position:absolute;left:0;right:0;top:0;height:{H}px;background:linear-gradient(180deg,rgba(10,18,48,.45) 0%,rgba(10,18,48,0) {18 if H==1350 else 26}%,rgba(10,18,48,0) {44 if H==1350 else 46}%,rgba(10,18,48,.55) {58 if H==1350 else 56}%,rgba(10,18,48,.9) {74 if H==1350 else 66}%,#0A1230 {100 if H==1350 else 84}%)"></div>
<div style="position:absolute;left:72px;right:72px;top:{off+60}px;display:flex;justify-content:space-between;align-items:center;color:#fff;font:600 22px/1 Montserrat;letter-spacing:.2em;text-transform:uppercase"><span style="display:inline-flex;flex-direction:column;align-items:center;letter-spacing:.08em;text-transform:none;font:700 40px/0.95 'Playfair Display';text-shadow:0 1px 10px rgba(10,18,48,.7)">SOL<span style="display:flex;align-items:center;gap:8px;margin:2px 0;color:#E2BE62;font:700 italic 36px/1 'Playfair Display';letter-spacing:0"><i style="width:32px;height:2px;background:#C9A24A;display:block"></i>y<i style="width:32px;height:2px;background:#C9A24A;display:block"></i></span>SÓL</span><span>Costa del Sol po polsku</span></div>
{badge}
<div style="position:absolute;left:72px;right:72px;bottom:{(H-off-1350)+150}px">
{big_html(d)}<div style="color:#E2BE62;margin-bottom:28px;font:700 24px/1.2 Montserrat;letter-spacing:.2em;text-transform:uppercase;text-shadow:0 1px 12px rgba(10,18,48,.9)">{d['kicker']}</div>
<h1 style="font:700 {ts}px/1.07 'Playfair Display';color:#fff;margin:0;text-shadow:0 2px 18px rgba(10,18,48,.6)">{d['title']}</h1>
<p style="margin:30px 0 0;color:#F3EEE4;font:400 33px/1.5 Montserrat">{d.get('sub','')}</p></div>
<div style="position:absolute;left:72px;right:72px;bottom:{(H-off-1350)+52}px;color:#fff;font:500 17px/1.3 Montserrat;opacity:.7">{d.get('credit','')}</div>
</body></html>'''
def page_yt(d, W=1280, H=720):
    g = lambda k, dflt=None: d.get(k + '_yt', d.get(k, dflt))
    title = g('title'); sub = g('sub', '') or ''
    b1, b2 = (g('badge') or ['', ''])[:2]
    n = len(html.unescape(title))
    ts = d.get('ts_yt') or (80 if n < 30 else 70 if n < 44 else 62)
    badge = '' if not b1 else f'''<div style="position:absolute;right:48px;top:40px;width:178px;height:178px;border-radius:50%;border:3px solid #C9A24A;color:#C9A24A;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 16px/1.4 Montserrat;letter-spacing:.12em;text-align:center;background:rgba(10,18,48,.6)">{b1}<br><span style="font:500 italic 25px 'Playfair Display';letter-spacing:0">{b2}</span></div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8">{CSS}<style>*{{box-sizing:border-box}}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#0A1230;font-family:Montserrat}}
.logo{{font:700 30px/1 'Playfair Display'}}.logo em{{font-style:italic;font-weight:500}}h1 em{{font-style:italic;font-weight:500}}</style></head><body>
<img src="file://{d['img']}" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{g('pos','center')}">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#0A1230 0%,rgba(10,18,48,.94) 34%,rgba(10,18,48,.6) 52%,rgba(10,18,48,0) 72%)"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(0deg,rgba(10,18,48,.6),rgba(10,18,48,0))"></div>
<div style="position:absolute;left:60px;top:34px;color:#fff;display:flex;align-items:center;gap:22px"><span style="display:inline-flex;flex-direction:column;align-items:center;letter-spacing:.08em;font:700 30px/0.95 'Playfair Display';text-shadow:0 1px 10px rgba(10,18,48,.7)">SOL<span style="display:flex;align-items:center;gap:7px;margin:2px 0;color:#E2BE62;font:700 italic 27px/1 'Playfair Display';letter-spacing:0"><i style="width:24px;height:2px;background:#C9A24A;display:block"></i>y<i style="width:24px;height:2px;background:#C9A24A;display:block"></i></span>SÓL</span><span style="width:2px;height:60px;background:#C9A24A"></span><span style="font:600 16px/1 Montserrat;letter-spacing:.2em;text-transform:uppercase">Costa del Sol po polsku</span></div>
{badge}
<div style="position:absolute;left:60px;width:{d.get('textw_yt', 700)}px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;padding-top:40px">
{big_html(dict(d, big_size=d.get('big_size_yt', 150))) if d.get('big') or d.get('mitfakt') else ''}<div style="color:#C9A24A;margin-bottom:20px;font:600 {d.get('ks_yt', 19)}px/1.2 Montserrat;letter-spacing:.2em;text-transform:uppercase">{d['kicker']}</div>
<h1 style="font:700 {ts}px/1.06 'Playfair Display';color:#fff;margin:0">{title}</h1>
<div style="width:90px;height:3px;background:#C9A24A;margin:26px 0 20px"></div>
<p style="margin:0;color:#F3EEE4;font:500 24px/1.45 Montserrat">{sub}</p></div>
<div style="position:absolute;right:48px;bottom:22px;max-width:1100px;white-space:nowrap;text-align:right;color:#fff;font:500 13px/1.3 Montserrat;opacity:.75">{d.get('credit','')}</div>
</body></html>'''
if __name__ == '__main__':
    d = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    chrome = os.environ.get('CHROME', 'google-chrome')
    for fmt in d.get('formats', ['feed', 'reel']):
        W, H = {'feed': (1080, 1350), 'reel': (1080, 1920), 'yt': (1280, 720)}[fmt]
        p = f'{out}/cover-{fmt}.html'; open(p, 'w').write(page_yt(d) if fmt == 'yt' else page(d, W, H))
        subprocess.run([chrome, '--headless', '--no-sandbox', '--allow-file-access-from-files', '--hide-scrollbars', f'--window-size={W},{H}',
                        '--virtual-time-budget=4000', f'--screenshot={out}/cover-{fmt}.png', 'file://' + p], capture_output=True)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{out}/cover-{fmt}.png', '-q:v', '2', f'{out}/cover-{fmt}.jpg'])
        print(f'{out}/cover-{fmt}.jpg')
