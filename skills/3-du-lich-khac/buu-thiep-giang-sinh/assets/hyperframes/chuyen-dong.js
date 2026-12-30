const T=__T__,BAR=__O_NHIP__,END=T[6]
let seed=7;const R=()=>(seed=(seed*16807)%2147483647)/2147483647
const $=id=>document.getElementById(id)
const X=t=>-40+t*1160,Y=t=>46+Math.abs(Math.sin(t*Math.PI*2))*104
const g=$('garland').getContext('2d'),greens=['#0C3A2A','#145238','#1E6B47','#2C8559','#0E4631']
for(let L=0;L<3;L++)for(let i=0;i<1500;i++){const t=R(),x=X(t),y=Y(t)+(R()-.5)*26,a=(R()-.5)*2.6+(R()<.5?0:Math.PI)+.35,l=26+R()*42;g.strokeStyle=greens[Math.min(4,L+Math.floor(R()*3))];g.lineWidth=2.4+R()*2;g.lineCap='round';g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*l*.6,y+Math.sin(a)*l*.6,x+Math.cos(a)*l,y+Math.sin(a)*l+7);g.stroke()}
for(let i=0;i<260;i++){const t=R();g.strokeStyle='#ffffffcc';g.lineWidth=2;const x=X(t),y=Y(t)-14+R()*20,a=-R()*3.1;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a)*15,y+Math.sin(a)*15);g.stroke()}
const tl=gsap.timeline({paused:true})
// ornaments: the accent ones are cream on red and red on the other backgrounds
const COL={gold:['#FFD75E','#C98A0C'],cream:['#FFF6E6','#C9B79A'],red:['#E23A50','#7C0D1E']}
const orb=(k,r,d,id)=>`<g class="${k}"><defs><radialGradient id="${id}" cx=".33" cy=".3" r=".75"><stop offset="0" stop-color="#fff"/><stop offset=".22" stop-color="${COL[k][0]}"/><stop offset="1" stop-color="${COL[k][1]}"/></radialGradient></defs><path d="M45 0V${d-r}" stroke="#E9B949" stroke-width="3"/><rect x="37" y="${d-r-9}" width="16" height="12" fill="#D9A32E"/><circle cx="45" cy="${d}" r="${r}" fill="url(#${id})"/></g>`
;[[.115,31,58,0],[.27,38,72,1],[.42,25,44,0],[.6,25,44,1],[.76,38,74,0],[.9,30,56,1]].forEach(([t,r,d,alt],i)=>{
  $('balls').insertAdjacentHTML('beforeend',`<div class="ball" id="b${i}" style="left:${X(t)-45}px;top:${Y(t)}px"><svg width="90" height="150">${alt?orb('cream',r,d,'gc'+i)+orb('red',r,d,'gr'+i):orb('gold',r,d,'gg'+i)}</svg></div>`)
  const p=BAR*(1+i%2),n=Math.ceil(END/p)
  tl.fromTo('#b'+i,{rotation:i%2?-4:4},{rotation:i%2?4:-4,duration:p,ease:'sine.inOut',repeat:n,yoyo:true},0)})
for(let i=0;i<20;i++){const t=.02+i*.05;$('lights').insertAdjacentHTML('beforeend',`<div class="light" id="l${i}" style="left:${X(t)-26}px;top:${Y(t)+(i%2?14:-6)-26}px"></div>`)
  tl.fromTo('#l'+i,{opacity:i%2?1:.5},{opacity:i%2?.5:1,duration:BAR,ease:'sine.inOut',repeat:Math.ceil(END/BAR),yoyo:true},0)}
// snow
const snow=(box,n,a,max)=>{for(let i=0;i<n;i++){const s=(2+R()*R()*max)*2,e=document.createElement('div'),x=R()*1080,v=46+R()*70,y0=R()*2000-40;e.className='flake';e.style.cssText=`width:${s}px;height:${s}px;opacity:${(a*(.35+R()*.65)).toFixed(2)}`;$(box).append(e)
  // start position wraps once the flake leaves the bottom
  const t1=(1960-y0)/v;tl.fromTo(e,{y:y0},{y:Math.min(1960,y0+v*END),duration:Math.min(t1,END),ease:'none'},0)
  if(t1<END)tl.fromTo(e,{y:-40},{y:-40+v*(END-t1),duration:END-t1,ease:'none',immediateRender:false},t1)
  const w=1.6+R()*1.6;tl.fromTo(e,{x:x-14},{x:x+14,duration:w,ease:'sine.inOut',repeat:Math.ceil(END/w),yoyo:true},0)}}
snow('snow-back',110,.6,8);snow('snow-front',12,.75,5)
// scenes
const BG=['red',null,'pine','red','pine','cream']
BG.forEach((c,i)=>{const t=T[i],n=i+1
  for(let k=1;k<7;k++)tl.set('#s'+k,{opacity:k===n?1:0},t)
  for(const k of['red','pine','cream'])tl.set('#bg-'+k,{opacity:k===c?1:0},t)
  tl.set('#green',{opacity:c?1:0},t)
  tl.set('.ball .cream',{opacity:c==='red'?1:0},t);tl.set('.ball .red',{opacity:c==='red'?0:1},t)
  tl.set('#snow-back',{color:c==='cream'?'#F0C9A8':'#ffffff'},t);tl.set('#snow-front',{opacity:c==='cream'?0:1,color:'#ffffff'},t)
  if(n>2&&n<6)tl.fromTo('#st'+n,{y:-36},{y:0,duration:.55,ease:'power3.out',immediateRender:false},t)})
// end card: three stamps, everyone waving
;[['a',-1.2],['b',-2],['c',1.6]].forEach(([k,r],i)=>tl.fromTo('#st6'+k,{y:i?36:-36,rotation:r},{y:0,rotation:r,duration:.55,ease:'power3.out',immediateRender:false},T[5]))
const write=(id,t,d=.5)=>tl.fromTo(id,{clipPath:'inset(-20% 100% -20% 0%)'},{clipPath:'inset(-20% 0% -20% 0%)',duration:d,ease:'power1.inOut'},t)
write('#t1',.03);write('#t2a',T[1]+.06,.4);write('#t2b',T[1]+.36,.45);write('#t3',T[2]+.12,.7);write('#t4',T[3]+.12,.6);write('#t5',T[4]+.1);write('#t6',T[5]+.25)
const hit=T[5]+BAR
tl.fromTo('#mark',{opacity:0,scale:1.7,rotation:-24},{opacity:1,scale:1,rotation:-14,duration:.16,ease:'power3.in'},hit-.16)
;['#ny','#logo','#web','#wa'].forEach((e,i)=>tl.fromTo(e,{opacity:0,y:22},{opacity:1,y:0,duration:.35,ease:'power2.out'},T[5]+2.05+i*.12))
window.__timelines['giang-sinh']=tl
