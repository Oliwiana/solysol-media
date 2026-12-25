import sys; sys.path.insert(0,'/home/claude/w/kit'); import mk
exec(open('/home/claude/solysol-media/_reels/tydzien-dobre-2026-2912/words.py').read())
SP=1.12
T=[(w[0].replace('Málaga','Malaga'),round(w[1]/SP,3),round(w[2]/SP,3)) for w in W]
t=lambda w,a=0: mk.words(T,w,a)
P=lambda f,cap,tt,**k: dict(k='photo',f=f,cap=cap,t=round(tt,2),**k)
S=lambda f,cap,tt: dict(f=f,cap=cap,t=round(tt,2))
n5=t('Numer',10); n4=t('Numer',18); n3=t('Numer',25); n2=t('Numer',33); n1=t('numer',38)
beats=[
 dict(k='head',t=t('Rok'),a='2026',b='5 DOBRYCH WIADOMOŚCI',tb=t('dobrych')),
 P('blue-flag-beach-spain/02','Błękitne Flagi',n5),
 dict(k='stamp',t=n5+0.3,text='NR 5',dx=300,dy=30,fs=64),
 dict(k='note',t=t('794')-0.3,lab='Rekord Hiszpanii:',text='794 BŁĘKITNE FLAGI',tt=t('794'),td=0.8,h=260,fs=64),
 dict(k='sticker',t=t('45',14),text='→ 45 PLAŻ W PROWINCJI MALAGA',dy=-30,x=150),
 P('nerja-balc-n-de-europa/01','Nerja',t('powiewa')),
 P('mercado-de-atarazanas-malaga/06','Mercado de Atarazanas',n4,sub=S('espeto-sardinas-malaga/03','Espeto',n4+1.6)),
 dict(k='stamp',t=n4+0.3,text='NR 4',dx=300,dy=30,fs=64),
 dict(k='note',t=t('Europejską')-0.2,lab='Malaga 2026:',text='Europejska Stolica Kultury Gastronomicznej',tt=t('Europejską'),td=1.2,h=330,fs=54),
 P('gdansk-long-market/03','Gdańsk · Długi Targ',t('tytuł')),
 dict(k='sticker',t=t('Gdańsku')-0.1,text='→ OGŁOSZONO W GDAŃSKU',dy=-30,x=200),
 P('concert-stage-lights-crowd/01','Koncert · zdj. ilustracyjne',n3),
 dict(k='stamp',t=n3+0.3,text='NR 3',dx=300,dy=30,fs=64),
 dict(k='note',t=t('Starlite')+0.2,lab='Marbella · festiwal:',text='STARLITE · 15 LAT',tt=t('Starlite')+0.4,td=0.8,h=260,fs=64),
 dict(k='list',t=t('grają')-0.2,title='W DAWNYM KAMIENIOŁOMIE',items=[('Lenny Kravitz',t('Lenny')),('Maroon 5',t('Maroon')),('Deep Purple',t('Deep'))]),
 dict(k='note',t=t('robi')-0.4,text='I tu robi się ciekawie…',tt=t('robi')-0.3,td=0.9,h=200,fs=58),
 P('malaga-airport-control-tower/03','Wieża kontroli · Malaga',n2,sub=S('m-laga-airport/03','Płyta lotniska',t('Lotnisko',35))),
 dict(k='stamp',t=n2+0.3,text='NR 2',dx=300,dy=30,fs=64),
 dict(k='sticker',t=t('Lipiec'),text='LIPIEC 2026',dy=-30,x=420),
 dict(k='dark',t=t('przekracza')-0.3,lab='Pierwszy raz w historii:',text='3 MLN PASAŻERÓW W MIESIĄC',tt=t('przekracza'),td=1.0,h=320),
 P('malaga-airport-aerial-view/02','Wybrzeże z samolotu',n1-0.2),
 dict(k='stamp',t=n1+0.2,text='NR 1?',dx=330,dy=30,fs=64),
 P('concert-stage-lights-crowd/03','Gala · zdj. ilustracyjne',t('Premios')+0.4),
 dict(k='sticker',t=t('Ameryki')-0.2,text='PIERWSZY RAZ POZA AMERYKĄ',dy=-30,x=150),
 dict(k='note',t=t('września',44)-0.4,lab='Premios Juventud:',text='3.09 · MARBELLA',tt=t('września',44)-0.2,td=0.7,h=260,fs=66),
 P('plaza-de-los-naranjos-marbella/04','Marbella',t('gala')+0.2),
 dict(k='list',t=t('Nagrody'),title='NAGRODY ZGARNIAJĄ',items=[('Shakira',t('Shakira')),('Karol G',t('Karol')),('Bad Bunny',t('Bad'))]),
 dict(k='dark',t=t('Zdaniem')-0.2,lab='Zdaniem redakcji:',text='to był rok wybrzeża',tt=t('był',51),td=0.8,h=300),
 P('malaga-muelle-uno/01','Malaga · Muelle Uno',t('Która')-0.1),
 dict(k='sticker',t=t('Napisz'),text='KTÓRA CIESZY CIĘ NAJBARDZIEJ? NAPISZ W KOMENTARZU',dy=-20,x=90,fs=38),
]
endT=round(T[-1][2]+0.3,2); dur=round(endT+2.8,2)
cfg=dict(out='/home/claude/w/m28/r',T=T,beats=beats,light=True,color=True,SP=SP,dur=dur,endT=endT,hook_end=t('Rok')-0.2,
 hook=dict(img='m-laga-airport/03',cap='Lotnisko Malaga',tag='TEMAT TYGODNIA · 2026',txt='<b>3 mln</b> pasażerów w <b>jeden miesiąc</b>. I to nie jest nr 1',stamp='2026'),
 top='TEMAT TYGODNIA',end='Obserwuj @solysol.pl',endsub='Która wiadomość cieszy Cię najbardziej? · solysol.pl',
 audio='/home/claude/solysol-media/_tts/tydzien-rok-dobre-2912.mp3')
if __name__=='__main__':
    mk.build(cfg)
    if 'still' in sys.argv: mk.stills(cfg['out'],[1,8,12,15,20,24,29,33,36,40,44,48,52,58])
    if 'render' in sys.argv: mk.render(cfg['out'],dur)
