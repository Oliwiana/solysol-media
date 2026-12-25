# STANDARD OKŁADKI Sol y Sól od 25.12.2026 (wybór Oliwii: okładka „Skąd się wzięły nazwy hiszpańskich wybrzeży?” z 24.12).
# Kolorowe pełne zdjęcie, granat #0A1230 od dołu, złoto #C9A24A, Playfair Display (tytuł z kursywą <em>), Montserrat.
# Użycie: python3 okladka.py dane.json out_dir
# dane.json: {"img": ścieżka bezwzględna, "pos": "center 50%", "kicker": "– Czy wiesz · 24.12.2026",
#   "title": "Skąd się wzięły <em>nazwy</em> hiszpańskich wybrzeży?", "sub": "1 zdanie (do ~110 znaków)",
#   "badge": ["8 WYBRZEŻY", "przesuń →"]  (reel: ["▶ FILM", "z dźwiękiem"]), "credit": "Miejsce · Fot. Autor / Wikimedia Commons, licencja",
#   "formats": ["feed", "reel"]}  -> out_dir/cover-feed.jpg (1080×1350), out_dir/cover-reel.jpg (1080×1920, tekst w strefie 4:5)
# Zasady: tytuł 4–9 słów, jedno słowo w <em>; krótki myślnik „–”; zdjęcie kolorowe, jasne, pokazuje temat; bez naklejek i rastrów.
import json, sys, os, subprocess, html
F = 'file:///home/claude/tools/node_modules/@fontsource/'
CSS = ''.join(f'<link rel="stylesheet" href="{F}{x}.css">' for x in
              ['playfair-display/500', 'playfair-display/700', 'playfair-display/500-italic', 'montserrat/500', 'montserrat/600', 'montserrat/700'])
def page(d, W=1080, H=1350):
    off = (H - 1350) // 2  # w reelu treść trzymamy w środkowym kadrze 4:5 (siatka IG)
    b1, b2 = (d.get('badge') or ['', ''])[:2]
    ts = d.get('ts') or (94 if len(html.unescape(d['title'])) < 48 else 82)
    badge = '' if not b1 else f'''<div style="position:absolute;right:72px;top:{off+150}px;width:230px;height:230px;border-radius:50%;border:3px solid #C9A24A;color:#C9A24A;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 19px/1.4 Montserrat;letter-spacing:.12em;text-align:center;background:rgba(10,18,48,.55)">{b1}<br><span style="font:500 italic 30px 'Playfair Display';letter-spacing:0">{b2}</span></div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8">{CSS}<style>*{{box-sizing:border-box}}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#0A1230;font-family:Montserrat}}
.logo{{font:700 34px/1 'Playfair Display'}}.logo em{{font-style:italic;font-weight:500}}h1 em{{font-style:italic;font-weight:500}}</style></head><body>
<img src="file://{d['img']}" style="position:absolute;left:0;top:0;width:100%;height:{H}px;object-fit:cover;object-position:{d.get('pos','center')}">
<div style="position:absolute;left:0;right:0;top:0;height:{H}px;background:linear-gradient(180deg,rgba(10,18,48,.55) 0%,rgba(10,18,48,0) {22 if H==1350 else 30}%,rgba(10,18,48,0) {38 if H==1350 else 42}%,rgba(10,18,48,.92) {62 if H==1350 else 60}%,#0A1230 {100 if H==1350 else 80}%)"></div>
<div style="position:absolute;left:72px;right:72px;top:{off+60}px;display:flex;justify-content:space-between;align-items:center;color:#fff;font:600 22px/1 Montserrat;letter-spacing:.2em;text-transform:uppercase"><span class="logo" style="letter-spacing:0;text-transform:none">SOL <em>y</em> SÓL</span><span>Costa del Sol po polsku</span></div>
{badge}
<div style="position:absolute;left:72px;right:72px;bottom:{(H-off-1350)+150}px">
<div style="color:#C9A24A;margin-bottom:28px;font:600 24px/1.2 Montserrat;letter-spacing:.2em;text-transform:uppercase">{d['kicker']}</div>
<h1 style="font:700 {ts}px/1.07 'Playfair Display';color:#fff;margin:0">{d['title']}</h1>
<p style="margin:30px 0 0;color:#F3EEE4;font:400 33px/1.5 Montserrat">{d.get('sub','')}</p></div>
<div style="position:absolute;left:72px;right:72px;bottom:{(H-off-1350)+52}px;color:#fff;font:500 17px/1.3 Montserrat;opacity:.7">{d.get('credit','')}</div>
</body></html>'''
if __name__ == '__main__':
    d = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    chrome = os.environ.get('CHROME', 'google-chrome')
    for fmt in d.get('formats', ['feed', 'reel']):
        W, H = (1080, 1350) if fmt == 'feed' else (1080, 1920)
        p = f'{out}/cover-{fmt}.html'; open(p, 'w').write(page(d, W, H))
        subprocess.run([chrome, '--headless', '--no-sandbox', '--allow-file-access-from-files', '--hide-scrollbars', f'--window-size={W},{H}',
                        '--virtual-time-budget=4000', f'--screenshot={out}/cover-{fmt}.png', 'file://' + p], capture_output=True)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{out}/cover-{fmt}.png', '-q:v', '2', f'{out}/cover-{fmt}.jpg'])
        print(f'{out}/cover-{fmt}.jpg')
