import json,re
def load(fn,M,SP=1.0,fix=None):
    w=[x for x in json.load(open(fn)) if x.get('type','word')=='word']
    out=[];i=0
    while i<len(w):
        for src,rep in M:
            s=src.split()
            if [x['text'] for x in w[i:i+len(s)]]==s:
                a=w[i]['start'];b=w[i+len(s)-1]['end'];n=len(rep)
                for j,r in enumerate(rep): out.append((r,round(a+(b-a)*j/n,3),round(a+(b-a)*(j+1)/n,3)))
                i+=len(s);break
        else:
            out.append((w[i]['text'],w[i]['start'],w[i]['end']));i+=1
    return [(d,round(a/SP,3),round(min(b,a+0.9)/SP,3)) for d,a,b in out]
def coast(pins,extra=''):
    # pins: list of (id,x,y,label,main)
    s='''<rect x="0" y="0" width="760" height="450" fill="#d9d0bb"/>
<path d="M0 200 C 120 225, 220 250, 330 250 S 520 238, 600 205 S 700 150, 760 128 L760 450 L0 450 Z" fill="#a9bcc0"/>
<path id="c0" d="M0 200 C 120 225, 220 250, 330 250 S 520 238, 600 205 S 700 150, 760 128" stroke="#1d1a16" stroke-width="5" fill="none"/>
<text x="250" y="390" font-family="T" font-size="28" fill="#1d1a16" opacity=".75">MORZE ŚRÓDZIEMNE</text>'''
    for pid,x,y,lab,main in pins:
        if main: s+=f'<g id="{pid}" opacity="0"><circle cx="{x}" cy="{y}" r="20" fill="#c0281b" stroke="#fff" stroke-width="4"/><text x="{x-90}" y="{y-40}" font-family="I" font-weight="900" font-size="38" fill="#c0281b">{lab}</text></g>'
        else: s+=f'<g id="{pid}" opacity="0"><circle cx="{x}" cy="{y}" r="10" fill="#1d1a16"/><text x="{x-45}" y="{y-22}" font-family="T" font-size="26">{lab}</text></g>'
    return s+extra
