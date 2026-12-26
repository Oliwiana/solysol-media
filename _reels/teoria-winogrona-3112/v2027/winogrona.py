import sys; sys.path.insert(0, '/home/claude/agents/reele'); import tab
P = lambda f, cap, t, **k: dict(k='photo', f=f, cap=cap, t=t, **k)
S = lambda f, cap, t: dict(f=f, cap=cap, t=t)
REPL = {'tysiąc dziewięćset dziewiąty': '1909', 'tysiąc osiemset osiemdziesiąty drugi': '1882', 'tysiąc dziewięćset sześćdziesiątym drugim': '1962',
        'dwadzieścia siedem': '27', 'Dwanaście': '12', 'dwanaście': '12', 'Sol i Sól': 'Sol y Sól'}
CLOCK = 'puerta-del-sol-madrid-christmas/06'

def beats(w):
    return [
        dict(k='head', t=-0.3, a='12 winogron', b='o północy', tb=w('o'), da=0.25, fs=150, camoff=400),
        P('uvas-nochevieja/02', 'Winogrona na sylwestra', 0.5, nocam=True),
        dict(k='stamp', t=w('marketing') - 0.1, text='MARKETING?', dx=500, dy=50, fs=62),
        dict(k='sticker', t=w('kpina'), text='…CZY KPINA Z BOGACZY?', dy=-8, x=240, fs=48),
        # TEORIA
        dict(k='head', t=w('Popularna') - 0.2, a='Teoria', b='popularna wersja', tb=w('wersja'), fs=130),
        dict(k='note', t=w('rok') - 0.1, lab='Rok:', text='1909', tt=w('rok'), td=0.5, h=260, fs=120),
        P('vineyard-ronda-malaga/01', 'Winnice – zdj. ilustracyjne', w('Rolnicy') - 0.2),
        dict(k='sticker', t=w('Alicante'), text='→ ROLNICY SPOD ALICANTE', dy=-8, x=180),
        P('moscatel-de-alejandr-a-grapes/04', 'Winogrona na krzewie', w('nadwyżkę') - 0.3),
        dict(k='stamp', t=w('winogron', 11), text='NADWYŻKA', dx=460, dy=60, fs=60),
        dict(k='clip', t=w('Żeby') - 0.1, mast='REKLAMA · 1909', text='„Winogrona szczęścia” – 12 na nowy rok!', tt=w('wymyślają'), td=1.3, h=400, fs=64),
        P('uvas-nochevieja/01', 'Paczki po 12 sztuk', w('Brzmi') - 0.2),
        dict(k='sticker', t=w('reklama'), text='BRZMI JAK REKLAMA', dy=-8, x=380),
        P('uvas-nochevieja/04', 'Hurtownia owoców – zdj. ilustracyjne', w('kampania') - 0.2),
        dict(k='stamp', t=w('naprawdę'), text='FAKT', dx=330, dy=60, fs=84, col='#1f7a3a'),
        dict(k='sticker', t=w('całej'), text='→ ZWYCZAJ W CAŁEJ HISZPANII', dy=-8, x=220),
        # 1882
        dict(k='head', t=w('Ale') - 0.1, a='Ale…', b='cofnijmy się', tb=w('cofnijmy'), fs=150),
        dict(k='count', t=w('dwadzieścia') - 0.2, title='COFAMY SIĘ O 27 LAT', from_=1909, n=1882, unit='Madryt', dur=1.3, plain=True),
        P('newspaper-stack/04', 'Prasa XIX wieku – zdj. ilustracyjne', w('Madryt') - 0.1, sub=S('calle-del-carmen-madrid/05', 'Madryt', w('osiemset'))),
        dict(k='stamp', t=w('drugi'), text='1882', dx=360, dy=40, fs=80),
        P('champagne-glasses-new-year/02', 'Szampan na sylwestra', w('Bogacze') - 0.2),
        dict(k='sticker', t=w('Francji'), text='→ MODA Z FRANCJI', dy=-8, x=430),
        P('champagne-bottles/02', 'Szampan', w('szampanem') - 0.2, sub=S('moscatel-de-alejandr-a-grapes/03', 'Winogrona', w('winogronami'))),
        dict(k='note', t=w('Burmistrz') - 0.1, lab='Burmistrz Madrytu:', text='opłata za zabawę na ulicy', tt=w('Burmistrz'), td=1.4, h=330, fs=66),
        dict(k='stamp', t=w('opłatę'), text='OPŁATA', dx=360, dy=-20, fs=60, r=-7),
        P(CLOCK, 'Puerta del Sol', w('Zwykli') - 0.1, sub=S('puerta-del-sol-madrid-christmas/02', 'Plac w sylwestra', w('sylwestra', 37))),
        dict(k='sticker', t=w('wykpić'), text='→ NA ZŁOŚĆ ELITOM', dy=-8, x=110, fs=50),
        dict(k='stamp', t=w('Kpina', 42) - 0.1, text='KPINA → TRADYCJA', dx=700, dy=40, fs=50, col=tab.NAVY),
        dict(k='note', t=w('W', 44.4) - 0.1, lab='Pierwsza transmisja w telewizji:', text='1962', tt=w('tysiąc', 44.5), td=0.5, h=280, fs=120),
        P('puerta-del-sol-clock-madrid/02', 'Zegar na Puerta del Sol', w('zegar') - 0.2, sub=S('television-studio-cameras/03', 'Kamera TV – zdj. ilustr.', w('telewizji'))),
        dict(k='sticker', t=w('odlicza'), text='12 UDERZEŃ ZEGARA = 12 WINOGRON', dy=-8, x=90, fs=42),
        dict(k='dark', t=w('Werdykt') - 0.1, lab='Werdykt:', text='CZĘŚCIOWO PRAWDA', tt=w('Częściowo'), td=0.7, h=280, fs=76),
        dict(k='list', t=w('Rolnicy', 53) - 0.1, title='TEORIA KONTRA FAKTY', items=[('✓ 1909: rolnicy spopularyzowali', w('spopularyzowali')), ('✗ ale nie wymyślili – już 1882', w('wymyślili'))]),
        dict(k='stamp', t=w('wymyślili', end=True), text='PÓŁ MITU', dx=380, dy=-20, fs=60, r=-8),
        P('fireworks-night-spain/01', 'Sylwester – zdj. ilustracyjne', w('A', 57) - 0.2),
        dict(k='sticker', t=w('jesz'), text='JESZ 12 WINOGRON? NAPISZ W KOMENTARZU', dy=-8, x=70, fs=42),
    ]

if __name__ == '__main__':
    tab.render('winogrona', '/home/claude/agents/reele/tr_winogrona.json', REPL, beats, 'TEORIA KONTRA FAKTY', 'A Ty – jesz 12 winogron? 🍇', None)
