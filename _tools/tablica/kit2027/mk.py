import json,os,re,subprocess,sys,html as H
sys.path.insert(0,'/home/claude/w/kit'); import board,page,gen
F='file:///home/claude/tools/node_modules/@fontsource'
MUS='/home/claude/solysol-media/_assets/zagadki/noir-bed.mp3'

def hook_html(out,h,light):
    board.prep(h['img'],f'{out}/img/hookp.jpg')
    bg='#efe7d6' if light else '#2a1e14'; tc='#1d1a16' if light else '#efe6d2'; hb='#b07d12' if light else '#F6C343'
    dots='.10' if light else '.35'; vig='rgba(80,60,30,.25)' if light else 'rgba(0,0,0,.75)'
    st=f'<div class=s>{h["stamp"]}</div>' if h.get('stamp') else ''
    return f'''<!DOCTYPE html><html><head><meta charset=utf-8><style>
@font-face{{font-family:T;src:url({F}/special-elite/files/special-elite-latin-ext-400-normal.woff2)}}@font-face{{font-family:T;src:url({F}/special-elite/files/special-elite-latin-400-normal.woff2)}}
@font-face{{font-family:I;font-weight:900;src:url({F}/inter/files/inter-latin-ext-900-normal.woff2)}}@font-face{{font-family:I;font-weight:900;src:url({F}/inter/files/inter-latin-900-normal.woff2)}}
@font-face{{font-family:CG;font-weight:600;src:url({F}/cormorant-garamond/files/cormorant-garamond-latin-ext-600-normal.woff2)}}@font-face{{font-family:CG;font-weight:600;src:url({F}/cormorant-garamond/files/cormorant-garamond-latin-600-normal.woff2)}}
body{{margin:0;width:1080px;height:1920px;background:{bg};position:relative;overflow:hidden;font-family:I}}
body:before{{content:"";position:absolute;inset:0;opacity:{dots};background-image:radial-gradient(#000 1px,transparent 1.6px);background-size:7px 7px}}
.p{{position:absolute;left:110px;top:330px;width:860px;padding:28px 28px 104px;box-sizing:border-box;background:{'#fffdf6' if light else '#efe6d2'};transform:rotate(-2.5deg);box-shadow:6px 14px 30px rgba(0,0,0,{'.3' if light else '.6'})}}
.p img{{width:100%;display:block}}.p div{{position:absolute;left:34px;bottom:30px;font-family:T;font-size:42px;color:#1d1a16}}
.pin{{position:absolute;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff6b5a,#a3150c);left:50%;top:-14px;margin-left:-15px;box-shadow:2px 4px 6px rgba(0,0,0,.6)}}
.h{{position:absolute;left:70px;right:70px;top:1190px;color:{tc};font-weight:900;font-size:{h.get('fs',88)}px;line-height:1.08;text-transform:uppercase}}.h b{{color:{hb}}}
.t{{position:absolute;left:70px;top:1095px;background:#F6C343;color:#171513;font-weight:900;font-size:34px;padding:10px 22px;letter-spacing:.06em;transform:rotate(-2deg)}}
.s{{position:absolute;right:90px;top:250px;color:#c0281b;border:8px solid;border-radius:8px;padding:6px 24px;font-weight:900;font-size:50px;transform:rotate(9deg);background:rgba(239,230,210,.9)}}
.top{{position:absolute;left:64px;top:62px;color:{tc};font-family:CG;font-weight:600;font-size:40px;letter-spacing:.08em}}.top i{{color:{hb}}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 50%,{vig} 100%)}}
</style></head><body><div class=p><div class=pin></div><img src="img/hookp.jpg"><div>{h['cap']}</div></div>
{st}<div class=t>{h['tag']}</div><div class=h>{h['txt']}</div><div id=vig></div><div class=top>SOL <i>y</i> SÓL</div></body></html>'''

