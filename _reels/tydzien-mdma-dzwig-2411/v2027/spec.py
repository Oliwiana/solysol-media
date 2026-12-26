import sys,os; sys.path.insert(0,'/home/claude/w/kit'); import mk
D=os.path.dirname(os.path.abspath(__file__))
W=[]
for w in open(D+'/words.txt').read().strip().split('|'):
    p=w.rsplit(' ',2); W.append([p[0],float(p[1]),float(p[2])])
# zamiana liczebników na cyfry na ekranie (lektor czyta słownie)
def merge(seq,rep):
    n=len(seq)
    for i in range(len(W)-n+1):
        if [x[0] for x in W[i:i+n]]==seq:
            W[i:i+n]=[[rep,W[i][1],W[i+n-1][2]]]; return
    raise Exception(seq)
merge(['Dwudziesty','ósmy'],'28'); merge(['dwa','tysiące','dwudziestego','szóstego'],'2026')
merge(['dziewięćset','czterdzieści','siedem'],'947'); merge(['czterdzieści','sześć','tysięcy'],'46 000')
for a,b in [('Marbeja,','Marbella,'),('Piętnaście','15'),('dwanaście','12'),('trzy','3'),('pięć','5'),('kilogramów','kg')]:
    for x in W:
        if x[0]==a: x[0]=b
W[-2][0]='y'
SP=1.15
T=[(w,round(a/SP,3),round(min(b,a+0.9)/SP,3)) for w,a,b in W]
t=lambda w,a=0: mk.words(T,w,a/SP if a else 0)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
beats=[
 dict(k='head',t=t('28')-0.2,a='28.01.2026',b='akcja w dwóch krajach',tb=t('Policja')),
 P('polic-a-nacional-coche-patrulla/03','Policía Nacional · ilustracyjne',t('Hiszpanii')-0.2),
 dict(k='stamp',t=t('Holandii')+0.1,text='HISZPANIA + HOLANDIA',dx=780,dy=30,fs=42),
 dict(k='note',t=t('Według')-0.1,lab='Według śledczych:',text='siatka Holendrów z wybrzeża',tt=t('siatkę'),td=1.0,h=280,fs=56),
 P('torremolinos/04','Costa del Sol',t('Holendrzy')+0.3),
 dict(k='list',t=t('Zatrzymania')-0.2,title='ZATRZYMANIA',items=[('Torremolinos',t('Torremolinos')),('Fuengirola',t('Fuengirola')),('Marbella',t('Marbella')),('Mijas',t('Mijas')),('Estepona',t('Estepona')),('Sewilla',t('Sewilla'))]),
 dict(k='dark',t=t('Najdziwniejszy')-0.2,lab='Najdziwniejszy szczegół:',text='KRYJÓWKA',tt=t('Kryjówka'),td=0.6,h=280),
 P('harbour-mobile-crane/03','Dźwig portowy · ilustracyjne',t('Przemysłowy')-0.1),
 P('port-of-algeciras-container-terminal/03','Port · ilustracyjne',t('Maszyna')),
 dict(k='sticker',t=t('Antwerpii'),text='→ ANTWERPIA → GHANA',dy=-30,x=260),
 P('mdma/04','MDMA · ilustracyjne',t('MDMA')-0.1),
 dict(k='stamp',t=t('zapłata'),text='= ZAPŁATA',dx=420,dy=30,fs=56),
 P('cocaine-packages-seized/02','Kokaina · ilustracyjne',t('kokainę')-0.1,sub=S('colombia-relief-location-map/01','Ameryka Łacińska',t('Ameryki'))),
 P('cargo-ship-mediterranean/04','Statek · ilustracyjne',t('kokaina')),
 dict(k='sticker',t=t('porty')-0.2,text='→ HISZPAŃSKIE PORTY',dy=-30,x=260),
 dict(k='note',t=t('Bilans')-0.1,lab='Bilans:',text='947 kg MDMA i tabletek',tt=t('947'),td=0.9,h=280,fs=64),
 dict(k='stamp',t=t('tabletek'),text='859 + 88 KG',dx=380,dy=215,fs=50),
 P('ecstasy-tablets/03','Tabletki · ilustracyjne',t('Według',43)-0.1),
 dict(k='stamp',t=t('największy'),text='REKORD EUROPY',dx=500,dy=30,fs=54),
 P('cannabis-grow-room/03','3 plantacje · ilustracyjne',t('3')-0.1),
 P('pistola-glock/03','Broń · ilustracyjne',t('broń')-0.1),
 P('luxury-watches-display/04','5 zegarków · ilustracyjne',t('5')-0.1),
 P('euro-banknotes/04','Gotówka · ilustracyjne',t('ponad')-0.1),
 dict(k='stamp',t=t('46')+0.1,text='46 000 €+',dx=420,dy=30,fs=60),
 dict(k='count',t=t('15')-0.2,n=15,title='ZATRZYMANI',unit='osób'),
 dict(k='stamp',t=t('12')+0.1,text='12 W ARESZCIE',dx=720,dy=40,fs=50),
 dict(k='dark',t=t('Śledztwo')-0.2,lab='Śledztwo trwa:',text='domniemanie niewinności',tt=t('wobec'),td=1.2,h=300),
 P('polic-a-nacional-spain/01','Policía Nacional · ilustracyjne',t('obowiązuje')),
 P('torremolinos/06','Costa del Sol nocą',t('Costa',62)-0.1),
 dict(k='sticker',t=t('Napisz'),text='COSTA DEL CRIME – ZASŁUŻONA KSYWKA? NAPISZ W KOMENTARZU',dy=-20,x=80,fs=36),
]
endT=round(t('Obserwuj')-0.1,2); dur=round(T[-1][2]+2.4,2)
cfg=dict(out=D+'/r',T=T,beats=beats,light=False,color=True,SP=SP,dur=dur,endT=endT,hook_end=t('28')-0.35,
 hook=dict(img='ecstasy-tablets/06',cap='Ecstasy · zdj. ilustracyjne',tag='TEMAT TYGODNIA',txt='<b>Prawie tona</b> ecstasy ukryta w <b>dźwigu</b>',stamp='REKORD'),
 top='TEMAT TYGODNIA',end='Obserwuj @solysol.pl',endsub='Costa del Crime – zasłużona ksywka? · solysol.pl',
 audio='/home/claude/solysol-media/_tts/tydzien-mdma-dzwig-2027.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[1,6,9,12,15,19,22,26,30,34,38,42,46,51])
    if 'render' in sys.argv: mk.render(cfg['out'],dur)
