import sys; sys.path.insert(0, '/home/claude/agents/reele'); import tab
P = lambda f, cap, t, **k: dict(k='photo', f=f, cap=cap, t=t, **k)
S = lambda f, cap, t: dict(f=f, cap=cap, t=t)
REPL = {'dwa tysiące dwadzieścia sześć': '2026', 'siedemset dziewięćdziesiąt cztery': '794', 'czterdziestoma pięcioma': '45',
        'piętnaście': '15', 'trzy miliony': '3 mln', 'Marbeji': 'Marbelli', 'Marbeja': 'Marbella', 'Maroon Five': 'Maroon 5',
        'Sol i Sól': 'Sol y Sól', 'Trzeciego września': '3 września', 'Numer pięć': 'Numer 5', 'Numer cztery': 'Numer 4',
        'Numer trzy': 'Numer 3', 'Numer dwa': 'Numer 2', 'numer jeden': 'numer 1'}

def beats(w):
    return [
        dict(k='head', t=-0.3, a='3 miliony ludzi', b='w jeden miesiąc…', tb=w('jeden'), da=0.25, fs=124, camoff=400),
        P('malaga-airport-terminal-2/01', 'Lotnisko Malaga', 0.6, nocam=True),
        dict(k='sticker', t=w('lotnisko'), text='→ PRZEZ JEDNO LOTNISKO', dy=-8, x=300),
        P('m-laga-airport/02', 'Hala odlotów', w('A') - 0.3),
        dict(k='stamp', t=w('nawet'), text='TO NIE NR 1!', dx=470, dy=60, fs=58),
        dict(k='head', t=w('Rok') - 0.1, a='2026 · Costa del Sol', b='5 dobrych wiadomości', tb=w('pięciu'), fs=96),
        P('malaga-airport-aerial-view/02', 'Costa del Sol z samolotu', w('Costa') - 0.2),
        # 5
        dict(k='rank', t=w('Numer', 11), n='5', lab='Błękitne Flagi'),
        dict(k='count', t=w('rekord') - 0.2, title='REKORD HISZPANII · 2026', n=794, unit='Błękitnych Flag', dur=1.6),
        P('blue-flag-beach-spain/03', 'Błękitna Flaga', w('Flagi') - 0.4, sub=S('playa-de-la-malagueta/03', 'La Malagueta', w('prowincji'))),
        dict(k='sticker', t=w('czterdziestoma'), text='45 PLAŻ W PROWINCJI MALAGA', dy=-8, x=90),
        # 4
        dict(k='rank', t=w('Numer', 21), n='4', lab='Malaga na talerzu'),
        dict(k='clip', t=w('Malaga', 22) - 0.1, mast='EUROPA · 2026', text='Malaga – Europejska Stolica Kultury Gastronomicznej', tt=w('Malaga', 22), td=1.9, h=420, fs=60),
        P('espeto-sardinas-malaga/03', 'Espeto – sardynki z ogniska', w('Gastronomicznej'), sub=S('mercado-de-atarazanas-malaga/06', 'Mercado de Atarazanas', w('Tytuł') + 0.2)),
        P('gdansk-long-market/06', 'Gdańsk – Długi Targ', w('Gdańsku') - 0.5),
        dict(k='stamp', t=w('Gdańsku', end=True), text='OGŁOSZONO W GDAŃSKU', sx=170, dy=40, fs=46, col=tab.NAVY),
        dict(k='sticker', t=w('Gdańska'), text='GDAŃSK 2025 → MALAGA 2026', dy=-8, x=120),
        # 3
        dict(k='rank', t=w('Numer', 30.5), n='3', lab='15 lat Starlite'),
        P('nagueles-marbella/01', 'Nagüeles, Marbella', w('Festiwal') - 0.1),
        dict(k='stamp', t=w('piętnaście'), text='15 LAT', dx=360, dy=60, fs=72),
        P('concert-stage-lights-crowd/01', 'Koncert – zdj. ilustracyjne', w('dawnym') - 0.3),
        dict(k='list', t=w('grają') - 0.1, title='STARLITE 2026', items=[('Lenny Kravitz', w('Lenny')), ('Maroon 5', w('Maroon')), ('Deep Purple', w('Deep'))]),
        # 2
        dict(k='rank', t=w('Numer', 39.5), n='2', lab='Rekord lotniska'),
        dict(k='note', t=w('Lipiec') - 0.1, lab='Miesiąc:', text='LIPIEC 2026', tt=w('Lipiec'), td=0.6, h=250, fs=80),
        P('airport-departures-board/03', 'Tablica odlotów – zdj. ilustracyjne', w('Lotnisko', 41) - 0.1, sub=S('malaga-airport-terminal-2/05', 'Płyta lotniska', w('historii') - 0.2)),
        dict(k='count', t=w('przekracza') - 0.3, title='PASAŻERÓW W LIPCU · AENA', n=3046818, unit='pierwszy raz ponad 3 mln', dur=1.3, fs=150),
        dict(k='stamp', t=w('miesiąc', 45, end=True) - 0.2, text='REKORD', dx=380, dy=-10, fs=64, r=-8),
        # 1
        dict(k='head', t=w('A', 46.5), a='A numer 1?', b='', fs=140),
        P('concert-stage-lights-crowd/05', 'Gala – zdj. ilustracyjne', w('Gala') - 0.2),
        dict(k='sticker', t=w('Premios'), text='PREMIOS JUVENTUD', dy=-8, x=360, fs=50),
        dict(k='stamp', t=w('Europie'), text='1. RAZ W EUROPIE', dx=560, dy=40, fs=50),
        dict(k='note', t=w('Trzeciego') - 0.1, lab='Data i miejsce:', text='3.09.2026 · Marbella', tt=w('Trzeciego'), td=0.9, h=250, fs=72),
        P('marbella-night/01', 'Marbella nocą', w('Marbeja') - 0.3),
        dict(k='list', t=w('Nagrody') - 0.1, title='NAGRODY ZGARNIAJĄ', items=[('Shakira', w('Shakira')), ('Karol G', w('Karol')), ('Bad Bunny', w('Bad'))]),
        dict(k='dark', t=w('Zdaniem') - 0.1, lab='Zdaniem redakcji:', text='to był rok wybrzeża.', tt=w('to', 57.5), td=0.8, h=270, fs=70),
        P('costa-del-sol-aerial-view-coastline/01', 'Costa del Sol o zachodzie', w('wybrzeża') - 0.2),
        dict(k='sticker', t=w('Która'), text='KTÓRA CIESZY CIĘ NAJBARDZIEJ? NAPISZ W KOMENTARZU', dy=-8, x=70, fs=40),
    ]

if __name__ == '__main__':
    tab.render('dobre', '/home/claude/agents/reele/tr_dobre.json', REPL, beats, 'TEMAT TYGODNIA · 2026', 'Która wiadomość cieszy Cię najbardziej? 👇', None)
