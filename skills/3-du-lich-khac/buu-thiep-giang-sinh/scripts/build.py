#!/usr/bin/env python3
"""Cắt cảnh, trộn tiếng và sinh hyperframes/index.html từ kich-ban.json.  python3 build.py <job>"""
import json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
R=os.path.abspath(sys.argv[1]); HF=f'{R}/hyperframes'; A=f'{HF}/assets'
K=json.load(open(f'{R}/kich-ban.json')); T=K['moc']; C=K['canh']; CH=K['chu']; BAR=K['o_nhip']
assert len(T)==7 and len(C)==5 and len(K['tem_cuoi'])==3,'Mẫu có đúng 6 cảnh: 5 cảnh đơn và cảnh kết 3 con tem'
# ---- cắt cảnh: 30 fps, đổi tốc độ, phóng, cân sáng
def cat(ten,x,dai,w,h):
    sp=x.get('toc_do',1); z=x.get('phong',1); W,H=round(w*z/2)*2,round(h*z/2)*2
    vf=(f"setpts=(PTS-STARTPTS)/{sp},fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={w}:{h}:(iw-ow)*{x.get('x',.5)}:(ih-oh)*{x.get('y',.5)},eq=gamma={x.get('sang',1)}:saturation=1.05,format=yuv420p")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(x['tu']),'-t',str((dai+.3)*sp),'-i',f"{R}/source/{x['src']}",'-an','-vf',vf,
        '-frames:v',str(round((dai+.1)*30)),'-c:v','libx264','-preset','veryfast','-crf','15','-g','15',f'{A}/{ten}.mp4'],check=True)
O={'a':(952,616),'b':(450,350),'c':(510,350)}   # ô ảnh của ba con tem cảnh cuối
viec=[(f'c{i+1}',x,T[i+1]-T[i],1080,1920) for i,x in enumerate(C)]+[(f'c6{k}',x,T[6]-T[5],*O[k]) for k,x in zip('abc',K['tem_cuoi'])]
with ThreadPoolExecutor(3) as ex: list(ex.map(lambda v:cat(*v),viec))
# ---- tiếng: nhạc + tiếng thật cảnh 1 (nếu có) + tiếng đóng dấu
E=T[6]; N=K['nhac']; ho=K.get('tieng_canh_1',False)
ins=['-ss',str(N.get('tu',0)),'-t',str(E),'-i',f"{R}/{N['file']}",'-f','lavfi','-i',"aevalsrc='0.9*sin(2*PI*(95-60*t)*t)*exp(-22*t)+0.35*(random(0)*2-1)*exp(-70*t)':s=48000:d=0.35"]
fc=f"[0:a]aresample=48000,aformat=channel_layouts=stereo,{'volume=-8dB:enable=' + chr(39) + f'lt(t,{T[1]})' + chr(39) + ',' if ho else ''}afade=t=out:st={E-1.2:.2f}:d=1.2[m];[1:a]aformat=channel_layouts=stereo,volume=-6dB,adelay={round((T[5]+BAR)*1000)}:all=1[c];"
if ho:
    ins+=['-ss',str(C[0]['tu']),'-t',str(T[1]+.1),'-i',f"{R}/source/{C[0]['src']}"]
    fc+=f"[2:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=120,volume=-5dB,afade=t=out:st={T[1]-.2:.2f}:d=0.3[h];"
fc+=f"[m][c]{'[h]' if ho else ''}amix=inputs={3 if ho else 2}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]"
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','[o]','-t',str(E),f'{A}/mix.wav'],check=True)
# ---- HTML
def stamp_path(w,h,step=42,r=12):
    nx,ny=round(w/step),round(h/step);sx,sy=w/nx,h/ny;d='M0 0'
    for i in range(nx): c=(i+.5)*sx; d+=f'L{c-r:.1f} 0A{r} {r} 0 0 0 {c+r:.1f} 0'
    d+=f'L{w} 0'
    for i in range(ny): c=(i+.5)*sy; d+=f'L{w} {c-r:.1f}A{r} {r} 0 0 0 {w} {c+r:.1f}'
    d+=f'L{w} {h}'
    for i in reversed(range(nx)): c=(i+.5)*sx; d+=f'L{c+r:.1f} {h}A{r} {r} 0 0 0 {c-r:.1f} {h}'
    d+=f'L0 {h}'
    for i in reversed(range(ny)): c=(i+.5)*sy; d+=f'L0 {c+r:.1f}A{r} {r} 0 0 0 0 {c-r:.1f}'
    return d+'Z'
