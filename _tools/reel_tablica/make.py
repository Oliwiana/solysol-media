#!/usr/bin/env python3
"""Sol y Sól – szybki szablon reela „tablica śledcza”.

Użycie:  python3 _tools/reel_tablica/make.py film.json out_dir [--stills 1.5,4,9] [--workers 2] [--no-video]
Wynik w out_dir: reel.mp4 (<4 MB), preview.mp4 (540×960), sheet.jpg (fps=1/4, 7x2), index.html, render.json.
Opis formatu film.json – README.md obok.
"""
import json, os, re, sys, html, math, time, shutil, subprocess, argparse, unicodedata
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
FONTS = '/home/claude/tools/node_modules/@fontsource'
CHROME = '/usr/bin/google-chrome'
W, H, FPS = 1080, 1920, 30
MAX_BYTES = 4 * 1024 * 1024

# ---------------------------------------------------------------- czcionki (zawsze latin + latin-ext)
def font_face(pkg, fam, weight, style='normal'):
    css = open(f'{FONTS}/{pkg}/{weight}{"-italic" if style == "italic" else ""}.css').read()
    out = []
    for blk in re.findall(r'@font-face\s*{[^}]*}', css):
        m = re.search(r'url\(\./files/([^)]+?\.woff2)\)', blk)
        if not m: continue
        f = m.group(1)
        sub = re.sub(rf'^{pkg}-', '', f).rsplit(f'-{weight}-', 1)[0]
        if sub not in ('latin', 'latin-ext', 'extra'): continue  # „extra” = latin-ext w Special Elite
        ur = re.search(r'unicode-range:\s*([^;]+);', blk)
        out.append(f"@font-face{{font-family:{fam};font-weight:{weight};font-style:{style};"
                   f"src:url(file://{FONTS}/{pkg}/files/{f}) format('woff2');"
                   + (f"unicode-range:{ur.group(1)};" if ur else '') + "}")
    if len(out) < 2:
        raise SystemExit(f'Brak subsetu latin-ext dla {pkg} {weight} – doinstaluj @fontsource/{pkg}')
    return '\n'.join(out)

def fonts_css():
    return '\n'.join([
        font_face('special-elite', 'T', 400),
        font_face('inter', 'I', 900), font_face('inter', 'I', 800), font_face('inter', 'I', 600),
        font_face('oswald', 'O', 600), font_face('oswald', 'O', 500),
        font_face('cormorant-garamond', 'CG', 600), font_face('cormorant-garamond', 'CG', 600, 'italic'),
        font_face('playfair-display', 'PF', 700),
    ])

# ---------------------------------------------------------------- motywy
THEMES = {
    'noir': dict(bg='#2a1e14', dots='rgba(0,0,0,.38)', vig='rgba(0,0,0,.72)', paper='#efe6d2', paper2='#e6d9bd',
                 ink='#1d1a16', red='#c0281b', yel='#F6C343', top='#efe6d2', thread='#b8261a',
                 folder='#c9a96a', stamp='#c0281b', stamp2='#1f7a3a', shadow=0.6,
                 filt='grayscale(1) contrast(1.12) sepia(.12)', sea='#cdd3cf', land='#e9dfc8', hookbg='#0d0d0f'),
    'krem': dict(bg='#e9dabd', dots='rgba(120,90,50,.16)', vig='rgba(90,60,20,.28)', paper='#fffaf0', paper2='#f6ecd6',
                 ink='#1b2340', red='#c0392b', yel='#F6C343', top='#0A1230', thread='#c0392b',
                 folder='#e3c88f', stamp='#0A1230', stamp2='#C9A24A', shadow=0.28,
                 filt='contrast(1.04) saturate(1.05)', sea='#cfe0e6', land='#f4ead3', hookbg='#0A1230'),
}

# ---------------------------------------------------------------- słowa lektora
def load_words(path):
    d = json.load(open(path))
    if isinstance(d, dict):
        d = d.get('words') or d.get('segments') or []
    out = []
    for w in d:
        if isinstance(w, (list, tuple)):
            txt, s = w[0], float(w[1]); e = float(w[2]) if len(w) > 2 else None
        else:
            if w.get('type') and w['type'] != 'word': continue
            txt = w.get('w') or w.get('text') or w.get('word') or ''
            s = float(w.get('start', 0)); e = w.get('end'); e = float(e) if e is not None else None
        txt = str(txt).strip()
        if txt: out.append([txt, s, e])
    for i, w in enumerate(out):
        if w[2] is None:
            nxt = out[i + 1][1] if i + 1 < len(out) else w[1] + 0.5
            w[2] = round(min(nxt, w[1] + 0.25 + 0.06 * len(w[0])), 3)
    return out

def nz(s):
    s = unicodedata.normalize('NFC', s.lower())
    return re.sub(r'[^\w]', '', s)

def find_word(words, phrase, after=0.0, end=False):
    toks = [nz(x) for x in phrase.split() if nz(x)]
    if not toks: return None
    for i in range(len(words)):
        if words[i][1] < after - 0.01: continue
        ok = True
        for j, tk in enumerate(toks):
            if i + j >= len(words): ok = False; break
            wn = nz(words[i + j][0])
            if not (wn == tk or (wn.startswith(tk) and j == len(toks) - 1) or (len(tk) >= 4 and wn.startswith(tk))):
                ok = False; break
        if ok:
            return words[i + len(toks) - 1][2] if end else words[i][1]
    return None

def merge_caps(words, rules):
    # rules: [["tysiąc dziewięćset pięćdziesiątym siódmym", "1957"], ...] – tylko napisy (cyfry zamiast słów)
    out = list(words); 
    for ph, rep in rules:
        toks = [nz(x) for x in ph.split() if nz(x)]
        i = 0
        while i <= len(out) - len(toks):
            if all(nz(out[i + j][0]) == toks[j] for j in range(len(toks))):
                tail = re.sub(r'^[\w\-]+', '', out[i + len(toks) - 1][0])
                out[i:i + len(toks)] = [(rep + tail, out[i][1], out[i + len(toks) - 1][2])]
            i += 1
    return out

def phrases(words, maxc=24):
    out, cur = [], []
    for k, (d, a, b) in enumerate(words):
        if cur and (a - cur[-1][2] > 0.6): out.append(cur); cur = []
        cur.append([html.escape(d), round(a, 3), round(b, 3)])
        if len(' '.join(c[0] for c in cur)) > maxc or re.search(r'[.?!:…]$', d): out.append(cur); cur = []
    if cur: out.append(cur)
    # nie zostawiaj samotnego „–” / jednoliterowego słowa na końcu frazy
    return out

# ---------------------------------------------------------------- zdjęcia
def photo_src(spec):
    p = spec if os.path.isabs(spec) else os.path.join(REPO, '_photos', 'commons', spec)
    if not os.path.splitext(p)[1]: p += '.jpg'
    if not os.path.exists(p): raise SystemExit(f'Brak zdjęcia: {p}')
    return p

