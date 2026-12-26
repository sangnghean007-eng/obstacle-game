// Scene 3 of Ep74 (script v5): half-time, one take, 17.6 s. Everything is counted from the scene's own clock.
const LEN=18.1, FPS=30;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,u)=>a+(b-a)*u,sm=u=>{u=cl(u);return u*u*(3-2*u)},r01=(t,a,b)=>sm((t-a)/(b-a)),out=u=>1-(1-cl(u))**3;
const pop=(t,a,d=.45,k=1.35)=>{const u=(t-a)/d;return u<=0?0:u>=1?1:1-Math.exp(-6*u)*Math.cos(u*9)*(1)};          // past the mark and back
const bump=(t,a,d)=>{const u=(t-a)/d;return u<=0||u>=1?0:Math.sin(Math.PI*u)};
const key=(t,...k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return mix(k[i-1][1],k[i][1],sm((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]};
const wave=(t,f,p=0)=>Math.sin(2*Math.PI*(f*t+p));
let F={},T={},SET;const O=()=>document.getElementById('o').getContext('2d');
async function boot(){await document.fonts.load('80px Bangers');await document.fonts.load('80px Hand');SET=window.SETJ;init(document.getElementById('c'));
 for(const[n,f]of[['p',['calm','calm_shut','horror','shh']],['h',['calm','calm_shut','horror']],['k',['calm','calm_shut','fake']],['s',['calm','calm_shut']],['w',['calm','calm_shut','grin','dead']],['r',['calm','grin']],['l',['calm','no']],['lx',['calm','calm_shut']]])F[n]=await Fig.load(n,FIG[n],f);
 T.bg=tex(await img(SET.bg));T.leaf=tex(await img(SET.leaf));T.in=tex(await img(SET.inside));T.board=document.createElement('canvas');T.board.width=900;T.board.height=SET.boardH||620;T.bt=null;tools()}
// ---- the sheet on the wall is a roller blind: it comes down because Loew pulls its cord
const BLIND={cord:500,top:392,shut:418};
function sheet(){const c=document.createElement('canvas');c.width=900;c.height=560;const x=c.getContext('2d'),q=x.createLinearGradient(0,0,900,560);q.addColorStop(0,'#fffdf6');q.addColorStop(.6,'#f3efe4');q.addColorStop(1,'#ddd7c8');x.fillStyle='#14161c';x.fillRect(0,0,900,560);x.fillStyle=q;x.fillRect(7,0,886,553);x.fillStyle='rgba(255,255,255,.6)';x.beginPath();x.moveTo(150,0);x.lineTo(300,0);x.lineTo(130,553);x.lineTo(7,553);x.lineTo(7,440);x.fill();
 x.textAlign='center';x.textBaseline='middle';x.font='150px Bangers';x.fillStyle='#1c2030';x.fillText("DON'T",450,108);x.fillText('HUMILIATE',450,252);x.font='205px Bangers';x.fillStyle='#c4182a';x.fillText('BRAZIL',450,418);x.strokeStyle='#c4182a';x.lineWidth=13;x.lineCap='round';x.beginPath();x.moveTo(190,520);x.quadraticCurveTo(450,494,712,516);x.stroke();return c}
function board(t,hand){const S=SET,B=BLIND,[x0,x1]=S.sheet,w=x1-x0,k=w/900,full=560*k,cx=S.cord;let bar;
 if(t<2.50)bar=B.shut;else if(t<3.02&&hand)bar=cl(hand[1]-B.cord,B.shut,B.top+full+46);else{const u=t-3.02;bar=B.top+full+46*Math.exp(-u*5)*Math.cos(u*19)}
 const TG=S.grab;if(hand&&t>=TG)bar=B.top+full+Math.min(70,(t-TG)*420);if(t>=TG+.17){const u=t-TG-.17;bar=B.shut+(full+B.top+70-B.shut)*Math.max(0,1-(u/.20)**1.6)+(u>.20?26*Math.exp(-(u-.2)*7)*Math.abs(Math.sin((u-.2)*24)):0)}const vis=bar-B.top,cv=T.board,c=cv.getContext('2d');cv.height=Math.max(8,Math.min(700,Math.round(vis/k)));const over=Math.max(0,cv.height-560);c.fillStyle='#f3efe4';c.fillRect(0,0,900,cv.height);c.drawImage(T.sheet,0,cv.height-560-over*0);
 const g=c.createLinearGradient(0,0,0,70);g.addColorStop(0,'rgba(30,24,16,.55)');g.addColorStop(1,'rgba(30,24,16,0)');c.fillStyle=g;c.fillRect(0,0,900,70);if(T.bt)gl.deleteTexture(T.bt);T.bt=tex(cv);
 const lit=t>8.86?{mul:[.78,.80,.92]}:{},sw=t<2.5?6*wave(t,.5):t<3.02?0:46*Math.exp(-(t-3.02)*.9)*wave(t,1.05);
 quad(T.soft,x0-26,B.top+14,w+52,vis+40,{tint:[0,0,0,.34],lod:0});quad(T.bt,x0,B.top,w,vis,{s:k,lit});quad(T.bar,x0-10,bar-6,w+20,30,{s:1,lit});quad(T.roll,x0-34,B.top-40,w+68,58,{s:1,lit});
 const u2=t-TG-.17,end=hand&&(t>=2.42&&t<3.02||t>=TG&&u2<0)?hand:u2>=0?[cx-190*Math.exp(-u2*1.6)*Math.cos(u2*7),bar+B.cord-60*Math.exp(-u2*2)]:[cx+sw,bar+B.cord];quad4(T.cordt,[cx-4,bar+18,cx+4,bar+18,end[0]+4,end[1],end[0]-4,end[1]],{s:1,lit});return end}
function tools(){const mk=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));return tex(c)};T.sheet=sheet();T.board.width=900;
 const tube=(c,w,h,a,b,d)=>{c.fillStyle='#14161c';c.beginPath();c.roundRect(0,0,w,h,h/2);c.fill();const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,a);g.addColorStop(.35,b);g.addColorStop(1,d);c.fillStyle=g;c.beginPath();c.roundRect(5,5,w-10,h-10,h/2-5);c.fill()};
 T.roll=mk(880,58,c=>tube(c,880,58,'#8d96a3','#e9edf2','#5d6572'));T.bar=mk(830,30,c=>tube(c,830,30,'#6b5a48','#c9a77e','#5a4632'));T.cordt=mk(8,64,c=>{for(let i=0;i<64;i+=8){c.fillStyle='#14161c';c.fillRect(0,i,8,8);c.fillStyle='#e8d9b0';c.beginPath();c.ellipse(4,i+4,3,4.4,.5,0,7);c.fill()}});
 T.ring=mk(60,60,c=>{c.lineWidth=15;c.strokeStyle='#14161c';c.beginPath();c.arc(30,30,20,0,7);c.stroke();c.lineWidth=8;c.strokeStyle='#d8322f';c.beginPath();c.arc(30,30,20,0,7);c.stroke()});T.pane=mk(420,700,c=>{c.fillStyle='#14161c';c.fillRect(0,0,420,700);c.fillStyle='#7d858c';c.fillRect(6,6,408,688);c.fillStyle='#14161c';c.fillRect(15,15,390,670);const g=c.createRadialGradient(210,170,20,210,260,380);g.addColorStop(0,'#fff3cf');g.addColorStop(.5,'#ffdf9c');g.addColorStop(1,'#e2ad5f');c.fillStyle=g;c.fillRect(20,20,380,660)});T.frost=mk(420,700,c=>{let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<2200;i++){c.fillStyle=r()>.5?'rgba(255,250,230,.35)':'rgba(120,80,40,.22)';c.beginPath();c.arc(20+r()*380,20+r()*660,1.5+r()*3.5,0,7);c.fill()}c.fillStyle='rgba(255,255,255,.28)';c.beginPath();c.moveTo(70,20);c.lineTo(150,20);c.lineTo(20,300);c.lineTo(20,130);c.fill()});T.soft=mk(128,128,c=>{c.filter='blur(7px)';c.fillStyle='#000';c.fillRect(14,14,100,100)})}
