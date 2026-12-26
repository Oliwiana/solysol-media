import sys; sys.path.insert(0,'/home/claude/w/kit'); import mk
raw=open('/home/claude/solysol-media/_reels/teoria-320-dni-2612/v2027/words.txt').read().strip()
W=[]
for w in raw.split('|'):
    p=w.rsplit(' ',2); W.append((p[0],float(p[1]),float(p[2])))
SP=1.1
T=[(w,round(a/SP,3),round(min(b,a+0.9)/SP,3)) for w,a,b in W]
t=lambda w,a=0: mk.words(T,w,a/SP if a else 0)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
beats=[
 dict(k='head',t=t('Teoria')-0.2,a='TEORIA',b='„słońce prawie codziennie”',tb=t('wybrzeżu')),
 P('marbella-beach/05','Wybrzeże · ilustracyjne',t('świeci')),
 dict(k='sticker',t=t('codziennie')+0.2,text='→ 320 DNI SŁOŃCA?',dy=-30,x=300),
 P('newspaper-stack/03','Kiosk · ilustracyjne',t('liczba')),
 dict(k='stamp',t=t('2016')+0.1,text='2016',dx=330,dy=30,fs=64),
 dict(k='note',t=t('Powoływano')-0.1,lab='Powołanie na:',text='AEMET – hiszpańska agencja meteo',tt=t('hiszpańską'),td=1.2,h=300,fs=54),
 dict(k='stamp',t=t('AEMET')+0.1,text='ŹRÓDŁO?',dx=420,dy=150,fs=50),
 dict(k='head',t=t('Sprawdzamy')-0.2,a='FAKTY',b='dane AEMET 1981–2010',tb=t('fakty')),
 P('malaga-airport-control-tower/03','Stacja: lotnisko Málaga',t('Stacja'),sub=S('malaga-airport-control-tower/04','Lotnisko',t('notuje'))),
 dict(k='note',t=t('około',23)-0.1,lab='Słońce w roku:',text='ok. 2900 godzin',tt=t('2900'),td=0.8,h=280,fs=70),
 dict(k='count',t=t('blisko')-0.2,n=8,title='ŚREDNIO DZIENNIE',unit='h'),
 P('marbella-sunset-beach/08','Lipiec · ilustracyjne',t('lipcu')-0.1),
 dict(k='stamp',t=t('11')+0.1,text='LIPIEC: 11+ H',dx=500,dy=30,fs=50),
 P('malaga-calle-larios-navidad/01','Grudzień · Calle Larios',t('grudniu')-0.1),
 dict(k='stamp',t=t('5.')+0.1,text='GRUDZIEŃ: ~5 H',dx=520,dy=30,fs=50),
 P('dark-rain-clouds-over-sea/06','A deszcz? · ilustracyjne',t('deszcz')-0.2),
 P('umbrella-rain-street-spain/02','Deszcz · ilustracyjne',t('opadem')-0.1),
 dict(k='count',t=t('tylko')-0.3,n=42,title='DNI Z OPADEM ≥ 1 MM',unit='dni'),
 dict(k='note',t=t('Czyli')-0.1,lab='Rachunek:',text='365 – 42 ≈ 320 dni bez deszczu',tt=t('Czyli'),td=1.4,h=300,fs=56),
 P('fuengirola-beach/01','Fuengirola',t('dni',41)),
 dict(k='dark',t=t('haczyk')-0.5,lab='Haczyk:',text='bez deszczu ≠ bez chmur',tt=t('haczyk'),td=0.9,h=280),
 P('la-cala-de-mijas-beach/06','Pochmurno · La Cala de Mijas',t('Dzień'),sub=S('playa-de-la-carihuela-torremolinos/03','Torremolinos · pochmurno',t('dzień',46))),
 dict(k='dark',t=t('Werdykt')-0.2,lab='Werdykt:',text='CZĘŚCIOWO PRAWDA',tt=t('częściowo'),td=0.7,h=280),
 dict(k='list',t=t('320',50)-0.2,title='320 DNI TO…',items=[('dni bez deszczu ✓',t('deszczu',51)),('nie: bezchmurne niebo ✗',t('bezchmurnym'))]),
 P('estepona-playa/06','Estepona',t('Zdaniem')-0.1),
 dict(k='sticker',t=t('trudno'),text='ZDANIEM REDAKCJI: TRUDNO NARZEKAĆ',dy=-30,x=120,fs=40),
 P('rinc-n-de-la-victoria-playa/01','Rincón de la Victoria',t('Ile')-0.1),
 dict(k='sticker',t=t('Napisz'),text='ILE SŁOŃCA DAJE CI WYBRZEŻE? NAPISZ W KOMENTARZU',dy=-20,x=90,fs=38),
]
endT=round(t('Obserwuj')-0.1,2); dur=round(T[-1][2]+2.4,2)
cfg=dict(out='/home/claude/w/r26/r',T=T,beats=beats,light=True,color=True,SP=SP,dur=dur,endT=endT,hook_end=t('Teoria')-0.35,
 hook=dict(img='playa-de-la-malagueta/03',cap='Málaga · Malagueta',tag='TEORIA KONTRA FAKTY',txt='<b>320 dni</b> słońca w roku – <b>mit</b> czy fakt?',stamp='SPRAWDZAMY'),
 top='TEORIA KONTRA FAKTY',end='Obserwuj @solysol.pl',endsub='Ile słońca daje Ci wybrzeże? · solysol.pl',
 audio='/home/claude/solysol-media/_tts/teoria-320-dni-2612.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[1,6,9,12,15,19,22,26,30,34,38,42,46,51])
    if 'render' in sys.argv: mk.render(cfg['out'],dur)