def credit_for(path):
    d, fn = os.path.split(path)
    cj = os.path.join(d, 'credits.json')
    if os.path.exists(cj):
        try:
            for c in json.load(open(cj)):
                if c.get('file') == fn:
                    a = re.sub(r'\s+', ' ', str(c.get('author', '')).split('\n')[0]).replace('This Photo was taken by ', '').strip()
                    return (a[:34] + (', ' + c['license'] if c.get('license') else '')).strip(', ')
        except Exception:
            pass
    return None

def prep_photo(spec, out, aspect, width, pos='50% 50%'):
    im = ImageOps.exif_transpose(Image.open(photo_src(spec))).convert('RGB')
    iw, ih = im.size
    px, py = [float(x.strip('%')) / 100 for x in pos.split()] if isinstance(pos, str) else pos
    if iw / ih > aspect:
        nw = int(ih * aspect); x0 = int((iw - nw) * px); im = im.crop((x0, 0, x0 + nw, ih))
    else:
        nh = int(iw / aspect); y0 = int((ih - nh) * py); im = im.crop((0, y0, iw, y0 + nh))
    tw = int(width * 1.25)
    im = im.resize((tw, int(tw / aspect)), Image.LANCZOS)
    im.save(out, quality=86)

# ---------------------------------------------------------------- mapa Costa del Sol (rysowana ręcznie z przybliżonych współrzędnych)
SPAIN = [(-6.10, 36.20), (-6.03, 36.18), (-5.96, 36.13), (-5.90, 36.10), (-5.84, 36.075), (-5.78, 36.085), (-5.72, 36.06),
         (-5.66, 36.035), (-5.62, 36.02), (-5.607, 36.000), (-5.585, 36.015), (-5.55, 36.03), (-5.50, 36.055), (-5.46, 36.065),
         (-5.432, 36.078), (-5.438, 36.105), (-5.448, 36.13), (-5.43, 36.165), (-5.40, 36.183), (-5.375, 36.175), (-5.362, 36.16),
         (-5.356, 36.145), (-5.354, 36.13), (-5.348, 36.112), (-5.343, 36.110), (-5.338, 36.125), (-5.341, 36.145), (-5.347, 36.158),
         (-5.335, 36.19), (-5.31, 36.23), (-5.28, 36.27), (-5.255, 36.31), (-5.225, 36.35), (-5.19, 36.39), (-5.15, 36.42),
         (-5.10, 36.45), (-5.05, 36.47), (-5.00, 36.478), (-4.95, 36.485), (-4.90, 36.505), (-4.86, 36.507), (-4.80, 36.50),
         (-4.74, 36.49), (-4.69, 36.50), (-4.64, 36.52), (-4.615, 36.545), (-4.585, 36.575), (-4.545, 36.595), (-4.51, 36.61),
         (-4.48, 36.64), (-4.462, 36.67), (-4.435, 36.70), (-4.415, 36.715), (-4.38, 36.722), (-4.33, 36.72), (-4.27, 36.716),
         (-4.20, 36.728), (-4.12, 36.738), (-4.06, 36.745), (-3.99, 36.748), (-3.93, 36.752), (-3.87, 36.745), (-3.80, 36.735),
         (-3.72, 36.732), (-3.60, 36.73), (-3.50, 36.72), (-3.50, 37.30), (-6.10, 37.30)]
AFRICA = [(-6.10, 35.70), (-5.95, 35.74), (-5.925, 35.79), (-5.88, 35.80), (-5.84, 35.79), (-5.81, 35.78), (-5.78, 35.79),
          (-5.72, 35.81), (-5.66, 35.83), (-5.60, 35.84), (-5.55, 35.855), (-5.50, 35.875), (-5.45, 35.905), (-5.40, 35.915),
          (-5.36, 35.91), (-5.335, 35.90), (-5.31, 35.902), (-5.285, 35.898), (-5.30, 35.885), (-5.325, 35.875), (-5.345, 35.86),
          (-5.35, 35.82), (-5.34, 35.76), (-5.33, 35.70), (-5.30, 35.675), (-5.305, 35.64), (-5.29, 35.60), (-5.22, 35.53),
          (-5.10, 35.43), (-4.98, 35.37), (-4.85, 35.32), (-4.70, 35.24), (-4.50, 35.18), (-4.30, 35.15), (-4.10, 35.19),
          (-3.93, 35.25), (-3.80, 35.21), (-3.60, 35.20), (-3.50, 35.19), (-3.50, 34.60), (-6.10, 34.60)]
PLACES = {
    'tarifa': (-5.606, 36.013, 'Tarifa'), 'algeciras': (-5.447, 36.13, 'Algeciras'), 'gibraltar': (-5.350, 36.135, 'Gibraltar'),
    'la linea': (-5.348, 36.165, 'La Línea'), 'sotogrande': (-5.27, 36.29, 'Sotogrande'), 'manilva': (-5.235, 36.35, 'Manilva'),
    'casares': (-5.27, 36.445, 'Casares'), 'estepona': (-5.146, 36.426, 'Estepona'), 'san pedro': (-4.99, 36.485, 'San Pedro'),
    'puerto banus': (-4.952, 36.487, 'Puerto Banús'), 'marbella': (-4.883, 36.51, 'Marbella'), 'ronda': (-5.166, 36.742, 'Ronda'),
    'mijas': (-4.637, 36.596, 'Mijas'), 'fuengirola': (-4.625, 36.54, 'Fuengirola'), 'benalmadena': (-4.53, 36.60, 'Benalmádena'),
    'torremolinos': (-4.50, 36.623, 'Torremolinos'), 'malaga': (-4.421, 36.72, 'Málaga'), 'rincon': (-4.27, 36.716, 'Rincón de la Victoria'),
    'torre del mar': (-4.09, 36.74, 'Torre del Mar'), 'nerja': (-3.876, 36.748, 'Nerja'), 'frigiliana': (-3.894, 36.79, 'Frigiliana'),
    'tanger': (-5.80, 35.77, 'Tanger'), 'ceuta': (-5.31, 35.89, 'Ceuta'), 'dzebel musa': (-5.41, 35.89, 'Dżebel Musa'),
    'jebel musa': (-5.41, 35.89, 'Dżebel Musa'), 'tetuan': (-5.37, 35.57, 'Tetuan'), 'sierra blanca': (-4.92, 36.56, 'La Concha'),
    'elviria': (-4.78, 36.505, 'Elviria'), 'cabopino': (-4.74, 36.49, 'Cabopino'), 'alhaurin': (-4.68, 36.64, 'Alhaurín'),
}
def place(p):
    if isinstance(p, dict) and 'lon' in p: return p['lon'], p['lat'], p.get('label', p.get('name', ''))
    name = p['name'] if isinstance(p, dict) else p
    key = nz(name).replace('_', ' ')
    for k, v in PLACES.items():
        if nz(k) == key: return v[0], v[1], (p.get('label') if isinstance(p, dict) and p.get('label') else v[2])
    raise SystemExit(f'Mapa: nie znam miejsca „{name}” – podaj {{"name":..,"lon":..,"lat":..}}')