// ---- acting. Every figure breathes, blinks, and leads each move with the head
const blink=(t,s,every=2.7)=>{const k=(t+s)%every;return k<.13};
const idle=(t,s,a=1)=>({py:4*a*wave(t,.42,s),px:5*a*wave(t,.21,s*1.7),ch:.9*a*wave(t,.42,s+.1),hd:1.3*a*wave(t,.31,s*2.3),yaw:5*a*wave(t,.17,s*3.1),uaL:2*a*wave(t,.42,s+.2),uaR:-2*a*wave(t,.42,s+.25)});
const add=(...l)=>{const o={};for(const q of l)for(const k in q)o[k]=typeof q[k]==='number'?(o[k]||0)+q[k]:q[k];return o};
const nods=(t,l)=>{let n=0;for(const a of l)n+=bump(t,a,.30)-.25*bump(t,a-.10,.12);return n};
// steps for a sneaking walk to the left: one foot lifts and passes, the other holds the ground. d = distance walked
function sneak(t,d,len,lift,ph=0){const u=d/len+ph,k=((u%1)+1)%1,o={};for(const[s,q]of[['L',0],['R',.5]]){const v=(k+q)%1;let x,y=0;if(v<.5)x=mix(-.5,.5,v/.5);else{const w=(v-.5)/.5;x=mix(.5,-.5,sm(w));y=-Math.sin(Math.PI*w)*lift}o['f'+s]=[x*len,y,y*.12]}o.py=-14*Math.abs(Math.sin(2*Math.PI*u))+18;return o}
const LOW0=t=>{const S=SET,u=pop(t,1.46,.55),grab=r01(t,2.18,2.42),pull=r01(t,2.52,2.86),up=r01(t,3.04,3.26),dn=r01(t,3.92,4.12);const hit=bump(t,3.28,.24)+1.35*bump(t,3.46,.34);
 return add(idle(t,.3,.6),{x:S.lowX,y:S.floor-24,s:S.sL,flip:1,uaL:mix(-62,4,u)+grab*4-pull*(1-up)*92-up*62-dn*14+hit*20,faL:mix(-35,0,u)-pull*(1-up)*14-hit*6,uaR:mix(62,-4,u)+grab*22-pull*(1-up)*8+up*8+dn*40-hit*22,faR:mix(35,0,u)+grab*14,ch:mix(5,-2,u)-grab*3+pull*(1-up)*9-hit*3,hd:grab*4-pull*(1-up)*8-hit*5,nod:hit*10,px:-pull*(1-up)*18,py:mix(38,0,u)+pull*(1-up)*88+hit*20,yaw:key(t,[1.5,10],[2.2,-14],[2.5,-14],[3.0,14],[4,0])})};
