import sys,re; sys.path.insert(0,'/home/claude/w/kit'); import mk
src=open('/home/claude/solysol-media/_reels/teoria-winogrona-3112/words.py').read()
raw=re.search(r'raw="""(.*?)"""',src,re.S).group(1)
W=[(w.rsplit(' ',1)[0],float(w.rsplit(' ',1)[1])) for w in raw.split('|')]
W[0]=('12',W[0][1])
SP=1.12
T=[]
for i,(w,s) in enumerate(W):
    e=W[i+1][1]-0.05 if i+1<len(W) else s+0.8
    e=min(e,s+0.9)
    T.append((w,round(s/SP,3),round(e/SP,3)))
t=lambda w,a=0: mk.words(T,w,a)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
beats=[
 dict(k='head',t=t('Krąży')-0.3,a='TEORIA',b='„sprytny marketing”',tb=t('sprytny')),
 P('uvas-nochevieja/04','Hurtownia · ilustracyjne',t('W',6)),
 dict(k='stamp',t=t('1909')+0.2,text='1909',dx=330,dy=30,fs=64),
 P('mediterranean-sea-relief-map/01','Alicante',t('rolnicy')),
 dict(k='sticker',t=t('nadwyżkę')-0.2,text='→ NADWYŻKA WINOGRON',dy=-30,x=220),
 P('uvas-nochevieja/01','Zdjęcie ilustracyjne',t('Żeby')),
 dict(k='note',t=t('winogrona',11)-0.3,lab='Hasło:',text='„winogrona szczęścia”',tt=t('winogrona',11),td=0.8,h=260,fs=60),
 dict(k='head',t=t('Co',13),a='FAKTY',b='co jest udokumentowane?',tb=t('udokumentowane')),
 P('newspaper-stack/02','Stare gazety · ilustracyjne',t('Kampania')),
 dict(k='stamp',t=t('1909',15)+0.3,text='KAMPANIA 1909',dx=520,dy=30,fs=50),
 dict(k='sticker',t=t('rozsławiła')-0.2,text='→ CAŁA HISZPANIA',dy=-30,x=300),
 P('newspaper-stack/04','Redakcja · ilustracyjne',t('madryckie')),
 dict(k='stamp',t=t('1882')+0.2,text='JUŻ 1882',dx=420,dy=30,fs=60),
 P('champagne-bottles/02','Szampan · ilustracyjne',t('Bogate'),sub=S('uvas-nochevieja/06','Winogrona',t('szampana')-0.4)),
 dict(k='sticker',t=t('Francji')-0.1,text='→ PODPATRZONE WE FRANCJI',dy=-30,x=200),
 dict(k='note',t=t('zwykli')-0.4,lab='A zwykli Madrytczycy?',text='ratusz utrudnia świętowanie na ulicach',tt=t('ratusz'),td=1.3,h=330,fs=52),
 P('loter-a-de-navidad/06','Puerta del Sol · dawniej',t('przyszli')-0.2),
 P('puerta-del-sol-madrid-christmas/05','Puerta del Sol dziś',t('jedli')),
 dict(k='sticker',t=t('złość')-0.2,text='NA ZŁOŚĆ ELITOM',dy=-30,x=300),
 P('fireworks-night-spain/03','Sylwester · ilustracyjne',t('Kpina')-0.1),
 dict(k='stamp',t=t('tradycją')-0.1,text='TRADYCJA',dx=420,dy=30,fs=60),
 dict(k='dark',t=t('Werdykt')-0.2,lab='Werdykt:',text='CZĘŚCIOWO PRAWDA',tt=t('Częściowo'),td=0.7,h=280),
 dict(k='list',t=t('Rolnicy',40),title='ROLNICY Z 1909 R.',items=[('spopularyzowali ✓',t('spopularyzowali')),('nie wymyślili ✗',t('ale',42))]),
 P('uvas-nochevieja/05','12 winogron',t('Ty',44)-0.2),
 dict(k='sticker',t=t('Napisz'),text='WIERZYSZ W WINOGRONA SZCZĘŚCIA? NAPISZ W KOMENTARZU',dy=-20,x=90,fs=38),
]
endT=round(T[-1][2]+0.3,2); dur=round(endT+2.8,2)
cfg=dict(out='/home/claude/w/m30/r',T=T,beats=beats,light=True,color=True,SP=SP,dur=dur,endT=endT,hook_end=t('Krąży')-0.35,
 hook=dict(img='uvas-nochevieja/05',cap='12 winogron · zdj. ilustracyjne',tag='TEORIA KONTRA FAKTY',txt='<b>12 winogron</b> o północy – <b>marketing</b> czy kpina?',stamp='SYLWESTER'),
 top='TEORIA KONTRA FAKTY',end='Obserwuj @solysol.pl',endsub='A Ty wierzysz w winogrona szczęścia? · solysol.pl',
 audio='/home/claude/solysol-media/_tts/teoria-winogrona-3112.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[1,5,8,11,14,17,20,24,28,32,36,40,44,49])
    if 'render' in sys.argv: mk.render(cfg['out'],dur)