def map_svg(b, bid, th, MW, MH):
    pts = [place(p) for p in b['pins']]
    if b.get('bbox'):
        lo0, la0, lo1, la1 = b['bbox']
    else:
        los = [p[0] for p in pts]; las = [p[1] for p in pts]
        lo0, lo1 = min(los) - 0.22, max(los) + 0.22; la0, la1 = min(las) - 0.16, max(las) + 0.16
        if lo1 - lo0 < 0.9: c = (lo0 + lo1) / 2; lo0, lo1 = c - 0.45, c + 0.45
    kx = math.cos(math.radians(36.3))
    # dopasuj proporcje do ramki
    want = MW / MH; cur = (lo1 - lo0) * kx / (la1 - la0)
    if cur > want:
        c = (la0 + la1) / 2; hh = (lo1 - lo0) * kx / want / 2; la0, la1 = c - hh, c + hh
    else:
        c = (lo0 + lo1) / 2; ww = (la1 - la0) * want / kx / 2; lo0, lo1 = c - ww, c + ww
    X = lambda lo: (lo - lo0) * kx / ((lo1 - lo0) * kx) * MW
    Y = lambda la: (la1 - la) / (la1 - la0) * MH
    poly = lambda P: ' '.join(f'{X(a):.1f},{Y(c):.1f}' for a, c in P)
    lab = []
    for txt, lo, la in b.get('labels', [['HISZPANIA', -4.85, 36.78], ['MAROKO', -5.15, 35.62], ['MORZE ŚRÓDZIEMNE', -4.55, 36.25], ['CIEŚNINA', -5.62, 35.93]]):
        if lo0 < lo < lo1 and la0 < la < la1:
            lab.append(f'<text x="{X(lo):.0f}" y="{Y(la):.0f}" class="mlab">{html.escape(txt)}</text>')
    pins, pinsd = [], []
    for i, (lo, la, name) in enumerate(pts):
        x, y = X(lo), Y(la)
        anchor = 'end' if x > MW * 0.72 else 'start'; dx = -26 if anchor == 'end' else 26
        pins.append(f'<g id="{bid}p{i}" transform="translate({x:.1f} {y:.1f})" style="opacity:0"><ellipse cx="3" cy="4" rx="13" ry="6" fill="rgba(0,0,0,.25)"/>'
                    f'<path d="M0 0 L0 -34" stroke="#555" stroke-width="3"/><circle cx="0" cy="-38" r="14" fill="{th["red"]}" stroke="#7a130b" stroke-width="2"/>'
                    f'<circle cx="-4" cy="-42" r="4" fill="rgba(255,255,255,.6)"/></g>'
                    f'<text id="{bid}l{i}" x="{x + dx:.1f}" y="{y - 30:.1f}" text-anchor="{anchor}" class="mpl"></text>')
        pinsd.append(dict(x=round(x, 1), y=round(y, 1), label=name))
    routes, routesd = [], []
    for i, r in enumerate(b.get('routes', [])):
        a, c = pinsd[r['from']], pinsd[r['to']]
        ax, ay, bx, by = a['x'], a['y'] - 38, c['x'], c['y'] - 38
        routes.append(f'<line id="{bid}r{i}" x1="{ax}" y1="{ay}" x2="{ax}" y2="{ay}" stroke="{th["red"]}" stroke-width="6" stroke-dasharray="16 11" stroke-linecap="round" style="opacity:0"/>')
        if r.get('label'):
            routes.append(f'<g id="{bid}rl{i}" style="opacity:0"><rect x="-{len(r["label"]) * 15 + 22}" y="-34" width="{len(r["label"]) * 30 + 44}" height="62" fill="{th["yel"]}"/>'
                          f'<text x="0" y="10" text-anchor="middle" class="mrl">{html.escape(r["label"])}</text></g>')
        routesd.append(dict(ax=ax, ay=ay, bx=bx, by=by, mx=round((ax + bx) / 2 + r.get('dx', 0), 1), my=round((ay + by) / 2 + r.get('dy', 0), 1), at=r))
    hatch = f'<pattern id="{bid}h" width="14" height="14" patternUnits="userSpaceOnUse"><path d="M0 7 H14" stroke="rgba(40,60,70,.16)" stroke-width="2"/></pattern>'
    svg = (f'<svg viewBox="0 0 {MW} {MH}" width="{MW}" height="{MH}" style="display:block"><defs>{hatch}</defs>'
           f'<rect width="{MW}" height="{MH}" fill="{th["sea"]}"/><rect width="{MW}" height="{MH}" fill="url(#{bid}h)"/>'
           f'<polygon points="{poly(SPAIN)}" fill="{th["land"]}" stroke="{th["ink"]}" stroke-width="3" stroke-linejoin="round"/>'
           f'<polygon points="{poly(AFRICA)}" fill="{th["land"]}" stroke="{th["ink"]}" stroke-width="3" stroke-linejoin="round"/>'
           + ''.join(lab) + ''.join(routes) + ''.join(pins) + '</svg>')
    return svg, pinsd, routesd

# ---------------------------------------------------------------- elementy
SIZES = {'l': 800, 'm': 480, 's': 420, 'xl': 940}
DEF_PHOTO = ['l', 'm', 'm', 'l', 's', 's']

def md(s):  # *słowo* → podkreślenie, _słowo_ → kursywa szeryfowa
    s = html.escape(s)
    s = re.sub(r'\*(.+?)\*', r'<u>\1</u>', s)
    s = re.sub(r'_(.+?)_', r'<em>\1</em>', s)
    return s

