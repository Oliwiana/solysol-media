import sys,os; sys.path.insert(0,'/home/claude/w/kit'); sys.path.insert(0,'/home/claude/w'); import mk, common
M=[('Tysiąc siedemset',['1700']),('tysiąc dziewięćset siedemdziesiątego roku.',['1970','roku.']),('Drugi sierpnia',['2','sierpnia']),('Marbeja.',['Marbella.']),
   ('trzystu',['300']),('sto dwadzieścia pięć tysięcy peset.',['125','000','peset.']),('tysiąc dziewięćset sześć.',['1906.']),
   ('dziewięćset piętnaście',['915']),('pięćdziesięciu',['50']),('pięć milionów',['5','mln']),('i Sól.',['y','Sól.'])]
SP=1.25
T=common.load('/home/claude/w/banus_words.json',M,SP)
t=lambda w,a=0: mk.words(T,w,a)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
mapsvg=common.coast([('p1',70,205,'Estepona',0),('p2',250,248,'PUERTO BANÚS',1),('p3',420,248,'Marbella',0),('p4',725,140,'Málaga',0)],
 '<g id="p5" opacity="0"><path d="M400 300 L 290 300" stroke="#c0281b" stroke-width="6" fill="none"/><text x="270" y="345" font-family="T" font-size="26" fill="#c0281b">na zachód od miasta</text></g>')
