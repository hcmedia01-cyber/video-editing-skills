"""Tính khối "mo" (tiêu đề mở đầu): mỗi dòng chữ được phóng cho vừa đúng bề ngang 880 px.
~/.tour-ad-video/asr/bin/python do_chu.py "HẠ LONG" "KHÁCH SẠN" "TÊN KHÁCH SẠN"
Dòng đầu là chữ trắng mảnh, các dòng sau là chữ vàng có sóng xanh. Chép kết quả vào kich-ban.json."""
import json,sys
from pathlib import Path
from PIL import ImageFont
F=str(Path(__file__).resolve().parent.parent/'assets/hyperframes/assets/fonts/Montserrat.ttf'); W=880
def rong(t,w):
    f=ImageFont.truetype(F,1000); f.set_variation_by_axes([w]); return f.getlength(t)/1000
co=lambda t,w: min(200,int(W/rong(t,w)))
top,*dong=sys.argv[1:]
s=co(top,200); y=int(s*.95); mo=dict(t=.25,d=3.0,w=W,h=0,top=dict(x=-8,y=y,s=s,c=top),chu=[])
for i,x in enumerate(dong):
    w=(900,600,800)[i%3]; n=co(x,w); y+=int(n*1.08+s*.2); s=n; mo['chu'].append(dict(x=0,y=y,s=s,w=w,c=x))
mo['h']=y+40
print('"mo": '+json.dumps(mo,ensure_ascii=False))