def build(film, outdir, words, th):
    img = os.path.join(outdir, 'img'); os.makedirs(img, exist_ok=True)
    beats = film['beats']; els = []; jb = []; creds = []
    tprev = 0.0; parent = None; nattach = 0; nphoto = 0; warn = []

    def T(b, key='at', wkey='at_word', base=None, default=None):
        if b.get(key) is not None: return float(b[key]) + float(b.get('offset', 0))
        if b.get(wkey):
            after = b.get('after', base if base is not None else tprev - 0.6)
            t = find_word(words, b[wkey], after)
            if t is None: t = find_word(words, b[wkey], 0)
            if t is None: raise SystemExit(f'Nie znalazłem słowa „{b[wkey]}” w words.json')
            return t + float(b.get('offset', 0))
        if default is not None: return default
        return tprev + 2.0

    for i, b in enumerate(beats):
        k = b['type']; bid = f'b{i}'
        t = round(T(b), 3)
        d = dict(id=bid, k=k, t=t)
        for key in ('rot', 'gap', 'x', 'dy', 'dx', 'pos', 'newrow', 'cam'):
            if key in b: d[key] = b[key]
        if k == 'end':
            d['question'] = b.get('question', ''); jb.append(d); tprev = t; continue
        if k in ('stamp', 'sticker'):
            if parent is None: raise SystemExit(f'{k} musi stać po elemencie, do którego się przypina')
            d.update(attach=True, parent=parent, n=nattach); nattach += 1
            txt = html.escape(b['text'])
            if k == 'stamp':
                col = b.get('color') or (th['stamp2'] if b.get('green') else th['stamp'])
                els.append(f'<div class="e stamp" id="{bid}" style="color:{col};font-size:{b.get("fs", 54)}px">{txt}</div>')
            else:
                els.append(f'<div class="e sticker" id="{bid}" style="font-size:{b.get("fs", 46)}px">{txt}</div>')
            jb.append(d); tprev = t; continue
        parent = bid
        if k == 'photo':
            size = b.get('size') or DEF_PHOTO[nphoto % len(DEF_PHOTO)]; nphoto += 1
            w = SIZES[size]; aspect = b.get('aspect', 1.0 if size == 's' else 4 / 3)
            fn = f'{bid}.jpg'; prep_photo(b['src'], os.path.join(img, fn), aspect, w, b.get('pos', '50% 50%'))
            c = b.get('credit') or credit_for(photo_src(b['src']))
            if c: creds.append(c)
            pad = 22 if w < 600 else 26
            els.append(f'<div class="e paper photo" id="{bid}" style="width:{w}px;padding:{pad}px {pad}px {int(pad * 3.4)}px"><div class=pin></div>'
                       f'<div class=imw><img src="img/{fn}" style="aspect-ratio:{aspect:.4f}"></div><div class=cap style="font-size:{34 if w < 600 else 40}px;bottom:{int(pad * 1.1)}px;left:{pad + 6}px"></div></div>')
            d.update(cap=b.get('caption', ''), pairable=w <= 560)
        elif k == 'note':
            txt = b['text']; n = len(txt)
            fs = b.get('fs') or (74 if n <= 14 else 62 if n <= 26 else 52 if n <= 48 else 44)
            w = b.get('w') or (640 if n <= 18 and not b.get('lab') else 860)
            cls = 'paper note dark' if b.get('dark') else ('paper note folder' if b.get('folder') else 'paper note')
            lab = f'<div class=lab></div>' if b.get('lab') else ''
            els.append(f'<div class="e {cls}" id="{bid}" style="width:{w}px"><div class=pin></div>{lab}'
                       f'<div class=txtw style="font-size:{fs}px"><div class=ghost>{html.escape(txt)}</div><div class=txt></div></div></div>')
            tt = round(T(b, 'type_at', 'type_word', base=t - 0.6, default=t + (0.55 if b.get('lab') else 0.3)), 3)
            d.update(lab=b.get('lab', ''), text=txt, tt=tt, td=round(b.get('type_dur', min(1.8, max(0.5, n * 0.05))), 2), pairable=w <= 560)
        elif k == 'counter':
            fr, to = float(b.get('from', 0)), float(b['to']); dec = int(b.get('dec', 0))
            cells = b.get('cells', to <= 80 and to == int(to) and dec == 0 and to >= 3)
            cw = b.get('w', 860 if cells else 520)
            cells_html = f'<div class=cells>{"".join("<i class=cell></i>" for _ in range(int(to)))}</div>' if cells else ''
            els.append(f'<div class="e paper counter" id="{bid}" style="width:{cw}px"><div class=pin></div><div class=clab>{html.escape(b.get("label", ""))}</div>'
                       f'{cells_html}<div class=crow><span class=num>{int(fr)}</span><span class=unit>{html.escape(b.get("unit", ""))}</span></div></div>')
            tt = round(T(b, 'count_at', 'count_word', base=t - 0.6, default=t + 0.35), 3)
            d.update(**{'from': fr, 'to': to, 'dec': dec, 'tt': tt, 'td': b.get('dur', 1.3), 'pairable': cw <= 560})
        elif k == 'list':
            items = []; lis = []
            base = t - 0.6
            for j, it in enumerate(b['items']):
                it = {'text': it} if isinstance(it, str) else it
                ti = round(T(it, base=base, default=t + 0.4 + j * 0.9), 3); base = ti
                items.append(dict(text=it['text'], t=ti))
                lis.append(f'<div class=li id="{bid}i{j}" style="opacity:0"><svg class=ck viewBox="0 0 56 56"><rect x="4" y="4" width="48" height="48" rx="4"/><path d="M14 30 L25 41 L45 13"/></svg>'
                           f'<span class=itw><span class=ghost>{html.escape(it["text"])}</span><span class=it></span></span></div>')
            els.append(f'<div class="e paper list" id="{bid}" style="width:{b.get("w", 900)}px"><div class=pin></div><div class=ltitle>{html.escape(b.get("title", ""))}</div>{"".join(lis)}</div>')
            d.update(items=items)
        elif k == 'map':
            MW, MH = 900, int(b.get('h', 700))
            base = t - 0.6; pins = []
            for j, p in enumerate(b['pins']):
                p = {'name': p} if isinstance(p, str) else p
                pins.append(p)
            b2 = dict(b); b2['pins'] = pins
            svg, pinsd, routesd = map_svg(b2, bid, th, MW, MH)
            for j, p in enumerate(pins):
                pinsd[j]['t'] = round(T(p, base=base, default=t + 0.5 + j * 0.6), 3); base = pinsd[j]['t'] - 0.3
            for r in routesd:
                r['t'] = round(T(r.pop('at'), base=t - 0.6, default=t + 1.5), 3)
            els.append(f'<div class="e paper map" id="{bid}" style="width:{MW + 40}px"><div class=pin></div><div class=mtitle>{html.escape(b.get("title", "COSTA DEL SOL"))}</div>'
                       f'<div class=mapw>{svg}</div><div class=mnote>{html.escape(b.get("note", "schemat – nie w skali"))}</div></div>')
            d.update(pins=pinsd, routes=routesd)
        elif k == 'timeline':
            its = []; base = t - 0.6; tags = []
            n = len(b['items'])
            for j, it in enumerate(b['items']):
                ti = round(T(it, base=base, default=t + 0.5 + j * 0.8), 3); base = ti
                its.append(dict(t=ti, label=it.get('label', '')))
                left = 170 + j * (620 / max(1, n - 1)) if n > 1 else 480
                up = j % 2 == 0
                tags.append(f'<div class="tl-tag {"up" if up else "down"}" id="{bid}i{j}" style="left:{left:.0f}px;opacity:0"><div class=tl-pin></div>'
                            f'<div class=tl-card><div class=tl-year>{html.escape(str(it.get("year", "")))}</div><div class=tl-labw><span class=ghost>{html.escape(it.get("label", ""))}</span><span class=tl-lab></span></div></div></div>')
            els.append(f'<div class="e paper timeline" id="{bid}" style="width:980px"><div class=pin></div><div class=ltitle>{html.escape(b.get("title", ""))}</div>'
                       f'<div class=tl-area><div class=tl-line></div>{"".join(tags)}</div></div>')
            d.update(items=its)
        elif k == 'money':
            style = b.get('style', 'notes')
            if style == 'clip':
                lines = ''.join(f'<i style="width:{w}%"></i>' for w in (96, 88, 93, 70, 91, 84, 60))
                els.append(f'<div class="e paper clip" id="{bid}" style="width:{b.get("w", 760)}px"><div class=pin></div><div class=clip-m>{html.escape(b.get("kicker", "WYCINEK PRASOWY"))}</div>'
                           f'<div class=clip-hw><div class="clip-h ghost">{html.escape(b.get("headline", ""))}</div><div class="clip-h live"></div></div><div class=clip-l>{lines}</div></div>')
                d['headline'] = b.get('headline', '')
            else:
                vals = b.get('notes', [500, 200, 100, 50])
                cols = {500: '#a97fb3', 200: '#d8b24a', 100: '#5f9e6e', 50: '#e08a3c', 20: '#4f7fbf', 10: '#c9605a', 5: '#8a8f99'}
                ns = ''.join(f'<div class=note-b data-r="{r}" style="left:{40 + j * 70}px;top:{40 + j * 34}px;--c:{cols.get(v, "#7fa07f")};opacity:0"><b>{v}</b><span>€</span><i></i></div>'
                             for j, (v, r) in enumerate(zip(vals, [-9, 5, -3, 8, -6])))
                els.append(f'<div class="e money" id="{bid}" style="width:{b.get("w", 760)}px;height:{360 + len(vals) * 34}px"><div class=pin style="display:none"></div>{ns}'
                           + (f'<div class=amount style="opacity:0">{html.escape(b["amount"])}</div>' if b.get('amount') else '') + '</div>')
            d['amount_t'] = round(T(b, 'amount_at', 'amount_word', base=t - 0.6, default=t + 0.9), 3)
            d['pairable'] = b.get('w', 760) <= 560
        else:
            raise SystemExit(f'Nieznany typ elementu: {k}')
        jb.append(d); tprev = t
    # kontrola rytmu
    mt = [x['t'] for x in jb if x['k'] not in ('end',)]
    for x in jb:
        for key in ('items', 'pins', 'routes'):
            mt += [q['t'] for q in x.get(key, []) or []]
    mt = sorted(mt)
    for a, c in zip(mt, mt[1:]):
        if c - a > 3.05: warn.append(f'przerwa {c - a:.1f} s bez nowego elementu ({a:.1f}→{c:.1f})')
    return els, jb, creds, warn

