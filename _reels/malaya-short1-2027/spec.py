import sys,os; sys.path.insert(0,'/home/claude/w/kit'); sys.path.insert(0,'/home/claude/w'); import mk, common
M=[('Marbeji.',['Marbelli.']),('dwa tysiące szóstego roku.',['2006','roku.']),('dwudziestego dziewiątego marca',['29','marca']),
   ('Siódmego kwietnia',['7','kwietnia']),('artykuł sześćdziesiąty pierwszy',['artykuł','61']),('dwa tysiące siódmego.',['2007.']),('i Sól.',['y','Sól.'])]
SP=1.1
T=common.load('/home/claude/w/short1_words.json',M,SP)
t=lambda w,a=0: mk.words(T,w,a)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
SEN=os.environ.get('SEN','ballot-box-spain-elections/02')
mapsvg=common.coast([('p1',70,205,'Estepona',0),('p2',300,250,'MARBELLA',1),('p3',725,140,'Málaga',0)],
 '<g id="p4" opacity="0"><text x="420" y="70" font-family="I" font-weight="900" font-size="34" fill="#1d1a16">↑ MADRYT – RZĄD</text></g>')
beats=[
 dict(k='head',t=t('Marzec')-0.1,a='MARBELLA',b='marzec 2006',tb=t('2006')),
 dict(k='svg',t=t('roku.')-0.2,title='MAPA · COSTA DEL SOL',svg=mapsvg,h=600,note='schemat poglądowy',draw=[('c0',t('roku.'),0.6)],
      pops=[('p2',t('roku.')+0.3),('p1',t('roku.')+0.5),('p3',t('roku.')+0.6),('p4',t('Od'))]),
 dict(k='note',t=t('29')-0.2,lab='KALENDARZ SPRAWY',text='29.03.2006',tt=t('29'),td=0.6,h=250,fs=86),
 P('polic-a-nacional-spain/02','Policía Nacional · zdjęcie ilustracyjne',t('policja')-0.1),
 dict(k='sticker',t=t('zatrzymuje')+0.1,text='→ ZATRZYMANIA',dy=-30,x=380),
 P('ayuntamiento-de-marbella/03','Ratusz · Marbella',t('ratusza.')-0.3),
 dict(k='list',t=t('Wśród')-0.2,title='WŚRÓD ZATRZYMANYCH',items=[('burmistrzyni',t('burmistrzynię')),('jej zastępczyni',t('zastępczynię.'))]),
 dict(k='stamp',t=t('zastępczynię.')+0.4,text='RATUSZ',dx=360,dy=30,fs=54),
 dict(k='dark',t=t('W',12.5)-0.1,lab='W tle:',text='KORUPCJA W URBANISTYCE',tt=t('korupcja'),td=0.8,h=280),
 P('construction-tower-crane/02','Budowy · zdjęcie ilustracyjne',t('urbanistyce.')-0.1),
 P(SEN,'Senat · Madryt',t('Senat')-0.2),
 dict(k='stamp',t=t('jednogłośnie')+0.1,text='JEDNOGŁOŚNIE',dx=520,dy=30,fs=50),
 dict(k='sticker',t=t('nadzwyczajny')-0.1,text='→ NADZWYCZAJNY KROK',dy=-30,x=300),
 P('palacio-de-la-moncloa/03','Moncloa · siedziba rządu, Madryt',t('7')-0.2),
 dict(k='stamp',t=t('kwietnia')+0.2,text='7.04.2006',dx=440,dy=30,fs=54),
 dict(k='sticker',t=t('Rada')-0.05,text='→ RADA MINISTRÓW',dy=-30,x=330),
 P('ayuntamiento-de-marbella/01','Ayuntamiento de Marbella',t('rozwiązuje',19)-0.2),
 dict(k='stamp',t=t('miasta.',20.5)+0.1,text='ROZWIĄZANA',dx=480,dy=40,fs=56),
 dict(k='note',t=t('Powód?')-0.2,lab='POWÓD (z decyzji rządu):',text='zarządzanie poważnie szkodzące interesowi publicznemu',tt=t('Zarządzanie,'),td=2.2,h=340,fs=46,bg='#d9bd84'),
 dict(k='sticker',t=t('publicznemu.')-0.3,text='→ „GESTIÓN GRAVEMENTE DAÑOSA”',dy=-30,x=150,fs=36),
 dict(k='note',t=t('Podstawa:')-0.2,lab='USTAWA O SAMORZĄDZIE LOKALNYM',text='ART. 61',tt=t('61'),td=0.5,h=260,fs=110),
 dict(k='sticker',t=t('samorządzie')-0.1,text='→ LEY DE BASES DE RÉGIMEN LOCAL',dy=-30,x=160,fs=38),
 P('archivo-legajos-documentos/04','Akta · zdjęcie ilustracyjne',t('Dzień')-0.2),
 dict(k='note',t=t('dekret')-0.2,lab='BOE · 8.04.2006',text='Real Decreto 421/2006 – disolución del Ayuntamiento de Marbella',tt=t('dekret')+0.1,td=1.4,h=340,fs=44),
 dict(k='stamp',t=t('urzędowym.')+0.1,text='OPUBLIKOWANO',dx=520,dy=260,fs=46),
 dict(k='dark',t=t('Wcześniej')-0.2,lab='Hiszpańska demokracja:',text='PIERWSZY TAKI PRZYPADEK',tt=t('hiszpańskiej'),td=1.0,h=300),
 dict(k='stamp',t=t('użył.')+0.05,text='PIERWSZY RAZ',dx=480,dy=215,fs=46),
 P('diputaci-n-provincial-de-m-laga/01','Diputación Provincial · Malaga',t('Miastem')-0.2),
 dict(k='sticker',t=t('komisja')-0.05,text='→ KOMISJA ZARZĄDZAJĄCA',dy=-30,x=280),
 dict(k='list',t=t('aż')-0.4,title='OŚ CZASU',items=[('29.03.2006 – zatrzymania',t('aż')-0.3),('7.04.2006 – rada rozwiązana',t('aż')+0.1),('maj 2007 – wybory',t('maju'))]),
 P('ballot-box-spain-elections/02','Urna wyborcza · zdjęcie ilustracyjne',t('Ponad')-0.2),
 dict(k='stamp',t=t('rok')+0.05,text='> 1 ROK',dx=380,dy=30,fs=64),
 dict(k='sticker',t=t('wybranej')-0.1,text='→ BEZ WYBRANEJ RADY',dy=-30,x=300),
 dict(k='note',t=t('Co')-0.2,lab='CZĘŚĆ 2/4 · już wkrótce',text='Co znaleziono w ratuszu?',tt=t('znaleziono'),td=1.0,h=280,fs=56),
 dict(k='stamp',t=t('drugiej.')+0.05,text='CZ. 2',dx=280,dy=175,fs=56),
 P('marbella-ayuntamiento-plaza/04','Marbella dziś',t('A',46.5)-0.2),
 dict(k='sticker',t=t('Rozwiązać')-0.1,text='ROZWIĄZAĆ RADĘ CZY CZEKAĆ NA WYBORY? NAPISZ W KOMENTARZU',dy=-20,x=90,fs=36),
]
endT=round(t('Obserwuj')-0.1,2); dur=round(T[-1][2]+1.9,2)
cfg=dict(out='/home/claude/w/s1/r',T=T,beats=beats,light=False,color=True,SP=SP,dur=dur,endT=endT,hook_end=t('Marzec')-0.25,
 hook=dict(img='ayuntamiento-de-marbella/04',cap='Ratusz · Marbella',tag='ZAGADKI COSTA DEL SOL #2 · CZ. 1/4',txt='Rząd <b>rozwiązuje</b> całą <b>radę miasta</b>?',stamp='7.04.2006',fs=96),
 top='ZAGADKA KRYMINALNA',end='Obserwuj @solysol.pl',endsub='Rozwiązać radę czy czekać na wybory? · solysol.pl',
 audio='/home/claude/solysol-media/_tts/short1-malaya-2027.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[float(x) for x in sys.argv[2].split(',')])
    if 'render' in sys.argv: mk.render(cfg['out'],dur,fps=30)
