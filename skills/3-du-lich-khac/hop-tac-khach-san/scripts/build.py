#!/usr/bin/env python3
"""Cắt cảnh, trộn tiếng và sinh hyperframes/index.html từ kich-ban.json.  python3 build.py <job>"""
import json,subprocess,os,sys,hashlib,math
from concurrent.futures import ThreadPoolExecutor
R=os.path.abspath(sys.argv[1]); A=f'{R}/hyperframes/assets'
for p in (f'{A}/c',f'{R}/work'): os.makedirs(p,exist_ok=True)
K=json.load(open(f'{R}/kich-ban.json')); L=K['logo']
GRADE={'mat':"curves=all='0/0 .18/.24 .45/.55 .8/.87 1/1',eq=contrast=1.05:saturation=1.12",'sang':"eq=contrast=1.05:saturation=1.10:gamma=1.03",'toi':"curves=all='0/0 .18/.27 .45/.60 .8/.90 1/1',eq=contrast=1.06:saturation=1.16",
 'xem':"curves=all='0/0 .25/.24 .6/.62 .85/.88 1/.98',eq=contrast=1.12:saturation=1.55:gamma=1.02,colorbalance=rh=.15:gh=.03:bh=-.10:rm=.06:bm=-.05"}
TONE=("colorbalance=rs=-.05:gs=.015:bs=.05:rm=.015:bm=-.01:rh=.045:gh=.015:bh=-.04,"
 "split[a][b];[b]gblur=sigma=18,eq=brightness=-.03[c];[a][c]blend=all_mode=screen:all_opacity=.13,unsharp=5:5:.45,format=yuv420p")
def cat(c):
    src=f"{R}/source/{c['src']}"; sp=c.get('speed',1); d=c['d']+.1
    crop=c.get('crop','')            # ví dụ "crop=in_w*.9:in_h*.9"
    vf=','.join(x for x in [f"setpts=(PTS-STARTPTS)/{sp}","fps=30",crop,"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920",GRADE[c.get('g','sang')],TONE] if x)
    key=hashlib.md5(json.dumps([src,os.path.getmtime(src),c['in'],d,vf]).encode()).hexdigest()[:10]; out=f'{A}/c/{key}.mp4'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(c['in']),'-t',str(d*sp+.3),'-i',src,'-an','-filter_complex',f'[0:v]{vf}','-frames:v',str(round(d*30)),'-c:v','libx264','-preset','veryfast','-crf','15','-g','15','-pix_fmt','yuv420p',out],check=True)
    c['file']=f'assets/c/{key}.mp4'
t=0
for c in K['canh']: c['t']=round(t,3); t=round(t+c['d'],3)
for c in K['canh']:   # cảnh người nói bỏ trống "in": tự khớp khẩu hình với đoạn giọng đang phát
    if 'in' not in c: g=next((g for g in K['giong'] if g['t']+g['out']-g['in']>c['t']),K['giong'][-1]); c['in']=max(0,round(c['t']-g['t']+g['in'],3))
