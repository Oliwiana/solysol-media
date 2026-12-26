import sys; sys.path.insert(0,'/home/claude/w/kit'); sys.path.insert(0,'/home/claude/w/baj'); import mk, words
SP=1.2
T=[(d,round(a/SP,3),round(min(b,a+0.9)/SP,3)) for d,a,b in words.merged()]
t=lambda w,a=0: mk.words(T,w,a/SP if a else 0)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
svg='''<rect x="0" y="150" width="760" height="320" fill="#b9cfd6" opacity=".55"/>
<path id="c0" d="M0 150 C 180 132, 420 168, 760 140" stroke="#1d1a16" stroke-width="5" fill="none"/>
<text id="t0" x="24" y="110" font-family="T" font-size="26" fill="#1d1a16" opacity="0">LĄD · MARBELLA</text>
<path id="c1" d="M330 156 L332 215 L420 218" stroke="#6b6b6b" stroke-width="10" fill="none" stroke-dasharray="4 0"/>
<text id="t1" x="300" y="250" font-family="T" font-size="22" fill="#4a4a4a" opacity="0">dziś: mały port</text>
<path id="c2" d="M560 146 C 575 230, 585 300, 590 360 L 260 395" stroke="#c0281b" stroke-width="16" fill="none"/>
<text id="t2" x="470" y="440" font-family="T" font-size="40" fill="#c0281b" opacity="0">≈ 1130 m</text>
<path id="c3" d="M190 152 L200 300" stroke="#c0281b" stroke-width="12" fill="none"/>
<text id="t3" x="40" y="250" font-family="T" font-size="34" fill="#c0281b" opacity="0">≈ 450 m</text>
<text x="700" y="210" font-family="T" font-size="30" fill="#1d1a16">N↑</text>
<text x="40" y="430" font-family="T" font-size="26" fill="#1d1a16" opacity=".7">MORZE ŚRÓDZIEMNE</text>'''
mapsvg='''<rect x="0" y="0" width="760" height="450" fill="#d9d0bb"/>
<path d="M0 230 C 120 250, 220 268, 330 262 S 520 245, 600 212 S 700 150, 760 128 L760 450 L0 450 Z" fill="#a9bcc0"/>
<path id="c0" d="M0 230 C 120 250, 220 268, 330 262 S 520 245, 600 212 S 700 150, 760 128" stroke="#1d1a16" stroke-width="5" fill="none"/>
<text x="250" y="390" font-family="T" font-size="28" fill="#1d1a16" opacity=".75">MORZE ŚRÓDZIEMNE</text>
<text x="40" y="70" font-family="T" font-size="26" fill="#1d1a16" opacity=".7">SIERRA BLANCA ▲▲</text>
<g id="p1" opacity="0"><circle cx="70" cy="236" r="10" fill="#1d1a16"/><text x="30" y="215" font-family="T" font-size="24">Estepona</text></g>
<g id="p2" opacity="0"><circle cx="255" cy="262" r="12" fill="#1d1a16"/><text x="170" y="310" font-family="T" font-size="26">Puerto Banús</text></g>
<g id="p3" opacity="0"><circle cx="372" cy="258" r="20" fill="#c0281b" stroke="#fff" stroke-width="4"/><text x="300" y="215" font-family="I" font-weight="900" font-size="34" fill="#c0281b">LA BAJADILLA</text><text x="330" y="182" font-family="T" font-size="24">Marbella</text></g>
<g id="p4" opacity="0"><circle cx="575" cy="222" r="10" fill="#1d1a16"/><text x="520" y="190" font-family="T" font-size="24">Fuengirola</text></g>
<g id="p5" opacity="0"><circle cx="725" cy="140" r="10" fill="#1d1a16"/><text x="640" y="110" font-family="T" font-size="24">Málaga</text></g>'''
FISH1,FISH2,FISH3='fishing-boats-m-laga-port/01','j-bega-el-palo-m-laga/01','espeto-sardinas-malaga/03'
beats=[
 dict(k='note',t=t('Ale')-0.1,lab='Na rozbudowę czekano:',text='PONAD 15 LAT',tt=t('ponad'),td=0.7,h=270,fs=76),
 dict(k='sticker',t=t('lat.',4)-0.2,text='→ OD 2010 ROKU',dy=-30,x=420),
 dict(k='head',t=t('Sprawa:')-0.2,a='SPRAWA:',b='port La Bajadilla',tb=t('La')),
 dict(k='svg',t=t('La')+0.1,title='MAPA · COSTA DEL SOL',svg=mapsvg,h=620,note='schemat poglądowy',draw=[('c0',t('La')+0.2,0.6)],
      pops=[('p3',t('Bajadilla.')),('p2',t('Bajadilla.')+0.5),('p1',t('Bajadilla.')+0.8),('p4',t('Bajadilla.')+1.0),('p5',t('Bajadilla.')+1.2)]),
 P('puerto-la-bajadilla-marbella/01','La Bajadilla dziś',t('rybaków')-0.1,sub=S(FISH1,'Łodzie rybackie · ilustracyjne',t('łodzi.'))),
 dict(k='num',t=t('268')-0.2,title='MIEJSCA DO CUMOWANIA',a=268,b=750,tn=t('około'),dur=1.0,unit='',h=400),
 dict(k='sticker',t=t('cumowania.')-0.1,text='DZIŚ: MAŁE ŁODZIE I KUTRY',dy=-30,x=260,fs=40),
 dict(k='stamp',t=t('750.')+0.3,text='PRAWIE × 3',dx=360,dy=22,fs=40),
 P('puerto-ban-s-yachts/07','Puerto Banús · dla porównania',t('Wpłyną')-0.1),
 dict(k='sticker',t=t('70'),text='→ JACHTY DO 70 M',dy=-30,x=320),
 P('cruise-ship-gibraltar-port/04','Statek wycieczkowy · ilustracyjne',t('statki')-0.2),
 dict(k='stamp',t=t('wycieczkowe.')+0.2,text='+ REJSY',dx=330,dy=420,fs=50),
 dict(k='note',t=t('Cofnijmy')-0.1,lab='AKTA SPRAWY · La Bajadilla',text='PRZETARG NA ROZBUDOWĘ',tt=t('Przetarg'),td=0.9,h=290,fs=60,bg='#d9bd84'),
 dict(k='stamp',t=t('2010')+0.1,text='2010',dx=230,dy=205,fs=48),
 P('puerto-la-bajadilla-marbella/02','Marbella od strony morza',t('koncesję')-0.1),
 dict(k='stamp',t=t('rok',27)-0.1,text='2011 · KONCESJA',dx=560,dy=30,fs=48),
 dict(k='sticker',t=t('nigdy')-0.1,text='→ BUDOWA NIE RUSZYŁA',dy=-30,x=260),
 P('court-gavel/03','Umowa zerwana · ilustracyjne',t('2016')-0.1,sub=S('tribunal-supremo-madrid-edificio/02','Sąd Najwyższy · Madryt',t('sądy'))),
 dict(k='stamp',t=t('zerwała'),text='ZERWANA · 2016',dx=560,dy=30,fs=48),
 dict(k='stamp',t=t('koncesję.',28)+0.1,text='UNIEWAŻNIONA',dx=700,dy=330,fs=46),
 dict(k='list',t=t('2026')-0.2,title='OŚ CZASU',items=[('2010 – przetarg',t('2026')),('2011 – koncesja',t('2026')+0.5),('2016 – umowa zerwana',t('port',35)),('2025 – zgoda na projekt',t('dostało')),('2026 – nowe konsorcjum',t('nowe'))]),
 dict(k='stamp',t=t('konsorcjum.')+0.2,text='ZATWIERDZONE · 2026',dx=600,dy=40,fs=44),
 dict(k='list',t=t('Koncesja:')-0.2,title='KONCESJA',items=[('40 lat',t('40')),('od 1.01.2027',t('1.01.2027.'))]),
 P('superyacht-marina/01','Nowoczesna marina · ilustracyjne',t('1.01.2027.')+1.0),
 P('euro-banknotes/01','Inwestycja · ilustracyjne',t('Inwestycja:')-0.2),
 dict(k='stamp',t=t('200'),text='200 MLN €',dx=480,dy=30,fs=60),
 dict(k='sticker',t=t('prywatna.')-0.1,text='→ CAŁOŚĆ Z PRYWATNYCH PIENIĘDZY',dy=-30,x=140,fs=42),
 dict(k='svg',t=t('Główny')-0.3,title='FALOCHRON · schemat poglądowy',svg=svg,h=640,note='rysunek redakcji – proporcje przybliżone',
      draw=[('c0',t('Główny')-0.1,0.6),('c1',t('Główny')+0.3,0.4),('c2',t('falochron:'),1.2),('c3',t('1130')+0.6,0.6)],
      pops=[('t0',t('Główny')),('t1',t('Główny')+0.5),('t2',t('1130')),('t3',t('metrów.'))]),
 dict(k='list',t=t('Do',52)-0.2,title='W PAKIECIE',items=[('ok. 1000 miejsc parkingowych',t('1000')),('sklepy',t('sklepy.'))]),
 P(FISH2,'Jábega – łódź rybaków · Malaga',t('rybacy')-0.1),
 dict(k='sticker',t=t('zostać'),text='→ RYBACY ZOSTAJĄ',dy=-30,x=300),
 dict(k='dark',t=t('Zdaniem')-0.2,lab='Zdaniem redakcji:',text='uwierzymy, gdy wjadą dźwigi',tt=t('uwierzymy,'),td=1.0,h=300),
 P('construction-tower-crane/02','Dźwig · ilustracyjne',t('dźwigi.')-0.1),
 P('puerto-ban-s-yachts/05','Puerto Banús',t('Wolisz')-0.1,sub=S(FISH3,'Sardynki z kutrów · ilustracyjne',t('Puerto')-0.1)),
 dict(k='sticker',t=t('Napisz'),text='RYBACKI PORT CZY DRUGIE BANÚS? NAPISZ W KOMENTARZU',dy=-20,x=90,fs=38),
]
endT=round(t('Obserwuj')-0.1,2); dur=round(T[-1][2]+1.9,2)
cfg=dict(out='/home/claude/w/baj/r2',T=T,beats=beats,light=False,color=False,SP=SP,dur=dur,endT=endT,hook_end=t('Ale')-0.25,
 hook=dict(img='puerto-la-bajadilla-marbella/01',cap='La Bajadilla · Marbella',tag='TEMAT TYGODNIA · MARBELLA',txt='Port w Marbelli urośnie <b>prawie 3 razy</b>',stamp='268 → 750'),
 top='TEMAT TYGODNIA',end='Obserwuj @solysol.pl',endsub='Rybacki port czy drugie Banús? · solysol.pl',
 audio='/home/claude/solysol-media/_tts/bajadilla-2712.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[1,4,7,10,14,18,22,26,30,34,38,42,46,50,54,58])
    if 'render' in sys.argv: mk.render(cfg['out'],dur)
