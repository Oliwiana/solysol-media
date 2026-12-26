import sys; sys.path.insert(0,'/home/claude/w/kit'); sys.path.insert(0,'/home/claude/w'); import mk, common
M=[('dwudziestu',['20']),('pięćdziesiąt trzy',['53']),('jedenaście',['11']),('siedemnastu.',['17.']),('Sol i Sul.',['Sol','y','Sól.'])]
SP=1.0
T=common.load('/home/claude/w/malaya_reel_words.json',M,SP)
t=lambda w,a=0: mk.words(T,w,a)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
mapsvg=common.coast([('p1',70,205,'Estepona',0),('p2',300,250,'MARBELLA',1),('p3',725,140,'Málaga',0)],
 '<g id="p4" opacity="0"><text x="440" y="70" font-family="I" font-weight="900" font-size="34" fill="#1d1a16">↑ MADRYT – RZĄD</text></g>')
beats=[
 dict(k='head',t=t('Marzec')-0.1,a='MARBELLA',b='marzec 2006',tb=t('2006')),
 dict(k='svg',t=t('roku.')-0.1,title='MAPA · COSTA DEL SOL',svg=mapsvg,h=600,note='schemat poglądowy',draw=[('c0',t('roku.'),0.6)],
      pops=[('p2',t('roku.')+0.3),('p1',t('roku.')+0.5),('p3',t('roku.')+0.6),('p4',t('Policja'))]),
 P('ayuntamiento-de-marbella/03','Ratusz · Marbella',t('Policja')+0.5,sub=S('polic-a-nacional-spain/01','Policía Nacional · ilustracyjne',t('zatrzymuje')+0.2)),
 dict(k='sticker',t=t('około')-0.2,text='→ OD 29 MARCA 2006',dy=-30,x=300),
 dict(k='count',t=t('20')-0.3,title='ZATRZYMANI · PIERWSZE DNI',n=20,unit='osób (ok.)'),
 dict(k='list',t=t('wśród')-0.2,title='WŚRÓD NICH',items=[('burmistrzyni',t('burmistrzynię')),('jej zastępczyni',t('zastępczynię')),('doradca ds. urbanistyki',t('doradcę'))]),
 dict(k='stamp',t=t('urbanistyki')+0.2,text='ZATRZYMANI',dx=430,dy=30,fs=50),
 dict(k='dark',t=t('Juana')-0.3,lab='Doradca ds. urbanistyki:',text='JUAN ANTONIO ROCA',tt=t('Juana'),td=0.8,h=280),
 dict(k='sticker',t=t('Rocę.')+0.2,text='→ „MÓZG” SPRAWY WG ŚLEDCZYCH',dy=-30,x=200,fs=40),
 dict(k='note',t=t('majątku')-0.4,lab='AKTA · MAJĄTEK DORADCY',text='konie · helikopter · obrazy',tt=t('znajdują'),td=1.4,h=270,fs=58,bg='#d9bd84'),
 P('caballo-pura-raza-espa-ola/05','Konie czystej krwi · ilustracyjne',t('konie')-0.1,sub=S('helicopter-heliport/04','Helikopter · ilustracyjne',t('helikopter'))),
 dict(k='sticker',t=t('kolekcję')-0.1,text='+ KOLEKCJA OBRAZÓW',dy=-30,x=260),
 dict(k='stamp',t=t('obrazów.')+0.2,text='MAJĄTEK',dx=400,dy=40,fs=56),
 P('palacio-de-la-moncloa/02','Moncloa · siedziba rządu, Madryt',t('Siódmego')-0.2),
 dict(k='sticker',t=t('kwietnia')+0.1,text='→ RADA MINISTRÓW',dy=-30,x=320),
 dict(k='stamp',t=t('rozwiązuje')-0.1,text='7.04.2006',dx=440,dy=30,fs=54),
 dict(k='note',t=t('radę',24)-0.2,lab='DZIENNIK URZĘDOWY BOE · 8.04.2006',text='Real Decreto 421/2006 – rozwiązanie rady miasta Marbella',tt=t('radę',24),td=1.0,h=330,fs=46),
 dict(k='stamp',t=t('miasta.',25)+0.2,text='ROZWIĄZANA',dx=470,dy=250,fs=50),
 dict(k='dark',t=t('Takiej')-0.2,lab='Pierwszy raz w demokracji:',text='RADA MIASTA ROZWIĄZANA',tt=t('Takiej'),td=1.0,h=300),
 dict(k='sticker',t=t('Hiszpania')-0.1,text='→ ART. 61 USTAWY O SAMORZĄDZIE',dy=-30,x=180,fs=40),
 P('archivo-legajos-documentos/04','Akta · zdjęcie ilustracyjne',t('widziała.')-0.3),
 P('audiencia-provincial-de-malaga/01','Ciudad de la Justicia · Malaga',t('Proces')-0.1),
 dict(k='sticker',t=t('wrześniu')-0.1,text='→ WRZESIEŃ 2010',dy=-30,x=300),
 dict(k='stamp',t=t('prawie')-0.1,text='~2 LATA',dx=380,dy=30,fs=56),
 dict(k='list',t=t('W',34)-0.2,title='OŚ CZASU',items=[('2006 – zatrzymania',t('W',34)),('2006 – rada rozwiązana',t('W',34)+0.3),('2010 – proces',t('W',34)+0.6),('2013 – wyrok',t('2013'))]),
 dict(k='count',t=t('skazuje')-0.4,title='WYROK · 2013',n=53,unit='skazanych'),
 P('court-gavel/01','Wyrok · zdjęcie ilustracyjne',t('Roca',38)-0.1),
 dict(k='stamp',t=t('11')-0.05,text='11 LAT',dx=360,dy=30,fs=64),
 P('tribunal-supremo-madrid-edificio/02','Sąd Najwyższy · Madryt',t('Sąd',40)-0.2),
 dict(k='num',t=t('podnosi')-0.3,title='KARA DLA ROKI',a=11,b=17,tn=t('karę'),dur=0.8,unit='lat',h=400),
 dict(k='stamp',t=t('17.')+0.1,text='WYROK PODWYŻSZONY',dx=640,dy=330,fs=40),
 dict(k='note',t=t('Całą',43)-0.2,lab='Cały odcinek na YouTube:',text='Zagadki Costa del Sol #2',tt=t('Całą',43)+0.2,td=1.0,h=280),
 dict(k='sticker',t=t('odcinku')-0.1,text='→ YOUTUBE.COM/@SOLYSOLPL',dy=-30,x=260,fs=40),
 P('marbella-ayuntamiento-plaza/04','Marbella dziś',t('kanale')-0.1),
 dict(k='sticker',t=t('Napisz')-0.2,text='PAMIĘTASZ TAMTEN MARZEC? NAPISZ W KOMENTARZU',dy=-20,x=90,fs=38),
]
endT=round(T[-1][2]+0.3,2); dur=round(endT+2.8,2)
cfg=dict(out='/home/claude/w/r02/r',T=T,beats=beats,light=False,color=True,SP=SP,dur=dur,endT=endT,hook_end=t('Marzec')-0.25,
 hook=dict(img='ayuntamiento-de-marbella/04',cap='Ratusz · Marbella',tag='ZAGADKI COSTA DEL SOL #2',txt='Czy rząd może <b>rozwiązać</b> całą <b>radę miasta</b>?',stamp='7.04.2006',fs=92),
 top='ZAGADKA KRYMINALNA',end='Obserwuj @solysol.pl',endsub='Cały odcinek: youtube.com/@solysolpl · solysol.pl',
 audio='/home/claude/solysol-media/_tts/reel-malaya-2027.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[float(x) for x in sys.argv[2].split(',')])
    if 'render' in sys.argv: mk.render(cfg['out'],dur,fps=30)