KET=round(t-.35,3); TONG=round(KET+K['ket'],3)
with ThreadPoolExecutor(3) as ex: list(ex.map(cat,K['canh']))
# ---- âm thanh: các đoạn giọng đặt theo mốc, nhạc tự nhỏ dưới giọng
def tieng():
    v=K['giong']; n=len(v); ins=[]; fc=[]
    for i,x in enumerate(v):
        f=x.get('file','work/giong.wav'); d=x['out']-x['in']
        ins+=['-ss',str(x['in']),'-t',str(d),'-i',f'{R}/{f}']
        fc.append(f"[{i}]aresample=48000,aformat=channel_layouts=mono,afade=t=in:d=0.05,afade=t=out:st={d-.12:.3f}:d=0.12,adelay={int(x['t']*1000)}[v{i}]")
    m=K['nhac']; ins+=['-ss',str(m['in']),'-t',str(TONG),'-i',f"{R}/{m['file']}"]
    fc.append(''.join(f'[v{i}]' for i in range(n))+f'amix={n}:normalize=0,apad=whole_dur={TONG},asplit[v][sc]')
    fc.append(f"[{n}]aresample=48000,aformat=channel_layouts=stereo,volume={m['db']}dB,equalizer=f=2200:t=q:w=.9:g=-3,afade=t=in:d=0.6,afade=t=out:st={TONG-2.2}:d=2.2[m0]")
    fc.append("[m0][sc]sidechaincompress=threshold=.016:ratio=6:attack=60:release=650[m];[v]pan=stereo|c0=c0|c1=c0[vs];[vs][m]amix=2:normalize=0[o]")
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[o]','-t',str(TONG),f'{R}/work/mix0.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{R}/work/mix0.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-c:a','aac','-b:a','256k',f'{A}/mix.m4a'],check=True)
tieng()
# ---- HTML
H=[];J=[]
for i,c in enumerate(K['canh']):
    H.append(f'<div class="v"><video id="c{i}" class="clip" src="{c["file"]}" muted playsinline data-start="{c["t"]}" data-duration="{c["d"]}" data-track-index="0"></video>'+(f'<div id="tr{i}" class="clip tr" data-start="{c["t"]}" data-duration="{c["d"]}" data-track-index="1"></div>' if c.get('g')=='xem' else '')+'</div>')
    z=c.get('zoom',[1.0,1.06]); J.append(f'tl.fromTo("#c{i}",{{scale:{z[0]}}},{{scale:{z[1]},duration:{c["d"]},ease:"none"}},{c["t"]});')
    if c.get('mo'): J.append(f'tl.fromTo("#c{i}",{{opacity:0}},{{opacity:1,duration:{c["mo"]},ease:"power1.inOut"}},{c["t"]});')
def clip(cls,i,t,d,tr,inner): H.append(f'<div id="{cls}{i}" class="clip {cls}" data-start="{t}" data-duration="{d}" data-track-index="{tr}"><div class="in">{inner}</div></div>')
for i,s in enumerate(K['phude']):
    clip('pd',i,s['t'],round(s['out']-s['t'],3),3,f'<b>{s["vi"]}</b><i>{s["en"]}</i>')
    J.append(f'tl.fromTo("#pd{i} .in",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.22,ease:"power2.out"}},{s["t"]});')
for i,s in enumerate(K.get('nhan',[])):
    d=s['d'];t=s['t']
    clip('nh',i,t,d,4,f'<img src="assets/{L["bieu_tuong"]}"><div class="bar l"></div><div class="tx"><b>{s["vi"]}</b><i>{s["en"]}</i></div><div class="bar r"></div>')
    q=f'#nh{i}'
    J.append(f'''tl.fromTo("{q} img",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"power3.out"}},{t});
tl.fromTo("{q} .bar",{{scaleY:0}},{{scaleY:1,duration:.35,ease:"power3.out"}},{t+.12});
tl.fromTo("{q} .tx",{{clipPath:"inset(0 50% 0 50%)",opacity:0}},{{clipPath:"inset(0 0% 0 0%)",opacity:1,duration:.55,ease:"power3.out"}},{t+.28});
tl.to("{q} .in",{{opacity:0,duration:.3}},{t+d-.3});''')
# chữ khối: nền vàng, sóng xanh quét trong lòng chữ
def song(pid,texts,w,h,wy0,wy1,t,d,cls,i,extra=''):
    tx=''.join(f'<text x="{x["x"]}" y="{x["y"]}" font-size="{x["s"]}" font-weight="{x["w"]}">{x["c"]}</text>' for x in texts)
    pts=' '.join(f'{x},{40*math.sin(x/150)+14*math.sin(x/61):.1f}' for x in range(-900,w+901,20))
    svg=(f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><clipPath id="{pid}">{tx}</clipPath></defs>'
     f'<g clip-path="url(#{pid})"><rect x="-50" y="-50" width="{w+100}" height="{h+100}" fill="#E5A61C"/>'
     f'<g id="{pid}w"><polygon points="-900,-1400 {pts} {w+900},-1400" fill="#12919B"/></g></g>{extra}</svg>')
    clip(cls,i,t,d,5,svg)
    J.append(f'tl.fromTo("#{pid}w",{{x:-380,y:{wy0}}},{{x:320,y:{wy1},duration:{d},ease:"sine.inOut"}},{t});')