def lighten(s):
    s=s.replace('#2a1e14','#efe7d6').replace('#board:before{content:"";position:absolute;inset:0;opacity:.35','#board:before{content:"";position:absolute;inset:0;opacity:.10')
    s=s.replace('.paper{background:#efe6d2','.paper{background:#fffdf6').replace('box-shadow:6px 14px 30px rgba(0,0,0,.6)','box-shadow:6px 14px 30px rgba(60,40,20,.28)')
    s=s.replace('transparent 50%,rgba(0,0,0,.75) 100%','transparent 55%,rgba(80,60,30,.22) 100%')
    s=s.replace('background:linear-gradient(180deg,rgba(0,0,0,.7),transparent);display:flex;justify-content:space-between;align-items:flex-start;padding:62px 64px 0;box-sizing:border-box;color:#efe6d2','background:linear-gradient(180deg,rgba(239,231,214,.95),transparent);display:flex;justify-content:space-between;align-items:flex-start;padding:62px 64px 0;box-sizing:border-box;color:#1d1a16')
    s=s.replace('#top .b i{color:#F6C343}','#top .b i{color:#b07d12}')
    s=s.replace('font-family:T;color:#efe6d2;font-size:96px','font-family:T;color:#1d1a16;font-size:96px').replace('font-family:T;color:#F6C343;font-size:60px','font-family:T;color:#b07d12;font-size:60px')
    s=s.replace('#cr{position:absolute;right:14px;top:300px;writing-mode:vertical-rl;font-size:15px;color:#efe6d2','#cr{position:absolute;right:14px;top:300px;writing-mode:vertical-rl;font-size:15px;color:#1d1a16')
    s=s.replace('.paper img{filter:contrast(1.05) sepia(.12)}','.paper img{filter:none}')
    return s

def build(cfg):
    out=cfg['out']; os.makedirs(out+'/img',exist_ok=True)
    light=cfg.get('light',False); board.COLOR=cfg.get('color',light)
    T=cfg['T']
    with open(out+'/hook.html','w') as f: f.write(hook_html(out,cfg['hook'],light))
    subprocess.run(['google-chrome','--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=1080,1920','--virtual-time-budget=3000',f'--screenshot={out}/hook.png',f'file://{out}/hook.html'],capture_output=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{out}/hook.png','-q:v','3',f'{out}/hook.jpg'])
    els,strings,cams,js,creds,BH=board.build(dict(beats=cfg['beats'],y0=cfg.get('y0',260)),out)
    endT=cfg['endT']
    hp=page.page(els,strings,cams,js,creds,BH,gen.caps(T),'hook.jpg',cfg['end'],cfg['top'],endT=endT,hook_end=cfg['hook_end'],yt=False)
    hp=hp.replace('if(!p||t>','if(!p||t<%s||t>'%(cfg['hook_end']-0.1))
    hp=hp.replace('Nowy odcinek w każdą niedzielę o 18:00 · solysol.pl',cfg['endsub'])
    if light: hp=lighten(hp)
    open(out+'/index.html','w').write(hp)
    json.dump(dict(creds=creds,dur=cfg['dur']),open(out+'/meta.json','w'),ensure_ascii=False)
    # audio
    SP=cfg['SP']; dur=cfg['dur']
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',cfg['audio'],'-stream_loop','-1','-i',MUS,'-filter_complex',
      f"[0:a]atempo={SP},apad[v];[1:a]volume=0.3,afade=t=out:st={dur-1.5}:d=1.5[m];[v][m]amix=inputs=2:duration=first:normalize=0,atrim=0:{dur},loudnorm=I=-14:TP=-1.5[a]",
      '-map','[a]','-c:a','aac','-b:a','128k',out+'/audio.m4a'])
    print('beats',len(cfg['beats']),'photos',len(creds),'BH',BH,'dur',dur)
    return creds

def render(out,dur,fps=24):
    subprocess.run(['node','/home/claude/w/kit/rend.js',out+'/index.html','1080','1920',str(fps),str(dur),out+'/raw.mp4',out+'/audio.m4a'],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',out+'/raw.mp4','-vf','scale=720:1280','-c:v','libx264','-preset','veryfast','-crf','28','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',out+'/reel.mp4'],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',out+'/reel.mp4','-vf','fps=1/4,scale=270:-1,tile=7x2','-frames:v','1',out+'/sheet.jpg'])
    print(os.path.getsize(out+'/reel.mp4')/1e6,'MB')

def stills(out,ts):
    subprocess.run(['node','/home/claude/w/kit/rend.js',out+'/index.html','1080','1920','1','1',out+'/st.jpg','x']+[str(t) for t in ts],check=True)

def words(T,word,after=0.0,end=False): return gen.wt(T,word,after,end)