CSS = r'''
html,body{margin:0;width:%(W)dpx;height:%(H)dpx;overflow:hidden;background:%(bg)s;font-family:I;-webkit-font-smoothing:antialiased}
#stage{position:absolute;inset:0;overflow:hidden}
#board{position:absolute;left:0;top:0;width:%(W)dpx;transform-origin:0 0;background:%(bg)s;will-change:transform}
#board:before{content:"";position:absolute;inset:0;background-image:radial-gradient(%(dots)s 1px,transparent 1.7px);background-size:7px 7px}
#threads{position:absolute;left:0;top:0;z-index:5;pointer-events:none;overflow:visible}
.th{fill:none;stroke:%(thread)s;stroke-width:4.5;stroke-linecap:round}.ths{fill:none;stroke:rgba(0,0,0,.35);stroke-width:4;stroke-linecap:round}
.e{position:absolute;opacity:0;box-sizing:border-box;transform-origin:50%% 40%%}
.paper{background:%(paper)s;color:%(ink)s;font-family:T;z-index:3}
.paper:after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(135deg,rgba(255,255,255,.18),transparent 40%%,rgba(0,0,0,.05))}
.pin{position:absolute;width:30px;height:30px;border-radius:50%%;background:radial-gradient(circle at 35%% 32%%,#ff7a6a,#b0180d 60%%,#6d0b05);box-shadow:3px 6px 7px rgba(0,0,0,.55);left:50%%;top:-13px;margin-left:-15px;z-index:9;opacity:0}
.photo .imw{overflow:hidden;background:#222}.photo img{display:block;width:100%%;transform-origin:50%% 50%%}
.photo .cap{position:absolute;right:20px;white-space:nowrap;overflow:hidden;line-height:1.1}
.note{padding:46px 50px 48px}.note .lab{font-size:32px;opacity:.72;margin-bottom:16px;line-height:1.25}
.txtw{position:relative;line-height:1.18}.txtw .ghost{visibility:hidden}.txtw .txt{position:absolute;left:0;top:0;right:0}
.ghost{visibility:hidden}
.dark{background:#1d1a16;color:#efe6d2}.folder{background:%(folder)s;border-radius:0 22px 0 0}
.stamp{font-family:I;font-weight:900;border:9px solid;padding:8px 28px;letter-spacing:.06em;border-radius:10px;white-space:nowrap;z-index:7;background:rgba(239,230,210,.0);text-transform:uppercase;
 -webkit-mask-image:radial-gradient(circle at 30%% 40%%,#000 55%%,rgba(0,0,0,.72) 75%%);mix-blend-mode:%(stampblend)s}
.sticker{background:%(yel)s;color:#171513;font-weight:900;padding:14px 28px;box-shadow:6px 12px 22px rgba(0,0,0,.45);z-index:8;white-space:nowrap;text-transform:uppercase;letter-spacing:.01em}
.counter{padding:40px 50px 34px}.clab{font-size:36px;line-height:1.2}.crow{display:flex;align-items:baseline;justify-content:flex-end;gap:18px;margin-top:10px}
.num{font-family:I;font-weight:900;font-size:150px;line-height:1;letter-spacing:-.03em;font-variant-numeric:tabular-nums}.unit{font-size:46px}
.cells{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}.cell{display:block;width:52px;height:44px;background:%(red)s;border:2px solid rgba(0,0,0,.35);border-radius:4px;opacity:0}
.list{padding:44px 52px 40px}.ltitle{font-family:I;font-weight:900;font-size:40px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:12px}
.li{display:flex;align-items:center;gap:22px;font-size:46px;margin-top:20px;line-height:1.15}
.ck{width:56px;height:56px;flex:none}.ck rect{fill:none;stroke:%(ink)s;stroke-width:4}.ck path{fill:none;stroke:%(red)s;stroke-width:8;stroke-linecap:round;stroke-linejoin:round}
.itw{position:relative}.itw .it{position:absolute;left:0;top:0;white-space:nowrap}
.map{padding:30px 20px 24px}.mtitle{font-family:I;font-weight:900;font-size:36px;letter-spacing:.14em;margin:0 10px 18px}
.mapw{border:3px solid %(ink)s}.mnote{font-size:24px;opacity:.6;margin:12px 10px 0;text-align:right}
.mlab{font-family:T;font-size:28px;letter-spacing:.3em;fill:rgba(30,30,30,.55);text-anchor:middle}
.mpl{font-family:T;font-size:36px;fill:%(ink)s;paint-order:stroke;stroke:%(land)s;stroke-width:8px}.mrl{font-family:I;font-weight:900;font-size:40px;fill:#171513}
.timeline{padding:40px 30px 30px}.tl-area{position:relative;height:470px}.tl-line{position:absolute;left:10px;right:10px;top:235px;height:5px;background:%(thread)s;transform-origin:0 50%%;box-shadow:0 5px 4px rgba(0,0,0,.25)}
.tl-tag{position:absolute;top:235px;width:300px;transform-origin:50%% 0}.tl-pin{position:absolute;left:50%%;top:-12px;margin-left:-12px;width:24px;height:24px;border-radius:50%%;background:radial-gradient(circle at 35%% 32%%,#ff7a6a,#b0180d 60%%,#6d0b05);z-index:2}
.tl-card{position:absolute;left:0;width:300px;background:%(paper2)s;padding:18px 18px 20px;box-sizing:border-box;box-shadow:4px 8px 14px rgba(0,0,0,.3);text-align:center}
.tl-tag.up .tl-card{bottom:22px}.tl-tag.down .tl-card{top:22px}
.tl-year{font-family:I;font-weight:900;font-size:66px;line-height:1;color:%(red)s}.tl-labw{position:relative;font-size:34px;margin-top:8px;line-height:1.15}.tl-lab{position:absolute;left:0;right:0;top:0}
.money{z-index:3}.note-b{position:absolute;width:520px;height:250px;border-radius:12px;background:linear-gradient(135deg,var(--c),color-mix(in srgb,var(--c) 70%%,#000));box-shadow:6px 12px 24px rgba(0,0,0,.45);overflow:hidden;color:rgba(255,255,255,.92)}
.note-b b{position:absolute;left:28px;top:18px;font-family:I;font-weight:900;font-size:84px}.note-b span{position:absolute;right:34px;bottom:10px;font-family:I;font-weight:900;font-size:120px;opacity:.5}
.note-b i{position:absolute;right:110px;top:40px;width:150px;height:150px;border-radius:50%%;border:6px solid rgba(255,255,255,.35)}
.note-b:before{content:"";position:absolute;inset:14px;border:3px solid rgba(255,255,255,.4);border-radius:8px}
.amount{position:absolute;right:10px;bottom:10px;background:%(yel)s;color:#171513;font-family:I;font-weight:900;font-size:64px;padding:12px 28px;box-shadow:6px 12px 22px rgba(0,0,0,.45);z-index:3}
.clip{padding:34px 40px 40px;background:#f3eee2;clip-path:polygon(0 2%%,4%% 0,9%% 1.5%%,15%% 0,22%% 1%%,30%% 0,38%% 1.6%%,47%% 0,55%% 1%%,63%% 0,71%% 1.4%%,80%% 0,88%% 1.2%%,95%% 0,100%% 1.5%%,99%% 50%%,100%% 98%%,94%% 100%%,86%% 98.5%%,77%% 100%%,68%% 98.8%%,58%% 100%%,49%% 98.6%%,40%% 100%%,31%% 98.7%%,22%% 100%%,13%% 98.5%%,5%% 100%%,0 98%%)}
.clip-m{font-family:I;font-weight:800;font-size:22px;letter-spacing:.3em;border-bottom:3px double %(ink)s;padding-bottom:10px}
.clip-hw{position:relative;margin-top:18px}.clip-h{font-family:PF;font-weight:700;font-size:60px;line-height:1.08}.clip-h.live{position:absolute;left:0;top:0;right:0}
.clip-l i{display:block;height:14px;background:rgba(0,0,0,.16);margin-top:16px}
#vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50%% 42%%,transparent 52%%,%(vig)s 100%%);z-index:20}
#top{position:absolute;left:0;right:0;top:0;height:230px;background:linear-gradient(180deg,%(topbg)s,transparent);display:flex;justify-content:space-between;align-items:flex-start;padding:70px 64px 0;box-sizing:border-box;color:%(top)s;font-weight:800;font-size:24px;letter-spacing:.22em;z-index:21}
#top .b{font-family:CG;font-weight:600;font-size:44px;letter-spacing:.08em;margin-top:-10px}#top .b i{color:%(brandy)s;font-style:italic}
#cr{position:absolute;right:16px;top:330px;writing-mode:vertical-rl;font-size:15px;color:%(top)s;opacity:.55;white-space:nowrap;letter-spacing:.08em;z-index:21;font-weight:800}
#cap{position:absolute;left:50%%;top:%(capy)dpx;transform:translateX(-50%%);width:max-content;max-width:840px;text-align:center;font-weight:900;font-size:66px;line-height:1.12;color:#fff;text-transform:uppercase;letter-spacing:-.01em;
 background:rgba(12,9,6,.8);padding:20px 30px 22px;border-radius:18px;text-shadow:0 4px 0 #000;z-index:30;opacity:0;box-sizing:border-box}
#cap .on{color:%(yel)s}
#dim{position:absolute;inset:0;background:#0b0806;opacity:0;z-index:25}
#end{position:absolute;left:50%%;top:470px;width:900px;transform:translateX(-50%%);opacity:0;z-index:31;text-align:center;color:#efe6d2}
#end .eb{font-family:CG;font-weight:600;font-size:76px;letter-spacing:.06em}#end .eb i{color:%(yel)s}
#end .ef{font-weight:900;font-size:86px;line-height:1.02;margin-top:26px;text-transform:uppercase}
#end .eh{display:inline-block;margin-top:22px;font-weight:900;font-size:60px;color:#171513;background:%(yel)s;padding:8px 26px}
#endq{margin:70px auto 0;width:820px;background:%(paper)s;color:%(ink)s;font-family:T;font-size:52px;line-height:1.2;padding:44px 46px;box-sizing:border-box;box-shadow:8px 18px 34px rgba(0,0,0,.6);position:relative;opacity:0}
#endq .pin{opacity:1}#endq small{display:block;font-family:I;font-weight:900;font-size:30px;letter-spacing:.12em;color:%(red)s;margin-top:20px}
#enda{font-size:70px;margin-top:14px;opacity:0;color:%(yel)s;font-weight:900}
#hook{position:absolute;inset:0;z-index:40;background:%(hookbg)s;overflow:hidden}
#hbg{position:absolute;inset:-2%%;background-size:cover;background-position:center;filter:%(hookfilt)s}
#hook .tint{position:absolute;inset:0;background:%(hooktint)s}
#hook .grain{position:absolute;inset:0;opacity:.2;mix-blend-mode:overlay}
#hook .hb{position:absolute;left:64px;top:150px;font-family:CG;font-weight:600;font-size:44px;letter-spacing:.08em;color:#f4f1ea}#hook .hb i{color:%(brandy)s;font-style:italic}
#hscrap{position:absolute;right:70px;top:300px;background:#efe9dc;padding:16px 16px 46px;box-shadow:0 18px 40px rgba(0,0,0,.55)}
#hscrap img{display:block;width:400px;height:300px;object-fit:cover;filter:%(hookfilt)s}
#hook .hx{position:absolute;left:64px;right:64px;top:%(hooky)dpx;color:#f4f1ea}
#hook .lab{display:inline-block;font-family:I;font-weight:600;font-size:40px;line-height:1.05;padding:8px 16px 10px}
#hook .yel{background:#f2e35b;color:#2f45c9}#hook .blue{background:#5b7cff;color:#fff}
#hook h1{font-family:O;font-weight:600;font-size:%(hookfs)dpx;line-height:.98;letter-spacing:-.02em;margin:26px 0 30px}
#hook h1 .hw{display:inline-block}#hook h1 .hl{display:block}
#hook h1 u{text-decoration-thickness:7px;text-underline-offset:13px}
#hook h1 em{font-family:CG;font-style:italic;font-weight:600;letter-spacing:-.01em;font-size:1.04em}
#hook .hcr{position:absolute;right:28px;bottom:250px;font-family:I;font-weight:600;font-size:17px;opacity:.6;color:#f4f1ea}
'''

