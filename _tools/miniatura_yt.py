# Miniatura YT 1280x720 w standardzie okładek 2027 (styl okladka.py): kolorowe zdjęcie, granat od lewej, złoto, Playfair z kursywą
import json,sys,os,subprocess
F='file:///home/claude/tools/node_modules/@fontsource/'
CSS=''.join(f'<link rel="stylesheet" href="{F}{x}.css">' for x in ['playfair-display/500','playfair-display/700','playfair-display/500-italic','montserrat/500','montserrat/600','montserrat/700'])
d=json.load(open(sys.argv[1])); out=sys.argv[2]
b1,b2=(d.get('badge') or ['',''])[:2]
badge='' if not b1 else f'<div style="position:absolute;right:50px;top:110px;width:170px;height:170px;border-radius:50%;border:3px solid #C9A24A;color:#C9A24A;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 15px/1.4 Montserrat;letter-spacing:.12em;text-align:center;background:rgba(10,18,48,.6)">{b1}<br><span style="font:500 italic 24px \'Playfair Display\';letter-spacing:0">{b2}</span></div>'
h=f'''<!doctype html><html><head><meta charset="utf-8">{CSS}<style>*{{box-sizing:border-box}}body{{margin:0;width:1280px;height:720px;overflow:hidden;background:#0A1230;font-family:Montserrat}}h1 em{{font-style:italic;font-weight:500}}.logo em{{font-style:italic;font-weight:500}}</style></head><body>
<img src="file://{d['img']}" style="position:absolute;right:0;top:0;width:900px;height:720px;object-fit:cover;object-position:{d.get('pos','center')}">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#0A1230 0%,#0A1230 30%,rgba(10,18,48,.85) 45%,rgba(10,18,48,.15) 75%,rgba(10,18,48,0) 100%)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:120px;background:linear-gradient(180deg,rgba(10,18,48,.6),transparent)"></div>
<div style="position:absolute;left:60px;right:50px;top:40px;display:flex;justify-content:space-between;color:#fff;font:600 17px/1 Montserrat;letter-spacing:.2em;text-transform:uppercase"><span class="logo" style="font:700 28px/1 'Playfair Display';letter-spacing:0;text-transform:none">SOL <em>y</em> SÓL</span><span>Costa del Sol po polsku</span></div>
{badge}
<div style="position:absolute;left:60px;width:{d.get('w',640)}px;top:{d.get('top',170)}px">
<div style="color:#C9A24A;margin-bottom:22px;font:600 19px/1.3 Montserrat;letter-spacing:.2em;text-transform:uppercase">{d['kicker']}</div>
<h1 style="font:700 {d.get('ts',66)}px/1.08 'Playfair Display';color:#fff;margin:0">{d['title']}</h1>
<p style="margin:22px 0 0;color:#F3EEE4;font:400 23px/1.45 Montserrat">{d.get('sub','')}</p></div>
<div style="position:absolute;left:60px;bottom:28px;color:#fff;font:500 13px/1.3 Montserrat;opacity:.7">{d.get('credit','')}</div></body></html>'''
os.makedirs(out,exist_ok=True); p=os.path.abspath(out)+'/miniatura.html'; open(p,'w').write(h)
subprocess.run(['google-chrome','--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=1280,720','--virtual-time-budget=4000',f'--screenshot={out}/miniatura.png','file://'+p],capture_output=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{out}/miniatura.png','-q:v','2',f'{out}/miniatura.jpg']); print(out+'/miniatura.jpg')