const mouthL=t=>[[1.60,1.98],[2.45,2.64],[2.72,2.86],[2.94,3.06],[3.16,3.26],[3.40,3.58],[3.66,3.86]].some(([a,b])=>t>=a&&t<b);
const turnK=(t,...k)=>key(t,...k);
function actors(t){const S=SET,L=[],f0=S.floor;
 // Loew: folded arms, foot tapping; then he shouts, grabs the cord and pulls the message down in front of them
 if(t<8.6){const go=r01(t,5.65,8.4);
  if(t<1.42||t>=4.12){const a=t<1.42?r01(t,1.12,1.4):0,tap=t<1.1?Math.max(0,wave(t,2.3))*16:0,n=nods(t,[5.02]);L.push(['lx',add(idle(t,.3),{x:S.lowX-go*1500,y:f0-24,s:S.sL,flip:t<5.5?1:0,ch:-a*5+(go>0?5:0),hd:-a*7-n*6+(t<1.1?3*wave(t,.9):0),nod:n*14,py:a*26,yaw:key(t,[0,0],[.35,18],[1.0,-10],[1.3,0],[4.2,0],[4.6,20],[5.2,-8]),fR:[0,-tap,-tap*.5],sq:-.09*bump(t,5.40,.2)},go>0?sneak(t,go*1500,230,60):{}),blink(t,.9)||t>.5&&t<.62?'calm_shut':'calm'])}
  else L.push(['l',LOW0(t),mouthL(t)?'no':'calm'])}
 // five-nil: they are busy with each other. One shout, and three heads come round
 const snap=(a)=>1-r01(t,1.52+a,1.66+a),jolt=a=>bump(t,1.50+a,.32),look=r01(t,2.55,2.8)*(1-r01(t,3.95,4.3));
 const walk=(a,d)=>{const g=r01(t,a,a+2.8);return[g,g*d]};
 {const j=jolt(0),[g,d]=walk(5.6,1900),n=nods(t,[4.32,4.68]),joy=snap(0),b=joy*Math.abs(wave(t,1.45)),q=add(idle(t,.0),{x:S.x[0]-d,y:f0-16,s:.565,
   uaL:-36+b*40+j*44-look*8-n*8,uaR:44-b*52-j*48+look*6+n*8,faL:-14+b*30,faR:10-b*34,py:-b*34-j*44+n*30+look*-6,px:joy*8*wave(t,.72),ch:j*5+look*4-n*5,hd:look*7-n*8+j*4,nod:-look*24+n*24,yaw:look*6},g>0?add(sneak(t,d,270,90,0),{uaL:14*wave(d/270,1),uaR:-14*wave(d/270,1),ch:3}):{});{const rec=r01(t,1.56,1.72)*(1-r01(t,2.5,3.1)),drop=pop(t,2.86,.35)*(1-r01(t,3.9,4.25));Object.assign(q,add(q,{px:-rec*6-drop*4,py:-drop*34,ch:rec*7+drop*5,uaL:drop*52+rec*16,uaR:-drop*58-rec*20,faL:drop*22,faR:-drop*24,fR:[rec*46+drop*30,-bump(t,1.56,.22)*70-bump(t,2.86,.2)*50,0]}))}L.push(['h',q,t>1.56&&t<2.02||t>2.86&&t<3.95?'horror':blink(t,0)?'calm_shut':'calm'])}
 {const j=jolt(.05),[g,d]=walk(5.75,2000),n=nods(t,[4.40,4.74]),joy=snap(.05),back=r01(t,4.98,5.12)*(1-r01(t,5.62,5.76)),tl=bump(t,.28,.42)+bump(t,.80,.42),q=add(idle(t,.7),{x:S.x[1]-d,y:f0+20,s:.61,turn:Math.max(joy,back),fL:[-8,150,-6],
   uaL:-6+joy*(8+10*wave(t,1.7))+j*22-n*8,uaR:8-joy*tl*22-j*22+n*8-back*14*Math.abs(wave(t,2)),faR:-joy*tl*22-back*18,ch:3+joy*tl*4+j*4+look*3-n*4,hd:-joy*tl*7+look*7-n*8-back*6*Math.abs(wave(t,2)),nod:-look*24+n*22+back*12,py:-j*46+n*24+joy*tl*16},g>0?add(sneak(t,d,290,78,.5),{uaL:12*wave(d/290,1,.5),uaR:-12*wave(d/290,1,.5)}):{});if(g>0)q.fL=[q.fL[0],q.fL[1],q.fL[2]];{const drop=pop(t,2.92,.32)*(1-r01(t,3.98,4.3)),up=r01(t,1.6,1.75)*(1-r01(t,2.5,2.9));Object.assign(q,add(q,{py:up*-40+drop*62,ch:-drop*6+up*4,uaL:-drop*18+up*14,uaR:drop*10-up*22,fL:[-up*60*0,-up*70+0*drop,0]}))}L.push(['p',q,t>1.60&&t<1.95||t>2.92&&t<3.82?'horror':t>5.02&&t<6.9?'shh':blink(t,.7)?'calm_shut':'calm'])}
 // Mueller thanks heaven on his knees from the first frame, agrees far too hard, and leaves without getting up
 {const j=jolt(.10),g=r01(t,6.0,8.7),hop=Math.abs(Math.sin(g*Math.PI*6)),n=nods(t,[4.46,4.80,5.12,5.40,5.66]),joy=snap(.1),q=add(idle(t,1.6),{x:S.x[2]-g*2100,y:f0+72-hop*34,s:.60,turn:joy*0,
   ch:joy*5*wave(t,1.05)+j*7+look*3-n*8+(g>0?-6+8*wave(g,6):0),hd:joy*4*wave(t,1.05,.1)+j*6+look*4-n*7,nod:-look*14+n*20+j*-14,sq:j*.08-n*.05+(g>0?.05*(hop-.5):0),yaw:look*-4});L.push(['k',q,t<1.5?(t>.25&&t<1.2?'calm_shut':'calm'):t>4.40?'fake':blink(t,1.6)?'calm_shut':'calm'])}
 return L}