def page(film, th, els, jb, creds, phr, hook_end, endT, hook_html):
    tname = film.get('theme', 'noir')
    vals = dict(W=W, H=H, capy=film.get('caption_y', 1310), hooky=film.get('hook', {}).get('y', 820),
                hookfs=film.get('hook', {}).get('fs', 132), stampblend='multiply' if tname == 'noir' else 'normal',
                topbg='rgba(0,0,0,.62)' if tname == 'noir' else 'rgba(239,227,204,.95)',
                brandy='#F6C343' if tname == 'noir' else '#C9A24A',
                hookfilt=film.get('hook_filter') or ('grayscale(1) contrast(1.12) brightness(.95)' if tname == 'noir' else 'contrast(1.05) saturate(1.05)'),
                hooktint='linear-gradient(180deg,rgba(8,10,20,.5),rgba(8,10,20,.12) 30%,rgba(8,10,20,.35) 50%,rgba(8,10,20,.93) 76%)' if tname == 'noir'
                else 'linear-gradient(180deg,rgba(10,18,48,.45),rgba(10,18,48,.15) 36%,rgba(10,18,48,.92) 72%)',
                **th)
    css = fonts_css() + (CSS % vals)
    cfg = dict(W=W, H=H, beats=jb, phrases=phr, hookEnd=hook_end, endT=endT, HC=film.get('focus_y', 790), VIS=film.get('visible_h', 1000),
               hookMaxH=film.get('hook', {}).get('max_h', 560), y0=300, gap=film.get('gap', 120), zmax=film.get('zoom_max', 1.12), zmin=0.7, red=th['red'], ink=th['ink'],
               shadow=th['shadow'], photoFilter=film.get('photo_filter') or th['filt'],
               capFrom=hook_end - 0.1 if not film.get('captions_in_hook') else 0)
    label = html.escape(film.get('label', 'CZY WIESZ?'))
    end = next((b for b in jb if b['k'] == 'end'), {})
    q = html.escape(end.get('question') or film.get('question', ''))
    endq = f'<div id=endq><div class=pin></div>{q}<small>NAPISZ W KOMENTARZU</small></div><div id=enda>↓</div>' if q else ''
    cr = ('FOT. ' + ' · '.join(dict.fromkeys(creds)) + ' · WIKIMEDIA COMMONS · ZDJĘCIA ILUSTRACYJNE') if creds else ''
    cr = film.get('credits_line', cr)
    rt = open(os.path.join(HERE, 'tpl', 'runtime.js')).read()
    body = (f'<div id=stage><div id=board><svg id=threads width="{W}" height="100"></svg>{"".join(els)}</div></div>'
            f'<div id=vig></div><div id=top><span class=b>SOL <i>y</i> SÓL</span><span>{label}</span></div>'
            f'<div id=cr>{html.escape(cr.upper())}</div><div id=cap></div><div id=dim></div>'
            f'<div id=end><div class=eb>SOL <i>y</i> SÓL</div><div class=ef>{html.escape(film.get("end_title", "Obserwuj"))}</div>'
            f'<div class=eh>@solysol.pl</div>{endq}</div>{hook_html}')
    return (f'<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body>{body}'
            f'<script>window.CFG={json.dumps(cfg, ensure_ascii=False)};</script><script>{rt}</script></body></html>')

