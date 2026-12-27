import json,sys
src,dst=sys.argv[1],sys.argv[2]
M=json.load(open(sys.argv[3]))
w=[x for x in json.load(open(src))['words'] if x.get('type','word')=='word']
out=[];i=0
while i<len(w):
    for s,rep in M:
        ss=s.split()
        if [x['text'] for x in w[i:i+len(ss)]]==ss:
            a=w[i]['start'];b=w[i+len(ss)-1]['end'];r=rep.split();n=len(r)
            for j,t in enumerate(r): out.append({'text':t,'start':round(a+(b-a)*j/n,3),'end':round(a+(b-a)*(j+1)/n,3)})
            i+=len(ss);break
    else:
        out.append({'text':w[i]['text'],'start':w[i]['start'],'end':w[i]['end']});i+=1
json.dump(out,open(dst,'w'),ensure_ascii=False)
print(' '.join(f"{x['text']}@{x['start']}" for x in out))