function hero(t){const S=SET,d=S.door,cx=d[0]+d[2]/2;if(t<11.70)return null;
 if(t<14.92){const a=(t-11.70)/.34,jump=a<1?a:1,land=bump(t,12.04,.24),x=mix(cx+30,cx-70,out(jump)),y=mix(d[1]+d[3]-6,S.floor+4,out(jump))-Math.sin(Math.PI*cl(a))*150,s=mix(.52,.66,out(jump));
  const sad=r01(t,13.0,13.45),sh=r01(t,14.28,14.46)*(1-r01(t,14.66,14.86)),up=pop(t,11.75,.5),crouch=r01(t,14.74,14.90);
  const flap=t<13?wave(t,2.6)*8*(1-r01(t,12.7,13)):0;
  return['w',add(idle(t,.4,.7),{x,y,s,uaL:mix(-30,10,up)-sad*84+flap+sh*34,faL:sad*-8+sh*42+flap*.6,uaR:mix(30,-10,up)+sad*88-flap-sh*34,faR:sad*10-sh*42-flap*.6,py:land*70+sad*12-sh*26+crouch*60,ch:-land*4+sad*2+sh*-2,hd:sad*4-sh*8+key(t,[13.2,0],[13.45,-4],[13.75,-4],[13.95,5],[14.2,0]),nod:sad*12-land*18,yaw:key(t,[12,0],[13.15,0],[13.4,-34],[13.72,-34],[13.95,38],[14.2,38],[14.4,0])}),t<13.02?'grin':t<14.40?(t>14.12&&t<14.24?'calm_shut':'dead'):'grin']}
 const u=t-14.92,v=S.v,x=cx-70-(u<.25?u*u*2*v:.125*v+(u-.25)*v)+(u>.95?90*(u-.95)**2:0),D1=.70;if(x<S.exit)return null;
 if(u<D1){const st=.34,k=(u/st)%1,h=Math.sin(Math.PI*k),c=Math.cos(2*Math.PI*k),dr=r01(u,D1-.14,D1);return['r',{x,y:S.floor+4-h*88*(1-dr)+dr*30,s:.70,fk:1,thL:-14+26*h,shL:-24*h+6,ftL:-8*h,thR:16-20*h,shR:26*h-10,uaL:20*c,uaR:-24*c,ch:-3+4*c+dr*8,hd:3-4*c,nod:8*c,yaw:key(u,[0,0],[.5,8]),sq:.05*(h-.5)-dr*.12,py:dr*70},'grin']}
 const e=pop(u,D1,.42);return['s',{x:x+20,y:S.floor+34,s:.70,ch:mix(-12,2,e)+2.5*wave(t,2.1),hd:mix(10,0,e)+3*wave(t,1.05),uaL:mix(-24,4,e)+7*wave(t,2.1),faL:10*wave(t,2.1,.2),uaR:mix(16,2,e)-5*wave(t,2.1),faR:-10*wave(t,2.1,.2),nod:6*wave(t,2.1),yaw:key(u,[.7,0],[1.2,12],[1.8,-4]),sq:mix(-.14,0,e)+.012*wave(t,8)},(u>1.25&&u<1.36)?'calm_shut':'calm']}