def hook_html(film, outdir):
    hk = film.get('hook')
    if not hk: return ''
    os.makedirs(os.path.join(outdir, 'img'), exist_ok=True)
    bg = ''
    if hk.get('photo'):
        prep_photo(hk['photo'], os.path.join(outdir, 'img', 'hook.jpg'), 1080 / 1920, 1080, hk.get('pos', '50% 50%'))
        bg = 'img/hook.jpg'
    scrap = ''
    if hk.get('scrap'):
        prep_photo(hk['scrap'], os.path.join(outdir, 'img', 'hscrap.jpg'), 4 / 3, 400)
        scrap = '<div id=hscrap><img src="img/hscrap.jpg"></div>'
    def words(line):
        parts = re.split(r'(\s+)', md(line))
        # nie rozbijaj znaczników <u>/<em> – owijamy całe tokeny między spacjami
        out, buf = [], ''
        for p in md(line).split(' '):
            out.append(f'<span class=hw>{p}</span>')
        return ' '.join(out)
    lines = [x for x in [hk.get('line1', ''), hk.get('line2', '')] if x]
    lines = [p for x in lines for p in x.split('|')]  # „|” = ręczne łamanie
    h1 = ''.join(f'<span class=hl>{words(x)}</span>' for x in lines)
    cr = credit_for(photo_src(hk['photo'])) if hk.get('photo') else None
    lab_top = html.escape(hk.get('tag', '▶ włącz dźwięk'))
    lab_bot = html.escape(hk.get('series', film.get('series', 'Czy wiesz? · Costa del Sol')))
    grain = ('<svg class=grain width=1080 height=1920><filter id=gn><feTurbulence type=fractalNoise baseFrequency=.9 numOctaves=3 stitchTiles=stitch/></filter>'
             '<rect width=100% height=100% filter=url(#gn)/></svg>')
    return (f'<div id=hook><div id=hbg style="background-image:url({bg})"></div><div class=tint></div>{grain}'
            f'<div class=hb>SOL <i>y</i> SÓL</div>{scrap}<div class=hx><span class="lab yel">{lab_top}</span>'
            f'<h1>{h1}</h1><span class="lab blue">{lab_bot}</span></div>'
            + (f'<div class=hcr>Fot. {html.escape(cr)} / Wikimedia Commons</div>' if cr else '') + '</div>')

# ---------------------------------------------------------------- render
def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode: sys.stderr.write(r.stderr[-3000:]); raise SystemExit(f'Błąd: {" ".join(cmd[:4])}…')
    return r

def render_video(outdir, dur, workers, seg_s=6):
    nf = int(round(dur * FPS)); seg = seg_s * FPS
    segs = [(s, min(nf, s + seg)) for s in range(0, nf, seg)]
    segdir = os.path.join(outdir, 'seg'); shutil.rmtree(segdir, ignore_errors=True); os.makedirs(segdir)
    jobs = [[] for _ in range(workers)]
    # ciągłe bloki na worker (mniej przeładowań przeglądarki)
    per = math.ceil(len(segs) / workers)
    for i, s in enumerate(segs): jobs[min(workers - 1, i // per)].append((i, s))
    procs = []
    for j in jobs:
        if not j: continue
        arg = ','.join(f'{a}:{b}:{segdir}/s{i:03d}.mp4' for i, (a, b) in j)
        procs.append(subprocess.Popen(['node', os.path.join(HERE, 'render.js'), os.path.join(outdir, 'index.html'), str(FPS), str(W), str(H), arg]))
    for p in procs:
        if p.wait(): raise SystemExit('Render klatek nie powiódł się')
    with open(os.path.join(segdir, 'list.txt'), 'w') as f:
        for i in range(len(segs)): f.write(f"file 's{i:03d}.mp4'\n")
    run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(segdir, 'list.txt'), '-c', 'copy', os.path.join(outdir, 'video.mp4')])

