<!doctype html><html lang="vi"><head><meta charset="utf-8">
<!-- Sinh tự động: sửa hyperframes/template.tpl và kich-ban.json rồi chạy build.py, không sửa index.html -->
<script src="assets/gsap.min.js"></script><style>
@font-face{font-family:Mont;src:url(assets/fonts/Montserrat.ttf);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
#root{position:relative;width:100%;height:100%;background:#07171a;overflow:hidden;font-family:Mont;color:#fff}
.v,.v video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.v{overflow:hidden}
.che{position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,22,26,.62) 0,rgba(3,22,26,.30) 190px,rgba(3,22,26,0) 380px,rgba(3,22,26,0) 1270px,rgba(3,22,26,.42) 1500px,rgba(3,22,26,.82) 1920px)}
.pd{position:absolute;left:60px;right:60px;bottom:150px;text-align:center}
.pd b{display:block;font-weight:700;font-size:45px;line-height:1.24;text-shadow:0 2px 14px rgba(0,0,0,.55);text-wrap:balance}
.pd i{display:block;font-style:normal;font-weight:400;font-size:28px;line-height:1.3;margin-top:10px;color:#eef4f3;text-shadow:0 2px 10px rgba(0,0,0,.6);text-wrap:balance}
.nh{position:absolute;left:0;right:0;top:1385px}
.nh .in{display:flex;justify-content:center;align-items:center;gap:20px}
.nh img{height:74px}
.bar{width:6px;height:78px;background:#E5A61C;border-radius:3px}
.nh .tx{text-align:center;padding:0 6px;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.nh b{display:block;font-weight:700;font-size:37px;line-height:1.25}
.nh i{display:block;font-style:normal;font-weight:400;font-size:25px;line-height:1.25}
.mo{position:absolute;left:100px;top:400px}
.ch{position:absolute}
svg{overflow:visible;display:block;font-family:Mont;filter:drop-shadow(0 3px 16px rgba(0,20,24,.45))}
.lo{position:absolute;left:72px;top:64px}
.lo .in,.lk{display:flex;align-items:center}
.lo .a{height:100px}.lo .b{height:120px}
.lo span{margin:0 26px}
#ket{position:absolute;inset:0}
#ket .in{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.lk .a{height:190px}.lk .b{height:216px}
.tag{margin-top:84px;font-weight:600;font-size:50px;line-height:1.3;color:#f0c65c;text-align:center;width:900px}
.tag em{font-style:normal;white-space:nowrap;display:inline-block}
.en{margin-top:22px;font-weight:400;font-size:31px;color:#e3eeec;text-align:center;width:900px}
.web{margin-top:70px;font-weight:600;font-size:40px;letter-spacing:2px;color:#fff}
.tr{position:absolute;inset:0;background:linear-gradient(180deg,#2f6d79 0,#6fa3a6 28%,#e9d3a4 52%,#fff 66%);mix-blend-mode:multiply}
.w{position:relative}.w img{display:block;height:100%}
.gl{position:absolute;inset:0;filter:drop-shadow(0 0 5px rgba(255,236,186,.95)) drop-shadow(0 0 16px rgba(255,214,120,.75))}
.sh{position:absolute;inset:0;overflow:hidden;-webkit-mask-size:100% 100%;mask-size:100% 100%}
.sh u{position:absolute;top:-10%;left:0;width:42%;height:120%;background:linear-gradient(105deg,rgba(255,255,255,0) 8%,rgba(255,240,200,.55) 36%,#fff 50%,rgba(255,240,200,.55) 64%,rgba(255,255,255,0) 92%)}
.lo span,.lk span{width:2px;background:linear-gradient(180deg,rgba(229,166,28,0),#f1cf7a 50%,rgba(229,166,28,0))}
.lo span{height:104px}.lk span{height:230px;margin:0 38px}
.lo .w>img,.lk .w>img{filter:drop-shadow(0 2px 8px rgba(0,18,22,.5))}
#ket .in{background:radial-gradient(ellipse 95% 60% at 50% 44%,#1a5a61 0,#0d3a41 48%,#06222a 100%)}
.lo .in::before{content:"";position:absolute;left:-260px;top:-230px;width:1150px;height:560px;z-index:-1;background:radial-gradient(ellipse closest-side,rgba(3,26,30,.62),rgba(3,26,30,.35) 55%,rgba(3,26,30,0))}
.ch .in::before{content:"";position:absolute;left:-80px;top:-262px;width:1080px;height:900px;z-index:-1;background:linear-gradient(180deg,rgba(3,34,39,.62) 0,rgba(3,34,39,.55) 45%,rgba(3,34,39,.22) 75%,rgba(3,34,39,0) 100%)}
</style></head><body>
<div id="root" data-composition-id="hop-tac" data-start="0" data-duration="%TONG%" data-width="1080" data-height="1920">
%CANH%<div class="che"></div>
%LOP%
<audio id="mix" src="assets/mix.m4a" data-start="0" data-duration="%TONG%" data-track-index="9" data-volume="1"></audio></div>
<script>const tl=gsap.timeline({paused:true});
%JS%
window.__timelines["hop-tac"]=tl;</script></body></html>