function cam(t){const S=SET,wob=[3*wave(t,.13),3*wave(t,.17,.3)];const q=n=>key(t,[0,S.cA[n]],[5.7,S.cA[n]],[7.45,S.cD[n]],[11.62,S.cD[n]],[12.1,S.cE[n]],[14.9,S.cE[n]],[16.7,S.cA[n]]);
 // one place, one move to the door, one move back. The frame only leans in while somebody has the word
 const z=q(2)*(1+.05*r01(t,1.4,1.62)+.035*r01(t,2.4,3.9)-.085*r01(t,4.3,5.6)+.09*r01(t,7.4,11.2)*(t<11.62?1:1-r01(t,11.62,11.9))+.09*r01(t,12.9,14.2)*(1-r01(t,14.4,14.9))+.05*r01(t,16.7,18.1));
 const kick=bump(t,1.52,.16)*9+bump(t,11.72,.18)*15;return{x:q(0)+wob[0]+kick*wave(t,17),y:q(1)+wob[1]+kick*wave(t,14,.2)-30*r01(t,2.4,3.9)*(1-r01(t,4.3,5.6)),z}}
function draw(t){const S=SET,d=S.door;CAM=cam(t);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.clearColor(.02,.02,.03,1);gl.clear(gl.COLOR_BUFFER_BIT);
 const dark=t>=8.86?1:0,open=t<11.68?0:pop(t,11.68,.5),scr=(x,y)=>[(x-CAM.x)*CAM.z+W/2,(y-CAM.y)*CAM.z+H/2];const fl=dark?1:1+.012*wave(t,7.3)*wave(t,1.1),dcx=d[0]+d[2]/2,dcy=d[1]+d[3]*.55;
 const lit=scr(dcx,dcy+150);const spill=dark?open:0;
 LIT={mul:dark?[.17,.21,.36]:[fl,fl,fl],lite:[lit[0],lit[1],900*CAM.z,spill],liteC:[1.0,.84,.58]};
 const near=1-cl((CAM.x-1100)/900);quad(T.bg,0,0,S.w,S.h,{lod:.25+1.0*near,lit:dark?{}:{mul:LIT.mul.map((v,i)=>v*mix(.94,[.74,.73,.76][i],near))}});
 // inside of the toilet: its own lamp
 if(open>0){const on={lit:{mul:[1.08,1.04,.96],lite:[0,0,1,0]}};quad(T.in,d[0],d[1],d[2],d[3],{...on,s:d[2]/400})}
 const he=hero(t);const inside=he&&t<11.86;
 const PN=[.09,.045,.91,.57];                                       // frosted glass in the door: his shadow dances on it
 const leaf=()=>{const a=open*1.22,w=d[2]*Math.cos(a),k=d[2]*Math.sin(a)*.34;const q=[d[0]+d[2]-w,d[1]-k*1.1,d[0]+d[2],d[1],d[0]+d[2],d[1]+d[3],d[0]+d[2]-w,d[1]+d[3]+k*.75],sh=dark&&open>.3?{mul:[.13,.16,.27]}:{},at=(a,b)=>[(q[0]*(1-a)+q[2]*a)*(1-b)+(q[6]*(1-a)+q[4]*a)*b,(q[1]*(1-a)+q[3]*a)*(1-b)+(q[7]*(1-a)+q[5]*a)*b];quad4(T.leaf,q,{s:d[2]/S.lw,lit:sh});
  const g=1+.03*wave(t,3.1);quad4(T.pane,[...at(PN[0],PN[1]),...at(PN[2],PN[1]),...at(PN[2],PN[3]),...at(PN[0],PN[3])],{s:.7,lit:open>.3?{mul:[.45,.42,.4]}:dark?{mul:[g,g,g]}:{mul:[.86,.88,.9]}});
  if(open<.05){const a=scr(d[0]+d[2]*PN[0]+13,d[1]+d[3]*PN[1]+13),b=scr(d[0]+d[2]*PN[2]-13,d[1]+d[3]*PN[3]-13);gl.enable(gl.SCISSOR_TEST);gl.scissor(Math.round(a[0]),Math.round(H-b[1]),Math.max(0,Math.round(b[0]-a[0])),Math.max(0,Math.round(b[1]-a[1])));
   const bt=1/(60/138*2),busy=r01(t,10.45,10.6),v=wave(t,bt),v2=wave(t,bt/2);F.w.pose(add(idle(t,.4),{x:dcx+22+18*v2*(1-busy)-busy*30,y:d[1]+872-26*Math.abs(v)+busy*(26+8*wave(t,9)),s:.505,uaL:-7+18*v-busy*56,uaR:6-18*wave(t,bt,.12)+busy*6,faL:14*wave(t,bt,.2),faR:-14*wave(t,bt,.3),hd:4*v2,ch:4*v2-busy*7}));
   for(const k of[3.6,1.9]){const o={tint:[...(dark?[.23,.145,.085]:[.36,.27,.17]),1],lod:k};mesh(F.w.body,F.w.pos,F.w.m.uv,F.w.m.ix,o);mesh(F.w.face.calm,F.w.hpos,F.w.m.uv,F.w.m.ix,o)}
   quad4(T.frost,[...at(PN[0],PN[1]),...at(PN[2],PN[1]),...at(PN[2],PN[3]),...at(PN[0],PN[3])],{s:.7,a:.3});gl.disable(gl.SCISSOR_TEST)}};

 const dh=()=>{if(!he)return;const[n,q,f]=he;F[n].pose(q);F[n].shadow(S.floor+4,.17,dark?-.5:.3,dark?.5:.36);F[n].draw(f,{lit:{mul:t>15.6?[.78,.74,.78]:[.44,.42,.46],liteC:[.95,.80,.58]}})};
 if(open>0&&inside)dh();if(t>5.5)leaf();
 const lw=t>=1.42&&t<4.12;let hand=null;if(lw){F.l.pose(LOW0(t));const m=F.l.M[F.l.B.findIndex(b=>b.n==='faL')],h=F.l.J.aL[2];hand=F.l.map([m[0]*h[0]+m[2]*h[1]+m[4]+18,m[1]*h[0]+m[3]*h[1]+m[5]+40].map((v,i)=>v))}
 if(t>=SET.grab&&t<SET.grab+.17&&he){F.s.pose(he[1]);const m=F.s.M[F.s.B.findIndex(b=>b.n==='faL')],h=F.s.J.aL[2];hand=F.s.map([m[0]*h[0]+m[2]*h[1]+m[4]+20,m[1]*h[0]+m[3]*h[1]+m[5]])}
 const end=board(t,hand);const held=t>=2.42&&t<3.02;const ring=()=>quad(T.ring,end[0]-30,end[1]-8,60,60,{s:1,lit:dark?{mul:[.5,.5,.6]}:{}});if(!held)ring();
 const L=actors(t);if(!(t>=2.42&&t<3.04)&&t<5)L.sort((a,b)=>(b[0][0]==='l')-(a[0][0]==='l'));for(const[n,q]of L){F[n].pose(q);F[n].shadow(q.y,.17,.3,dark?0:.36)}
 for(const[n,q,f]of L){F[n].pose(q);F[n].draw(f);if(held&&n==='l')ring()}
 if(!inside)dh();gl.finish();return{dark,open,scr}}