m=K.get('mo')
if m:
    song('mk',m['chu'],m['w'],m['h'],m['h']*.22,m['h']*.55,m['t'],m['d'],'mo',0,f'<g id="mtop"><text x="{m["top"]["x"]}" y="{m["top"]["y"]}" font-size="{m["top"]["s"]}" font-weight="200" fill="#fff" letter-spacing="{m["top"].get("ls",0)}">{m["top"]["c"]}</text></g>')
    J.append(f'''tl.fromTo("#mtop",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.8,ease:"power3.out"}},{m["t"]});
tl.fromTo("#mo0 g[clip-path]",{{opacity:0}},{{opacity:1,duration:.7,ease:"power2.out"}},{m["t"]+.45});
tl.to("#mo0 .in",{{opacity:0,duration:.45}},{m["t"]+m["d"]-.45});''')
for i,s in enumerate(K.get('chuong',[])):
    fs=s.get('s',150); w=960; al=s.get('al','start'); 
    song(f'ck{i}',[{'x':0,'y':fs*.95,'s':fs,'w':900,'c':s['to']}],w,int(fs*1.75),fs*.30,fs*.75,s['t'],s['d'],'ch',i,f'<text class="nho" x="4" y="{fs*1.55}" font-size="{fs*.5}" font-weight="500" fill="#fff" letter-spacing="1">{s["nho"]}</text>')
    J.append(f'''tl.set("#ch{i}",{{top:{s.get("y",300)},left:{s.get("x",80)}}},0);
tl.fromTo("#ch{i} .in",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.6,ease:"power3.out"}},{s["t"]});
tl.to("#ch{i} .in",{{opacity:0,duration:.35}},{s["t"]+s["d"]-.35});''')
one=lambda c,f:f'<div class="w {c}"><img src="assets/{f}"><div class="gl"><div class="sh" style="-webkit-mask-image:url(assets/{f});mask-image:url(assets/{f})"><u></u></div></div></div>'
lg=one('a',L['ta'])+'<span></span>'+one('b',L['doi_tac'])
def luot(q,t):   # vệt sáng lướt logo mình rồi sang logo đối tác
    for j,k in enumerate('ab'): J.append(f'tl.fromTo("{q} .{k} u",{{xPercent:-130}},{{xPercent:330,duration:1.15,ease:"sine.inOut",immediateRender:{"true" if q not in DA else "false"}}},{t+j*.5:.2f});')
    DA.add(q)
DA=set()
clip('lo',0,K['logo_tu'],round(KET-K['logo_tu'],3),6,lg); J.append(f'tl.fromTo("#lo0 .in",{{opacity:0}},{{opacity:1,duration:.6}},{K["logo_tu"]});')
x=K['logo_tu']+.5
while x<KET-1.7: luot('#lo0',round(x,2)); x+=4.6
luot('#ket',KET+1.0); luot('#ket',KET+3.0)
E_=K['the']; chu=' '.join('<em>'+''.join(f'<span>{ch}</span>' for ch in w)+'</em>' for w in E_['vi'].split())
H.append(f'<div id="ket" class="clip" data-start="{KET}" data-duration="{K["ket"]}" data-track-index="7"><div class="in"><div class="lk">{lg}</div><div class="tag">{chu}</div><div class="en">{E_["en"]}</div><div class="web">{E_["web"]}</div></div></div>')
J.append(f'''tl.fromTo("#ket .in",{{opacity:0}},{{opacity:1,duration:.35}},{KET});
tl.fromTo("#ket .lk",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.7,ease:"power3.out"}},{KET+.15});
tl.fromTo("#ket .tag span",{{opacity:0}},{{opacity:1,duration:.05,stagger:.035}},{KET+.7});
tl.fromTo("#ket .en,#ket .web",{{opacity:0}},{{opacity:1,duration:.5,stagger:.2}},{KET+2.0});''')
n=len(K['canh']); nl=chr(10)
trang=open(f'{R}/hyperframes/template.tpl').read()
for k,v in (('%TONG%',str(TONG)),('%CANH%',nl.join(H[:n])),('%LOP%',nl.join(H[n:])),('%JS%',nl.join(J))): trang=trang.replace(k,v)
open(f'{R}/hyperframes/index.html','w').write(trang)
print('Tổng',TONG,'giây, thẻ kết từ giây',KET); [print(i,c['t'],c['src'],c['in'],c['d']) for i,c in enumerate(K['canh'])]
