import sys,json; sys.path.insert(0,'/home/claude/w/kit'); import mk
W=json.load(open('/home/claude/w/malaya_new.json'))
SP=1.05
T=[(w[0].replace('Marbei','Marbelli'),round(w[1]/SP,3),round(w[2]/SP,3)) for w in W]
t=lambda w,a=0: mk.words(T,w,a)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
beats=[
 dict(k='head',t=t('Marzec')-0.1,a='MARBELLA',b='marzec 2006',tb=t('dwa')),
 P('marbella-ayuntamiento-plaza/01','Ratusz · Marbella',t('Policja')-0.2),
 dict(k='count',t=t('około')-0.3,title='ZATRZYMANI',n=20,unit='ok. osób'),
 dict(k='list',t=t('Wśród')-0.1,title='WŚRÓD NICH',items=[('burmistrzyni',t('burmistrzynię')),('jej zastępczyni',t('zastępczynię')),('doradca ds. urbanistyki',t('doradcę'))]),
 dict(k='dark',t=t('Juana')-0.3,lab='Doradca ds. urbanistyki:',text='JUAN ANTONIO ROCA',tt=t('Juana'),td=0.8,h=280),
 P('caballo-pura-raza-espa-ola/05','Konie · zdj. ilustracyjne',t('konie')-0.4,sub=S('helicopter-heliport/04','Helikopter · ilustr.',t('helikopter'))),
 dict(k='stamp',t=t('majątku')+0.1,text='MAJĄTEK',dx=420,dy=30),
 dict(k='sticker',t=t('kolekcję')-0.1,text='+ KOLEKCJA OBRAZÓW',dy=-30,x=220),
 P('palacio-de-la-moncloa/02','Madryt · siedziba rządu',t('Siódmego')-0.1),
 dict(k='stamp',t=t('rozwiązuje')-0.1,text='7.04.2006',dx=440,dy=30),
 dict(k='dark',t=t('Takiej')-0.2,lab='Pierwszy raz w demokracji:',text='RADA MIASTA ROZWIĄZANA',tt=t('Takiej'),td=1.0,h=300),
 P('audiencia-provincial-de-malaga/01','Sąd w Maladze',t('Proces')-0.1),
 dict(k='sticker',t=t('wrześniu')-0.1,text='→ WRZESIEŃ 2010',dy=-30,x=300),
 dict(k='stamp',t=t('prawie')-0.1,text='~2 LATA',dx=360,dy=30),
 dict(k='count',t=t('skazuje')-0.4,title='WYROK · 2013',n=53,unit='skazanych'),
 P('court-gavel/01','Zdjęcie ilustracyjne',t('Roca',35)-0.1),
 dict(k='stamp',t=t('jedenaście')-0.1,text='11 LAT',dx=360,dy=30,fs=60),
 P('tribunal-supremo-madrid/04','Sąd Najwyższy · Madryt',t('Sąd',38)-0.1),
 dict(k='stamp',t=t('siedemnastu')-0.1,text='17 LAT',dx=360,dy=30,fs=72),
 dict(k='note',t=t('Całą',40)-0.2,lab='Cały odcinek na YouTube:',text='Zagadki Costa del Sol #2',tt=t('Całą',40),td=1.0,h=280),
 P('marbella-ayuntamiento-plaza/04','Marbella dziś',t('Ty',45)-0.3),
 dict(k='sticker',t=t('Napisz'),text='PAMIĘTASZ TAMTEN MARZEC? NAPISZ W KOMENTARZU',dy=-20,x=90,fs=38),
]
endT=round(T[-1][2]+0.3,2); dur=round(endT+2.8,2)
cfg=dict(out='/home/claude/w/r02/r',T=T,beats=beats,light=False,color=False,SP=SP,dur=dur,endT=endT,hook_end=t('Marzec')-0.25,
 hook=dict(img='marbella-ayuntamiento-plaza/02',cap='Ratusz · Marbella',tag='ZAGADKI COSTA DEL SOL #2',txt='Czy rząd może <b>rozwiązać</b> całą <b>radę miasta</b>?',stamp='AFERA MALAYA',fs=92),
 top='ZAGADKA KRYMINALNA',end='Obserwuj @solysol.pl',endsub='Cały odcinek: youtube.com/@solysolpl · solysol.pl',
 audio='/home/claude/solysol-media/_tts/reel-malaya-2027.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[1,6,9,12,15,18,21,24,28,32,36,40,44,51])
    if 'render' in sys.argv: mk.render(cfg['out'],dur)