const NOTES=[];
function over(c,t,i){const S=SET,d=S.door,[dx,dy]=i.scr(d[0]+d[2]/2,d[1]+d[3]*S.signY),z=CAM.z;
 // the lock sign, on the leaf
 if(i.open<.25){const g=t>=11.36;const w=d[2]*.62*z,h=78*z;c.save();c.translate(dx,dy);c.fillStyle='#17181c';c.beginPath();c.roundRect(-w/2-9*z,-h/2-9*z,w+18*z,h+18*z,16*z);c.fill();c.fillStyle=g?'#1e9a4b':'#cf2230';if(i.dark)c.globalAlpha=1;c.beginPath();c.roundRect(-w/2,-h/2,w,h,10*z);c.fill();c.fillStyle='#fff';c.font=`${62*z}px Bangers`;c.textAlign='center';c.textBaseline='middle';c.fillText(g?'VACANT':'OCCUPIED',0,4*z);c.restore();
  // light round the shut door when the room is dark
  if(i.dark){const[x0,y0]=i.scr(d[0],d[1]),[x1,y1]=i.scr(d[0]+d[2],d[1]+d[3]);c.save();c.globalCompositeOperation='screen';for(const[b,a]of[[70,.35],[22,.6],[5,1]]){c.strokeStyle=`rgba(255,214,140,${a})`;c.lineWidth=b*.14*z+2;c.filter=b>6?`blur(${b*.4*z}px)`:'none';c.strokeRect(x0,y0,x1-x0,y1-y0)}c.filter='blur(26px)';c.fillStyle='rgba(255,205,120,.55)';c.beginPath();c.moveTo(x0,y1);c.lineTo(x1,y1);c.lineTo(x1+90*z,y1+150*z);c.lineTo(x0-90*z,y1+150*z);c.fill();c.globalCompositeOperation='multiply';c.filter=`blur(${7*z}px)`;c.fillStyle='rgba(20,14,20,.95)';for(const[k,p]of[[.36,0],[.64,.5]]){const tp=t<10.5?Math.max(0,wave(t,1.15,p)):.5+.5*wave(t,5,p),X=mix(x0,x1,k)+tp*14*z*(k<.5?-1:1),Y=y1+8*z;c.beginPath();c.moveTo(X-34*z,Y);c.lineTo(X+34*z,Y);c.lineTo(X+(50+(k-.5)*160)*z,Y+(128-tp*46)*z);c.lineTo(X+(-50+(k-.5)*160)*z,Y+(128-tp*46)*z);c.fill()}c.restore()}}
 // the tune climbs out over the door
 const dcxN=d[0]+d[2]/2;const nt=(x,y,a,s,k)=>{c.save();c.translate(x,y);c.rotate(.18*Math.sin(k*2+t*3));c.scale(s,s);c.globalAlpha=a;c.font='120px Bangers';c.strokeStyle='#17130a';c.lineWidth=16;c.lineJoin='round';const g=()=>{c.beginPath();c.ellipse(-22,34,24,17,-.35,0,7);c.moveTo(0,30);c.lineTo(0,-50);c.quadraticCurveTo(34,-34,30,2)};g();c.stroke();c.fillStyle='#ffd83a';c.beginPath();c.ellipse(-22,34,24,17,-.35,0,7);c.fill();c.strokeStyle='#ffd83a';c.lineWidth=8;c.beginPath();c.moveTo(-2,30);c.lineTo(-2,-50);c.quadraticCurveTo(34,-34,28,2);c.stroke();c.restore()};
 for(const[a,k]of S.notes){const u=(t-a)/1.6;if(u<0||u>1)continue;let ox,oy;if(a<11){ox=dcxN+(k%2?-1:1)*(d[2]*.5+70+120*u);oy=d[1]+210}else{const h=hero(a);if(!h)continue;ox=h[1].x-150;oy=h[1].y-900}const[x,y]=i.scr(ox+60*Math.sin(u*5+k),oy-330*u);nt(x,y,cl(u*8)*cl((1-u)*3),.9*z,k)}
}
function shot(f){const c=O(),t0=f/FPS,K=window.FASTK||5;let i;for(let k=0;k<K;k++){i=draw(t0+(k-(K-1)/2)*.5/FPS/K);c.globalAlpha=1/(k+1);c.globalCompositeOperation='source-over';c.drawImage(document.getElementById('c'),0,0)}
 CAM=cam(t0);c.globalAlpha=1;over(c,t0,i);
 // corners a little darker, and the two small signs
 const g=c.createRadialGradient(540,900,620,540,960,1250);g.addColorStop(0,'rgba(5,6,14,0)');g.addColorStop(1,'rgba(5,6,14,.55)');c.fillStyle=g;c.fillRect(0,0,1080,1920);
 c.textAlign='center';c.textBaseline='middle';const chip=(s,x,y,z,bg,col)=>{c.font=`${z}px Bangers`;const w=c.measureText(s).width+44;c.fillStyle=bg;c.beginPath();c.roundRect(x-w/2,y-z*.68,w,z*1.36,12);c.fill();c.fillStyle=col;c.fillText(s,x,y+3)};
 chip('BRA 0 - 5 GER   HALF-TIME',540,184,52,'rgba(12,12,16,.86)','#fff');chip('LEGEND SAYS',540,106,42,'#ffd83a','#17130a');
 c.font='26px sans-serif';c.textAlign='left';c.fillStyle='rgba(255,255,255,.7)';c.fillText('Cartoon parody',28,1880);
 return document.getElementById('o').toDataURL('image/jpeg',.95)}