sketch='''<rect x="0" y="0" width="760" height="450" fill="#ece3cf"/>
<line x1="0" y1="380" x2="760" y2="380" stroke="#1d1a16" stroke-width="4"/>
<path d="M0 395 C 120 385, 240 405, 380 395 S 640 385, 760 398" stroke="#7d9aa3" stroke-width="6" fill="none"/>
<g id="a" opacity="0"><text x="20" y="40" font-family="T" font-size="30" fill="#1d1a16">PLAN 1: wieżowce</text>
<rect x="40" y="90" width="50" height="290" fill="none" stroke="#1d1a16" stroke-width="4"/><rect x="110" y="70" width="50" height="310" fill="none" stroke="#1d1a16" stroke-width="4"/><rect x="180" y="100" width="50" height="280" fill="none" stroke="#1d1a16" stroke-width="4"/><rect x="250" y="80" width="50" height="300" fill="none" stroke="#1d1a16" stroke-width="4"/></g>
<g id="x" opacity="0"><path d="M20 70 L 320 370 M320 70 L 20 370" stroke="#c0281b" stroke-width="12"/></g>
<g id="b" opacity="0"><text x="420" y="40" font-family="T" font-size="30" fill="#1d1a16">PLAN 2: wioska</text>
<path d="M410 380 L410 320 L460 320 L460 380 M470 380 L470 300 L530 300 L530 380 M540 380 L540 330 L590 330 L590 380 M600 380 L600 310 L660 310 L660 380 M670 380 L670 335 L730 335 L730 380" stroke="#1d1a16" stroke-width="4" fill="#fffdf6"/>
<text x="430" y="270" font-family="I" font-weight="900" font-size="32" fill="#c0281b">✓ nisko, biało</text></g>'''
beats=[
 P('puerto-ban-s-aerial/01','Puerto Banús z lotu ptaka',t('I')-0.05),
 dict(k='sticker',t=t('cały')-0.1,text='→ ZNA GO CAŁY ŚWIAT',dy=-30,x=320),
 dict(k='head',t=t('2')-0.1,a='PUERTO BANÚS',b='2 sierpnia 1970',tb=t('1970')),
 dict(k='svg',t=t('Marbella.')-0.2,title='MAPA · COSTA DEL SOL',svg=mapsvg,h=600,note='schemat poglądowy',draw=[('c0',t('Marbella.'),0.5)],
      pops=[('p3',t('Marbella.')+0.2),('p2',t('zachód')),('p5',t('zachód')+0.2),('p1',t('miasta')),('p4',t('miasta')+0.2)]),
 P('puerto-ban-s/04','Nowy port · dziś',t('świętuje')-0.2),
 dict(k='stamp',t=t('otwarcie.')+0.05,text='OTWARCIE',dx=420,dy=30,fs=56),
 P('port-hercule-monaco/04','Monako · zdjęcie ilustracyjne',t('Na')-0.2),
 dict(k='list',t=t('książę')-0.25,title='LISTA GOŚCI · 2.08.1970',items=[('Rainier i Grace (Monako)',t('Rainier')),('Aga Chan',t('Aga')),('Hugh Hefner',t('Hefner,')),('Roman Polański',t('Polański')),('dr Christiaan Barnard',t('Christiaan'))]),
 dict(k='sticker',t=t('Barnard.')+0.05,text='→ RAZEM 1700 GOŚCI',dy=-20,x=330),
 dict(k='num',t=t('obsługuje')-0.3,title='KELNERZY Z SEWILLI',a=0,b=300,tn=t('obsługuje'),dur=1.0,unit='',h=400),
 P('sevilla-plaza-de-espa-a/03','Sewilla · zdjęcie ilustracyjne',t('Sewilli')-0.2),
 dict(k='sticker',t=t('wybrzeżu')-0.1,text='→ NA WYBRZEŻU BRAKOWAŁO RĄK',dy=-30,x=200,fs=40),
 dict(k='dark',t=t('Śpiewa')-0.2,lab='Na scenie:',text='MŁODY JULIO IGLESIAS',tt=t('młody'),td=0.8,h=280),
 dict(k='num',t=t('Za',23)-0.2,title='HONORARIUM ZA WYSTĘP',a=0,b=125000,tn=t('występ'),dur=1.3,unit='peset',h=400,fs=150),
 dict(k='stamp',t=t('peset.')+0.1,text='ZAPŁACONO',dx=440,dy=300,fs=48),
 P('puerto-jos-ban-s/02','Wjazd do Puerto Banús',t('Kto')-0.1),
 dict(k='dark',t=t('José')-0.2,lab='Budowniczy:',text='JOSÉ BANÚS',tt=t('José'),td=0.6,h=270),
 dict(k='sticker',t=t('przedsiębiorca')-0.1,text='→ BUDOWLANIEC Z KATALONII',dy=-30,x=230,fs=40),
 dict(k='stamp',t=t('1906.')-0.1,text='ROCZNIK 1906',dx=470,dy=170,fs=46),
 dict(k='svg',t=t('Pierwsze')-0.2,title='SZKIC · DWA POMYSŁY',svg=sketch,h=620,note='rysunek redakcji – poglądowy',draw=[],
      pops=[('a',t('Wieżowce')-0.1),('x',t('Ale')),('b',t('niskie,'))]),
 dict(k='stamp',t=t('wodą.')+0.05,text='ODRZUCONE',dx=520,dy=60,fs=48),
 P('marbella-club-hotel/05','Hotel Marbella Club',t('hotelu')-0.3),
 dict(k='sticker',t=t('Alfonso')-0.1,text='→ KSIĄŻĘ ALFONSO DE HOHENLOHE',dy=-30,x=160,fs=38),
 dict(k='note',t=t('sprowadza')-0.2,lab='PROJEKTANT:',text='Noldi Schreck',tt=t('projektanta'),td=0.8,h=250,fs=72),
 P('casares-m-laga-pueblo-blanco/01','Andaluzyjska biała wioska · ilustracyjne',t('białe')-0.3),
 P('puerto-ban-s/06','Puerto Banús · jak stara wioska',t('rybackiej.')-0.2),
 dict(k='list',t=t('Oficjalne')-0.2,title='OŚ CZASU · 1970',items=[('maj – oficjalne otwarcie',t('maju,')),('2 sierpnia – wielka noc',t('sierpniową'))]),
 dict(k='stamp',t=t('noc.',44)+0.05,text='2.08.1970',dx=400,dy=40,fs=54),
 P('puerto-ban-s-yachts/08','Jachty w porcie',t('Dziś')-0.2),
 dict(k='num',t=t('ma',46)-0.2,title='MIEJSCA DLA JACHTÓW',a=0,b=915,tn=t('ma',46),dur=1.0,unit='',h=400),
 dict(k='sticker',t=t('jachtów')-0.1,text='→ JACHTY DO 50 M',dy=-30,x=330),
 P('puerto-ban-s-night/02','Puerto Banús nocą',t('I',49)-0.2),
 dict(k='stamp',t=t('5')+0.05,text='~5 MLN ROCZNIE',dx=520,dy=40,fs=48),
 P('puerto-ban-s-yachts/07','Puerto Banús',t('A',52)-0.2),
 dict(k='sticker',t=t('Byłeś')-0.1,text='BYŁEŚ KIEDYŚ W PUERTO BANÚS? NAPISZ W KOMENTARZU',dy=-20,x=90,fs=38),
]
endT=round(t('Obserwuj')-0.1,2); dur=round(T[-1][2]+1.9,2)
cfg=dict(out='/home/claude/w/b05/r',T=T,beats=beats,light=False,color=True,SP=SP,dur=dur,endT=endT,hook_end=t('I')-0.25,
 hook=dict(img='puerto-ban-s-night/02',cap='Puerto Banús · Marbella',tag='ZAGADKI COSTA DEL SOL #5',txt='<b>1700</b> gości. <b>Jedna</b> noc.',stamp='2.08.1970',fs=110),
 top='ZAGADKI COSTA DEL SOL',end='Obserwuj @solysol.pl',endsub='Cały odcinek: youtube.com/@solysolpl · solysol.pl',
 audio='/home/claude/solysol-media/_tts/reel-banus-2027.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[float(x) for x in sys.argv[2].split(',')])
    if 'render' in sys.argv: mk.render(cfg['out'],dur,fps=30)