def mux(film, outdir, dur, audio_end, speed):
    music = film.get('music') or os.path.join(REPO, '_assets', 'zagadki', 'noir-bed.mp3')
    music = music if os.path.isabs(music) else os.path.join(REPO, music)
    vol = float(film.get('music_volume', 0.3))
    va = film['audio'] if os.path.isabs(film['audio']) else os.path.join(REPO, film['audio'])
    tempo = f',atempo={speed}' if abs(speed - 1) > 1e-3 else ''
    trim = f'atrim=0:{audio_end},' if audio_end else ''
    fc = (f'[1:a]{trim}asetpts=N/SR/TB{tempo},aresample=48000,apad=whole_dur={dur}[v];'
          f'[2:a]aresample=48000,volume={vol},afade=t=in:d=0.4,afade=t=out:st={max(0, dur - 1.6):.2f}:d=1.6[m];'
          f'[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[a]')
    out = os.path.join(outdir, 'reel.mp4')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(outdir, 'video.mp4'), '-i', va, '-stream_loop', '-1', '-i', music,
         '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-t', f'{dur:.3f}',
         '-movflags', '+faststart', out])
    if os.path.getsize(out) > MAX_BYTES:
        # STANDARD 2b: zostaje 1080×1920, kodowanie dwuprzebiegowe (ok. 380 kb/s), 720p tylko w ostateczności
        vk = max(250, int(3.75 * 8 * 1024 * 1024 / dur / 1000) - 128 - 15)
        print(f'reel.mp4 = {os.path.getsize(out) / 1e6:.2f} MB > 4 MB → 2 przebiegi 1080×1920 @ {vk} kb/s')
        tmp = os.path.join(outdir, 'reel2p.mp4'); plog = os.path.join(outdir, 'x264pass')
        run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out, '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', f'{vk}k', '-pass', '1',
             '-passlogfile', plog, '-pix_fmt', 'yuv420p', '-an', '-f', 'mp4', os.devnull])
        run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out, '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', f'{vk}k', '-pass', '2',
             '-passlogfile', plog, '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', tmp])
        if os.path.getsize(tmp) > MAX_BYTES:
            print('2 przebiegi nadal > 4 MB → 720×1280')
            run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out, '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast',
                 '-crf', '30', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', tmp])
        os.replace(tmp, out)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out, '-vf', 'fps=1/4,scale=270:480,tile=7x2', '-frames:v', '1', '-q:v', '3', os.path.join(outdir, 'sheet.jpg')])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out, '-vf', 'scale=540:960', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30',
         '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', os.path.join(outdir, 'preview.mp4')])
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('film'); ap.add_argument('out')
    ap.add_argument('--stills', help='tylko klatki kontrolne, np. 1,4.5,9')
    ap.add_argument('--workers', type=int, default=max(1, min(3, os.cpu_count() or 2)))
    ap.add_argument('--no-video', action='store_true')
    a = ap.parse_args()
    t0 = time.time()
    film = json.load(open(a.film))
    fdir = os.path.dirname(os.path.abspath(a.film))
    for key in ('audio', 'words', 'music'):
        v = film.get(key)
        if v and not os.path.isabs(v):
            for base in (fdir, REPO):
                if os.path.exists(os.path.join(base, v)): film[key] = os.path.join(base, v); break
    out = os.path.abspath(a.out); os.makedirs(out, exist_ok=True)
    th = THEMES[film.get('theme', 'noir')]
    speed = float(film.get('speed', 1.0))
    words = load_words(film['words'])
    audio_end = None
    if film.get('audio_end') is not None:
        ae = film['audio_end']
        audio_end = float(ae) if not isinstance(ae, str) else find_word(words, ae, float(film.get('audio_end_after', 0)), end=True) + 0.25
        words = [w for w in words if w[1] < audio_end]
    words = [[w[0], round(w[1] / speed, 3), round(w[2] / speed, 3)] for w in words]
    els, jb, creds, warn = build(film, out, words, th)
    first = min([b['t'] for b in jb if b['k'] != 'end'] or [3])
    hk = film.get('hook', {})
    hook_end = float(hk['until']) if isinstance(hk.get('until'), (int, float)) else (find_word(words, hk['until']) if hk.get('until') else first - 0.05)
    endb = next((b for b in jb if b['k'] == 'end'), None)
    last_word = words[-1][2] if words else 10
    endT = endb['t'] if endb and (film['beats'][jb.index(endb)].get('at') is not None or film['beats'][jb.index(endb)].get('at_word')) else last_word + 0.3
    if endb: endb['t'] = endT
    dur = round(max(endT + float((endb or {}).get('dur', film.get('end_dur', 3.2))), (audio_end or 0) / speed + 0.5), 2)
    phr = phrases(merge_caps(words, film.get('caption_merge', [])))
    open(os.path.join(out, 'index.html'), 'w').write(page(film, th, els, jb, creds, phr, hook_end, endT, hook_html(film, out)))
    info = dict(duration=dur, hook_end=round(hook_end, 2), end=round(endT, 2), elements=len([b for b in jb if b['k'] != 'end']), warnings=warn, credits=creds)
    for w_ in warn: print('UWAGA:', w_)
    print(f'film {dur:.1f} s · elementów {info["elements"]} · hak do {hook_end:.2f} s · plansza końcowa od {endT:.2f} s')
    if a.stills:
        run(['node', os.path.join(HERE, 'render.js'), os.path.join(out, 'index.html'), str(FPS), str(W), str(H), 'stills:' + a.stills + ':' + os.path.join(out, 'still')])
        print('klatki:', out + '/still_*.jpg'); return
    if a.no_video: return
    t1 = time.time()
    render_video(out, dur, a.workers)
    t2 = time.time()
    reel = mux(film, out, dur, audio_end, speed)
    t3 = time.time()
    info.update(size_mb=round(os.path.getsize(reel) / 1e6, 2), render_s=round(t2 - t1, 1), total_s=round(t3 - t0, 1),
                resolution=run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', reel]).stdout.strip())
    json.dump(info, open(os.path.join(out, 'render.json'), 'w'), ensure_ascii=False, indent=1)
    shutil.rmtree(os.path.join(out, 'seg'), ignore_errors=True)
    os.remove(os.path.join(out, 'video.mp4'))
    print(f'GOTOWE {reel} · {info["size_mb"]} MB · {info["resolution"]} · klatki {info["render_s"]} s · razem {info["total_s"]} s')

if __name__ == '__main__':
    main()
