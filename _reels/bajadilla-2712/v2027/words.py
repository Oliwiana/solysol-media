import json,re
w=json.load(open('/home/claude/w/baj/words_raw.json'))
M=[('Marbeji',['Marbelli']),('piętnaście',['15']),('Dwieście sześćdziesiąt osiem',['268']),('siedmiuset pięćdziesięciu.',['750.']),
('siedemdziesięciu',['70']),('dwa tysiące dziesiątym',['2010']),('dwa tysiące szesnastym',['2016']),('dwa tysiące dwudziestym szóstym',['2026']),
('czterdzieści',['40']),('pierwszego stycznia dwa tysiące dwudziestego siódmego.',['1.01.2027.']),('dwieście milionów euro,',['200','mln','€,']),
('tysiąc sto trzydzieści',['1130']),('tysiąca',['1000']),('i Sól.',['y','Sól.'])]
def merged():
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
    return out
if __name__=='__main__':
    W=merged();print(len(W));print(' '.join(f'{x[0]}@{x[1]}' for x in W))