def vid(n,style=''):
    s=T[n-1];return f'<video id="v{n}" src="assets/c{n}.mp4" muted playsinline data-start="{s}" data-duration="{T[n]-s:.2f}" data-track-index="{n%2}" style="{style}"></video>'
def stamp(n,x,y,w,h,pos,pad=30):
    ww,wh=w-2*pad,h-2*pad;vh=ww*1920/1080
    return f'<div class="stamp" id="st{n}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="paper" style="clip-path:path(\'{stamp_path(w,h)}\')"><div class="win" style="left:{pad}px;top:{pad}px;width:{ww}px;height:{wh}px">{vid(n,f"width:{ww}px;height:{vh:.1f}px;top:{-(vh-wh)*pos:.1f}px")}</div></div></div>'
def big(n,pos): return stamp(n,16,446,1048,1450,pos,24)
def tem6(k,x,y,w,h,pad,track):  # canh cuoi: ba con tem, clip da cat dung kich thuoc o anh
    return f'<div class="stamp" id="st6{k}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="paper" style="clip-path:path(\'{stamp_path(w,h,34,9)}\')"><div class="win" style="left:{pad}px;top:{pad}px;width:{w-2*pad}px;height:{h-2*pad}px"><video id="v6{k}" src="assets/c6{k}.mp4" muted playsinline data-start="{T[5]}" data-duration="{T[6]-T[5]:.2f}" data-track-index="{track}" style="width:{w-2*pad}px;height:{h-2*pad}px;top:0"></video></div></div></div>'
def h(i,top,size,txt,cls='',extra=''): return f'<h1 id="{i}" class="{cls}" style="top:{top-round(size*.125)}px;font-size:{size}px;{extra}">{txt}</h1>'
mark=f'''<svg id="mark" viewBox="0 0 350 200" fill="none" stroke="#9E1428" stroke-width="5"><circle cx="100" cy="100" r="92"/><circle cx="100" cy="100" r="62" stroke-width="3"/><path id="ring" d="M100 100m-71 0a71 71 0 1 1 142 0a71 71 0 1 1 -142 0" stroke="none"/><text fill="#9E1428" stroke="none" font-family="Roboto" font-weight="800" font-size="20.5" letter-spacing="1.6"><textPath href="#ring" textLength="432">{K['dau']['vong']}</textPath></text><text x="100" y="98" text-anchor="middle" fill="#9E1428" stroke="none" font-family="Roboto" font-weight="900" font-size="36">{K['dau']['ngay']}</text><text x="100" y="126" text-anchor="middle" fill="#9E1428" stroke="none" font-family="Roboto" font-weight="700" font-size="24">{K['dau']['nam']}</text>'''+''.join(f'<path d="M200 {v}q18 -13 36 0t36 0t36 0t36 0"/>' for v in(62,87,112,137))+'</svg>'
S=[stamp(1,54,446,972,1450,1,24)+h('t1',262,154,CH['1'],'gold'),
 vid(2)+'<div class="fill" id="shade"></div>'+h('t2a',1330,132,CH['2a'],'','text-align:left;padding-left:80px')+h('t2b',1462,132,CH['2b'],'gold','text-align:left;padding-left:80px'),
 big(3,1)+h('t3',284,106,CH['3']),
 big(4,.1)+h('t4',276,122,CH['4']),
 big(5,.3)+h('t5',270,128,CH['5']),
 tem6('a',42,196,996,660,22,2)+tem6('b',30,846,486,386,18,3)+tem6('c',506,858,546,386,18,4)+mark+h('t6',1268,140,CH['6'],'red')+
 '<div class="line" id="ny" style="top:1424px;font-size:44px;font-weight:700;color:#0F4033">'+CH['phu']+'</div><img id="logo" src="assets/'+K['logo']+'" alt="" style="position:absolute;left:365px;top:1488px;width:350px"><div class="line" id="web" style="top:1652px;font-size:42px;font-weight:800;color:#2A1512">'+K['web']+'</div><div class="line" id="wa" style="top:1706px;font-size:38px;font-weight:600;color:#2A1512">'+K['lien_he']+'</div>']
scenes=''.join(f'<div class="scene" id="s{i+1}">{x}</div>' for i,x in enumerate(S))
js=open(f'{HF}/chuyen-dong.js').read().replace('__T__',str(T)).replace('__O_NHIP__',str(BAR))
p=open(f'{HF}/template.tpl').read()
for k,v in (('%TONG%',str(E)),('%CANH%',f'<div id="scenes">{scenes}</div>'),('%JS%',js)): p=p.replace(k,v)
open(f'{HF}/index.html','w').write(p); print('Tổng',E,'giây')
