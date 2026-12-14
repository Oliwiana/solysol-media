#!/usr/bin/env python3
"""Commons: kategorie (Category:...) lub wyszukiwanie. Uzycie: commons2.py "Category:X || szukaj y" N outdir"""
import sys, os, re, json, time, urllib.request, urllib.parse
UA = {"User-Agent": "SolySolBot/1.1 (https://solysol.pl; redakcja@solysol.pl)"}
API = "https://commons.wikimedia.org/w/api.php?"
def get(params):
    for a in range(4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(API+urllib.parse.urlencode(params), headers=UA), timeout=60))
        except Exception as e:
            print("retry", e); time.sleep(5*(a+1))
    return {}
def titles_for(q):
    if q.startswith("Category:"):
        d = get({"action":"query","format":"json","list":"categorymembers","cmtitle":q,"cmtype":"file","cmlimit":500})
        sc = get({"action":"query","format":"json","list":"categorymembers","cmtitle":q,"cmtype":"subcat","cmlimit":200})
        print("SUBCATS", q, [m["title"] for m in sc.get("query",{}).get("categorymembers",[])])
        return [m["title"] for m in d.get("query",{}).get("categorymembers",[])]
    d = get({"action":"query","format":"json","list":"search","srsearch":q,"srnamespace":6,"srlimit":60})
    return [m["title"] for m in d.get("query",{}).get("search",[])]
def info(ts):
    out=[]
    for i in range(0,len(ts),20):
        d = get({"action":"query","format":"json","titles":"|".join(ts[i:i+20]),"prop":"imageinfo","iiprop":"url|size|extmetadata|mime","iiurlwidth":1920})
        for p in d.get("query",{}).get("pages",{}).values():
            ii=(p.get("imageinfo") or [{}])[0]
            if ii: out.append((p["title"],ii))
        time.sleep(1)
    return out
n=int(sys.argv[2]); root=sys.argv[3]
for q in [x.strip() for x in sys.argv[1].split("||") if x.strip()]:
    slug=re.sub(r"[^a-z0-9]+","-",q.lower().replace("category:","cat-")).strip("-")[:50]
    out=f"{root}/{slug}"; os.makedirs(out,exist_ok=True)
    ts=titles_for(q); print(q,"titles",len(ts))
    cred=[];k=0
    for t,ii in info(ts):
        m=ii.get("extmetadata",{})
        if ii.get("mime") not in ("image/jpeg","image/png"): continue
        if ii.get("width",0)<1000: continue
        lic=m.get("LicenseShortName",{}).get("value","")
        if not re.search(r"CC0|Public domain|CC BY|PD",lic,re.I): continue
        k+=1; fn=f"{out}/{k:02d}.jpg"
        try:
            open(fn,"wb").write(urllib.request.urlopen(urllib.request.Request(ii.get("thumburl") or ii["url"],headers=UA),timeout=90).read())
        except Exception as e:
            print("dl err",e); k-=1; continue
        cred.append({"file":f"{k:02d}.jpg","title":t,"author":re.sub("<[^>]+>","",m.get("Artist",{}).get("value","")).strip(),"license":lic,"source":ii.get("descriptionurl"),"w":ii.get("width"),"h":ii.get("height")})
        time.sleep(0.5)
        if k>=n: break
    json.dump(cred,open(f"{out}/credits.json","w"),ensure_ascii=False,indent=1); print(out,len(cred))
