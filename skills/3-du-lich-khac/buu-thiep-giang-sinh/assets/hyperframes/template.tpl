<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Bưu thiếp Giáng sinh</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{font-family:Playball;src:url(assets/fonts/Playball-Regular.ttf)}
@font-face{font-family:Roboto;src:url(assets/fonts/Roboto-VariableFont.ttf);font-weight:100 900}
*{box-sizing:border-box;margin:0}
html,body{margin:0;background:#9E1428}
#root{position:relative;width:100%;height:100%;overflow:hidden;font-family:Roboto,sans-serif;color:#FFF6E6}
.fill{position:absolute;inset:0}
#bg-red{background:radial-gradient(120% 70% at 50% 25%,#B81B32,#9E1428 45%,#7C0D1E)}
#bg-pine{background:radial-gradient(120% 70% at 50% 25%,#17574644,transparent 60%),linear-gradient(#0F4033,#0A2E25)}
#bg-cream{background:#FFF6E6}
.scene{position:absolute;inset:0}
.stamp{position:absolute;filter:drop-shadow(0 22px 34px #0007)}
.paper{position:absolute;inset:0;background:#FFFDF7}
.win{position:absolute;overflow:hidden;background:#D9A712}
.win video{position:absolute;left:0;display:block}
#v2{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
#shade{background:linear-gradient(transparent 52%,#0A2E25c8 88%)}
h1{position:absolute;left:0;width:1080px;padding:0 60px;text-align:center;font:400 132px/1.25 Playball,cursive;letter-spacing:-1px;white-space:nowrap}
#t2a,#t2b{text-shadow:0 3px 16px #0A2E25d9}
.gold{color:#FEC529}.red{color:#9E1428}
.line{position:absolute;left:0;width:1080px;text-align:center}
.flake{position:absolute;border-radius:50%;background:currentColor;left:0;top:0}
.ball{position:absolute;width:90px;height:150px;transform-origin:45px 0}
.ball svg{position:absolute;left:0;top:0;overflow:visible}
.light{position:absolute;width:52px;height:52px;border-radius:50%;background:radial-gradient(circle,#FFF3C4 0,#FEC529 22%,#FEC52966 30%,#FEC52900 72%)}
#mark{position:absolute;left:775px;top:1492px;width:270px;height:154px}
</style></head>
<body>
<div id="root" data-composition-id="giang-sinh" data-start="0" data-width="1080" data-height="1920" data-duration="%TONG%">
  <div class="fill" id="bg-red"></div><div class="fill" id="bg-pine"></div><div class="fill" id="bg-cream"></div>
  <div class="fill" id="snow-back"></div>
  %CANH%
  <div class="fill" id="green"><canvas id="garland" class="fill" width="1080" height="1920"></canvas><div id="balls"></div><div id="lights"></div></div>
  <div class="fill" id="snow-front"></div>
  <audio id="mix" src="assets/mix.wav" data-start="0" data-duration="%TONG%" data-track-index="9" data-volume="1"></audio>
</div>
<script>
%JS%
</script>
</body></html>
