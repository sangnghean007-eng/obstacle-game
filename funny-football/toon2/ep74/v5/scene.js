// Scene 3 of Ep74 (script v5): half-time, one take, 17.6 s. Everything is counted from the scene's own clock.
const LEN=18.1, FPS=30;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,u)=>a+(b-a)*u,sm=u=>{u=cl(u);return u*u*(3-2*u)},r01=(t,a,b)=>sm((t-a)/(b-a)),out=u=>1-(1-cl(u))**3;
const pop=(t,a,d=.45,k=1.35)=>{const u=(t-a)/d;return u<=0?0:u>=1?1:1-Math.exp(-6*u)*Math.cos(u*9)*(1)};          // past the mark and back
const bump=(t,a,d)=>{const u=(t-a)/d;return u<=0||u>=1?0:Math.sin(Math.PI*u)};
const key=(t,...k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return mix(k[i-1][1],k[i][1],sm((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]};
const wave=(t,f,p=0)=>Math.sin(2*Math.PI*(f*t+p));
let F={},T={},SET;const O=()=>document.getElementById('o').getContext('2d');
async function boot(){await document.fonts.load('80px Bangers');await document.fonts.load('80px Hand');SET=window.SETJ;init(document.getElementById('c'));
 for(const[n,f]of[['p',['calm','calm_shut']],['h',['calm','calm_shut']],['m',['calm','calm_shut','fake']],['w',['calm','calm_shut','grin','dead']],['r',['calm','grin']],['l',['calm','no']],['lx',['calm','calm_shut']]])F[n]=await Fig.load(n,FIG[n],f);
 T.bg=tex(await img(SET.bg));T.leaf=tex(await img(SET.leaf));T.in=tex(await img(SET.inside));T.board=document.createElement('canvas');T.board.width=900;T.board.height=SET.boardH||620;T.bt=null}
// ---- the board: three words go up as they are said
function board(t){const c=T.board.getContext('2d'),w=900,h=T.board.height;c.clearRect(0,0,w,h);const rr=(x,y,a,b,r,f)=>{c.fillStyle=f;c.beginPath();c.roundRect(x,y,a,b,r);c.fill()};rr(0,0,w,h-14,18,'#14161c');rr(6,6,w-12,h-26,14,'#a9b0ba');rr(18,18,w-36,h-52,6,'#14161c');{const q=c.createLinearGradient(0,0,w,h);q.addColorStop(0,'#ffffff');q.addColorStop(.55,'#f1f3f4');q.addColorStop(1,'#dfe4e8');rr(22,22,w-44,h-60,4,q);c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.moveTo(120,22);c.lineTo(250,22);c.lineTo(130,h-38);c.lineTo(22,h-38);c.lineTo(22,h*.55);c.fill()}rr(250,h-32,400,26,8,'#14161c');rr(254,h-28,392,16,6,'#8a919c');rr(300,h-44,74,14,5,'#c4182a');rr(392,h-44,74,14,5,'#1c2030');c.textAlign='center';c.textBaseline='middle';
 const L=[["DON'T",2.45,.24,140,'#1c2030'],['HUMILIATE',2.72,.42,140,'#1c2030'],['BRAZIL',3.38,.40,185,'#c4182a']];let y=[.17,.415,.70];
 L.forEach(([s,a,d,z,col],i)=>{const u=cl((t-a)/d);if(!u)return;c.font=`${z}px Bangers`;const tw=c.measureText(s).width;c.save();c.beginPath();c.rect(w/2-tw/2-20,0,(tw+40)*u,h);c.clip();c.fillStyle=col;c.fillText(s,w/2,y[i]*h);c.restore()});
 if(t>3.75){const u=cl((t-3.78)/.22);c.strokeStyle='#c4182a';c.lineWidth=13;c.lineCap='round';c.beginPath();c.moveTo(200,h*.875);c.quadraticCurveTo(450,h*.85,200+500*u,h*.87);c.stroke()}
 if(T.bt)gl.deleteTexture(T.bt);T.bt=tex(T.board)}
// ---- acting. Every figure breathes, blinks, and leads each move with the head
const blink=(t,s,every=2.7)=>{const k=(t+s)%every;return k<.13};
const idle=(t,s,a=1)=>({py:4*a*wave(t,.42,s),px:5*a*wave(t,.21,s*1.7),ch:.9*a*wave(t,.42,s+.1),hd:1.3*a*wave(t,.31,s*2.3),yaw:5*a*wave(t,.17,s*3.1),uaL:2*a*wave(t,.42,s+.2),uaR:-2*a*wave(t,.42,s+.25)});
const add=(...l)=>{const o={};for(const q of l)for(const k in q)o[k]=typeof q[k]==='number'?(o[k]||0)+q[k]:q[k];return o};
const nods=(t,l)=>{let n=0;for(const a of l)n+=bump(t,a,.30)-.25*bump(t,a-.10,.12);return n};
// steps for a sneaking walk to the left: one foot lifts and passes, the other holds the ground. d = distance walked
function sneak(t,d,len,lift,ph=0){const u=d/len+ph,k=((u%1)+1)%1,o={};for(const[s,q]of[['L',0],['R',.5]]){const v=(k+q)%1;let x,y=0;if(v<.5)x=mix(-.5,.5,v/.5);else{const w=(v-.5)/.5;x=mix(.5,-.5,sm(w));y=-Math.sin(Math.PI*w)*lift}o['f'+s]=[x*len,y,y*.12]}o.py=-14*Math.abs(Math.sin(2*Math.PI*u))+18;return o}
function actors(t,late){const S=SET,L=[];const f0=S.floor;
 // Löw: arms folded, then the big moment
 if(t<8.6){const go=r01(t,5.75,8.4),x=S.lowX-go*1500;const shout=t>=1.42&&t<4.15;
  if(!shout){const a=t<1.42?r01(t,1.12,1.4):0;const nod=nods(t,[4.42,4.78,5.14])*7;const w=go>0?sneak(t,go*1500,230,60):{};L.push(['lx',add(idle(t,.3),{x,y:f0-24,s:S.sL,flip:t<5.6?1:0,ch:-a*5+(go>0?5:0),hd:-a*7-nod*.6,nod:nod*2,py:a*26,yaw:key(t,[0,0],[.35,16],[1.0,-6],[1.3,0])},w),blink(t,.9)?'calm_shut':'calm'])}
  else{const u=pop(t,1.46,.55),dn=r01(t,3.92,4.15);const beat=[1.62,2.45,2.78,3.40,3.62];let mouth=0;for(const[a,b]of[[1.60,1.98],[2.45,2.66],[2.78,2.92],[2.98,3.12],[3.18,3.3],[3.40,3.58],[3.66,3.86]])if(t>=a&&t<b)mouth=1;const hit=beat.reduce((s,a)=>s+bump(t,a,.26),0);
   L.push(['l',add(idle(t,.3,.6),{x,y:f0-24,s:S.sL,flip:1,uaL:mix(-62,mix(6,-20,r01(t,2.3,2.45)),u)-hit*16-dn*45,faL:mix(-35,0,u)-hit*10,uaR:mix(62,mix(-4,22,r01(t,2.3,2.45)),u)+hit*13+dn*45,faR:mix(35,0,u)+hit*8,ch:-hit*3.5+mix(5,-2,u),hd:-hit*6,nod:hit*10,py:mix(38,0,u)+hit*22,yaw:key(t,[1.5,10],[2.2,-8],[3.2,14],[4,0])}),mouth?'no':'calm'])}}
 // the players: proud, startled, listening, nodding as one; Müller nods once too often
 const N=[4.42,4.78,5.14],jolt=t=>bump(t,1.50,.30);
 const crew=[['h',S.x[0],-16,.565,.0,0],['p',S.x[1],20,.635,.7,.03],['m',S.x[2],-6,.59,1.6,.06]];
 for(const[n,x0,dy,s,sd,lag]of crew){const go=r01(t,5.55+lag*4,8.35+lag*4),dist=1900*go;if(t>8.9)continue;const x=x0-dist,nd=nods(t-lag,N)+(n==='m'?1.0*bump(t,5.62,.24)+1.0*bump(t,5.88,.24):0);const j=jolt(t-lag);
  let q=add(idle(t,sd),{x,y:f0+dy,s,hd:-nd*7-j*-5,nod:nd*20-j*10,ch:-nd*2.2+j*4,py:nd*14-j*36,yaw:key(t,[0,0],[.5,n==='p'?18:-12],[1.0,0],[1.5,0],[2.4,n==='h'?14:6],[4.0,0])});
  const proud=t<1.45?1:0;
  if(n==='h'){const arms=key(t,[0,44],[1.4,44],[1.6,20],[2.3,40],[5.4,40],[5.9,14]);q=add(q,{uaL:-arms+j*20+6*proud*wave(t,1.1),uaR:arms-j*20-6*proud*wave(t,1.1),faL:key(t,[2,0],[2.6,-10],[5.6,0]),faR:key(t,[2,0],[2.6,10],[5.6,0])})}
  if(n==='p'){const foot=key(t,[0,0],[.5,150],[1.45,150],[1.55,40],[1.85,160],[5.5,160]);q=add(q,{uaL:-j*24+6*wave(t,.42,.3),uaR:j*22,ch:3});if(!go)q=add(q,{fL:[-10,foot,-6]})}
  if(n==='m')q=add(q,{uaL:j*30+key(t,[0,-14],[1.4,-14],[2.4,-20],[4.2,-20]),uaR:-j*30-key(t,[0,-14],[1.4,-14],[2.4,-20],[4.2,-20]),py:key(t,[0,-14],[1.4,-14],[2,10])});
  if(go>0){const st=sneak(t,dist,n==='p'?300:250,n==='p'?70:85,sd);if(n==='p')st.fL=[st.fL[0]+60,st.fL[1]+150,st.fL[2]];q=add(q,st,{uaL:14*wave(dist/250,1,sd),uaR:-14*wave(dist/250,1,sd),ch:2})}
  L.push([n,q,n==='m'?(t>4.95?'fake':blink(t,sd)?'calm_shut':'calm'):blink(t,sd)?'calm_shut':'calm'])}
 return L}
function hero(t){const S=SET,d=S.door,cx=d[0]+d[2]/2;if(t<11.70)return null;
 if(t<14.92){const a=(t-11.70)/.34,jump=a<1?a:1,land=bump(t,12.04,.24),x=mix(cx+30,cx-70,out(jump)),y=mix(d[1]+d[3]-6,S.floor+4,out(jump))-Math.sin(Math.PI*cl(a))*150,s=mix(.52,.66,out(jump));
  const sad=r01(t,13.0,13.45),sh=r01(t,14.28,14.46)*(1-r01(t,14.66,14.86)),up=pop(t,11.75,.5),crouch=r01(t,14.74,14.90);
  const flap=t<13?wave(t,2.6)*8*(1-r01(t,12.7,13)):0;
  return['w',add(idle(t,.4,.7),{x,y,s,uaL:mix(-30,10,up)-sad*84+flap+sh*34,faL:sad*-8+sh*42+flap*.6,uaR:mix(30,-10,up)+sad*88-flap-sh*34,faR:sad*10-sh*42-flap*.6,py:land*70+sad*12-sh*26+crouch*60,ch:-land*4+sad*2+sh*-2,hd:sad*4-sh*8+key(t,[13.2,0],[13.45,-4],[13.75,-4],[13.95,5],[14.2,0]),nod:sad*12-land*18,yaw:key(t,[12,0],[13.15,0],[13.4,-34],[13.72,-34],[13.95,38],[14.2,38],[14.4,0])}),t<13.02?'grin':t<14.40?(t>14.12&&t<14.24?'calm_shut':'dead'):'grin']}
 const u=t-14.92,x=cx-70-(u<.25?u*u*2*S.v:.125*S.v+(u-.25)*S.v),st=.36,k=(u/st)%1,h=Math.sin(Math.PI*k),c=Math.cos(2*Math.PI*k);if(x<S.exit)return null;
 return['r',{x,y:S.floor+4-h*88,s:.70,fk:1,thL:-14+26*h,shL:-24*h+6,ftL:-8*h,thR:16-20*h,shR:26*h-10,uaL:20*c,uaR:-24*c,ch:-3+4*c,hd:3-4*c,nod:8*c,yaw:key(t,[14.9,0],[15.6,8],[16.2,26],[16.7,10]),sq:.05*(h-.5),py:0},(u%1.4)<.9?'calm':'grin']}
function cam(t){const S=SET,wob=[3*wave(t,.13),3*wave(t,.17,.3)];const q=n=>key(t,[0,S.cA[n]],[5.7,S.cA[n]],[7.45,S.cD[n]],[11.62,S.cD[n]],[12.1,S.cE[n]],[14.9,S.cE[n]],[16.7,S.cA[n]]);
 // one place, one move to the door, one move back. The frame only leans in while somebody has the word
 const z=q(2)*(1+.05*r01(t,1.4,1.62)+.035*r01(t,2.4,3.9)-.085*r01(t,4.3,5.6)+.09*r01(t,7.4,11.2)*(t<11.62?1:1-r01(t,11.62,11.9))+.09*r01(t,12.9,14.2)*(1-r01(t,14.4,14.9))+.05*r01(t,16.7,18.1));
 const kick=bump(t,1.52,.16)*9+bump(t,11.72,.18)*15;return{x:q(0)+wob[0]+kick*wave(t,17),y:q(1)+wob[1]+kick*wave(t,14,.2)-30*r01(t,2.4,3.9)*(1-r01(t,4.3,5.6)),z}}
function draw(t){const S=SET,d=S.door;CAM=cam(t);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.clearColor(.02,.02,.03,1);gl.clear(gl.COLOR_BUFFER_BIT);
 const dark=t>=8.86?1:0,open=t<11.68?0:pop(t,11.68,.5),scr=(x,y)=>[(x-CAM.x)*CAM.z+W/2,(y-CAM.y)*CAM.z+H/2];const fl=dark?1:1+.012*wave(t,7.3)*wave(t,1.1),dcx=d[0]+d[2]/2,dcy=d[1]+d[3]*.55;
 const lit=scr(dcx,dcy+150);const spill=dark?open:0;
 LIT={mul:dark?[.17,.21,.36]:[fl,fl,fl],lite:[lit[0],lit[1],900*CAM.z,spill],liteC:[1.0,.84,.58]};
 quad(T.bg,0,0,S.w,S.h,{s:S.w/S.bw});
 // inside of the toilet: its own lamp
 if(open>0){const on={lit:{mul:[1.08,1.04,.96],lite:[0,0,1,0]}};quad(T.in,d[0],d[1],d[2],d[3],{...on,s:d[2]/400})}
 const he=hero(t);const inside=he&&t<11.86;
 const leaf=()=>{const a=open*1.22,w=d[2]*Math.cos(a),k=d[2]*Math.sin(a)*.34;quad4(T.leaf,[d[0]+d[2]-w,d[1]-k*1.1,d[0]+d[2],d[1],d[0]+d[2],d[1]+d[3],d[0]+d[2]-w,d[1]+d[3]+k*.75],{s:d[2]/S.lw,lit:dark&&open>.3?{mul:[.13,.16,.27]}:{}})};
 const dh=()=>{if(!he)return;const[n,q,f]=he;F[n].pose(q);F[n].shadow(S.floor+4,.17,dark?-.5:.3,dark?.5:.36);F[n].draw(f,{lit:{mul:mix(0,1,1)?[.44,.42,.46]:0,liteC:[.95,.80,.58]}})};
 if(open>0){if(inside)dh();leaf()}
 board(t);const b=S.board;quad4(T.bt,b,{s:.7,lit:dark?{mul:[.78,.80,.92]}:{}});
 const L=actors(t);for(const[n,q]of L){F[n].pose(q);F[n].shadow(q.y,.17,.3,dark?0:.36)}
 for(const[n,q,f]of L){F[n].pose(q);F[n].draw(f)}
 if(!inside)dh();gl.finish();return{dark,open,scr}}
const NOTES=[];
function over(c,t,i){const S=SET,d=S.door,[dx,dy]=i.scr(d[0]+d[2]/2,d[1]+d[3]*S.signY),z=CAM.z;
 // the lock sign, on the leaf
 if(i.open<.25){const g=t>=11.36;const w=d[2]*.62*z,h=78*z;c.save();c.translate(dx,dy);c.fillStyle='#17181c';c.beginPath();c.roundRect(-w/2-9*z,-h/2-9*z,w+18*z,h+18*z,16*z);c.fill();c.fillStyle=g?'#1e9a4b':'#cf2230';if(i.dark)c.globalAlpha=1;c.beginPath();c.roundRect(-w/2,-h/2,w,h,10*z);c.fill();c.fillStyle='#fff';c.font=`${62*z}px Bangers`;c.textAlign='center';c.textBaseline='middle';c.fillText(g?'VACANT':'OCCUPIED',0,4*z);c.restore();
  // light round the shut door when the room is dark
  if(i.dark){const[x0,y0]=i.scr(d[0],d[1]),[x1,y1]=i.scr(d[0]+d[2],d[1]+d[3]);c.save();c.globalCompositeOperation='screen';for(const[b,a]of[[70,.35],[22,.6],[5,1]]){c.strokeStyle=`rgba(255,214,140,${a})`;c.lineWidth=b*.14*z+2;c.filter=b>6?`blur(${b*.4*z}px)`:'none';c.strokeRect(x0,y0,x1-x0,y1-y0)}c.filter='blur(26px)';c.fillStyle='rgba(255,205,120,.55)';c.beginPath();c.moveTo(x0,y1);c.lineTo(x1,y1);c.lineTo(x1+90*z,y1+150*z);c.lineTo(x0-90*z,y1+150*z);c.fill();c.restore()}}
 // the tune climbs out over the door
 const nt=(x,y,a,s,k)=>{c.save();c.translate(x,y);c.rotate(.18*Math.sin(k*2+t*3));c.scale(s,s);c.globalAlpha=a;c.font='120px Bangers';c.strokeStyle='#17130a';c.lineWidth=16;c.lineJoin='round';const g=()=>{c.beginPath();c.ellipse(-22,34,24,17,-.35,0,7);c.moveTo(0,30);c.lineTo(0,-50);c.quadraticCurveTo(34,-34,30,2)};g();c.stroke();c.fillStyle='#ffd83a';c.beginPath();c.ellipse(-22,34,24,17,-.35,0,7);c.fill();c.strokeStyle='#ffd83a';c.lineWidth=8;c.beginPath();c.moveTo(-2,30);c.lineTo(-2,-50);c.quadraticCurveTo(34,-34,28,2);c.stroke();c.restore()};
 for(const[a,k]of S.notes){const u=(t-a)/1.6;if(u<0||u>1)continue;let ox,oy;if(a<11){ox=d[0]+d[2]*(.3+.4*((k*.37)%1));oy=d[1]-10}else{const h=hero(a);if(!h)continue;ox=h[1].x-150;oy=h[1].y-900}const[x,y]=i.scr(ox+60*Math.sin(u*5+k),oy-330*u);nt(x,y,cl(u*8)*cl((1-u)*3),.9*z,k)}
}
function shot(f){const c=O(),t0=f/FPS,K=window.FASTK||5;let i;for(let k=0;k<K;k++){i=draw(t0+(k-(K-1)/2)*.5/FPS/K);c.globalAlpha=1/(k+1);c.globalCompositeOperation='source-over';c.drawImage(document.getElementById('c'),0,0)}
 CAM=cam(t0);c.globalAlpha=1;over(c,t0,i);
 // corners a little darker, and the two small signs
 const g=c.createRadialGradient(540,900,620,540,960,1250);g.addColorStop(0,'rgba(5,6,14,0)');g.addColorStop(1,'rgba(5,6,14,.55)');c.fillStyle=g;c.fillRect(0,0,1080,1920);
 c.textAlign='center';c.textBaseline='middle';const chip=(s,x,y,z,bg,col)=>{c.font=`${z}px Bangers`;const w=c.measureText(s).width+44;c.fillStyle=bg;c.beginPath();c.roundRect(x-w/2,y-z*.68,w,z*1.36,12);c.fill();c.fillStyle=col;c.fillText(s,x,y+3)};
 chip('BRA 0 - 5 GER   HALF-TIME',540,205,54,'rgba(12,12,16,.86)','#fff');chip('LEGEND SAYS',540,122,44,'#ffd83a','#17130a');
 c.font='26px sans-serif';c.textAlign='left';c.fillStyle='rgba(255,255,255,.7)';c.fillText('Cartoon parody',28,1880);
 return document.getElementById('o').toDataURL('image/jpeg',.95)}
