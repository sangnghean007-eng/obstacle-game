// Rough animatic of "HE MISSED ALL OF IT" (Ep74, fan story). One room, one TV, one door. T = the clock shared with an.py
const LEN=57.8,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,u)=>a+(b-a)*u,sm=u=>{u=cl(u);return u*u*(3-2*u)},r=(t,a,b)=>sm((t-a)/(b-a)),bump=(t,a,d)=>{const u=(t-a)/d;return u<=0||u>=1?0:Math.sin(Math.PI*u)},pop=(t,a,d=.4)=>{const u=(t-a)/d;return u<=0?0:u>=1?1:1-Math.exp(-6*u)*Math.cos(9*u)},wv=(t,f,p=0)=>Math.sin(6.283*(f*t+p));
const G=[[3.0,'ban-01-muller',1.2,.9,"11'",0,1],[8.3,'ban-02-klose',1.39,.75,"23'",0,2],[10.6,'ban-03-kroos',.70,.6,"24'",0,3],[12.5,'ban-04-cuop-bong',.65,.6,"26'",0,4],[14.7,'ban-05-qua-tang',.57,.5,"29'",0,5],[33.0,'dai-04-ban-6',1.17,.55,"69'",0,6],[41.2,'dai-06-xa-ngang',5.03,0,"79'",0,7],[49.2,'ban-07-oscar',.95,.9,"90'",1,7]];
let I={};const img=u=>new Promise(k=>{const i=new Image;i.onload=()=>k(i);i.onerror=()=>k(null);i.src=u});
async function boot(){await document.fonts.load('50px B');await document.fonts.load('50px H');for(const n of['fan1','fan1c','fan2','fan2c','fan3','fan3c','fan4','fan4c','leaf_ok','in_ok'])I[n]=await img(n+'.png');for(const g of G){I[g[1]]=[];for(let i=1;i<100;i++){const m=await img(`tv/${g[1]}/${String(i).padStart(3,'0')}.jpg`);if(!m)break;I[g[1]].push(m)}}}
const TV=[50,330,640,504],DR=[760,360,265,760];
function tv(c,t){let g=null;for(const q of G)if(t>=q[0]-q[3]&&q[1]!=='dai-06-xa-ngang')g=q;if(t>=37.5&&t<48.3)g=G[6];let im,k;
 if(!g){g=G[0];k=.1+t*.0}else k=t-g[0]+g[2];if(g===G[4]&&t>16.2){const e=I[g[1]].length/15-.1;k=e-.35+.35*Math.sin((t-16.2)*2.2)}
 if(g===G[6]){k=t<39.3?1.9+(t-37.5)*.67:t<40.6?3.12:t<41.2?mix(4.4,5.03,(t-40.6)/.6):5.03+(t-41.2)}
 im=I[g[1]][Math.max(0,Math.min(I[g[1]].length-1,Math.floor(k*15)))];const[x,y,w,h]=TV;c.fillStyle='#0c0d10';c.beginPath();c.roundRect(x-22,y-22,w+44,h+44,20);c.fill();c.drawImage(im,x,y,w,h);
 let s=[0,0],m="1'";for(const q of G)if(t>=q[0]){s=[q[5],q[6]];m=q[4]}const run=(a,b,m0,m1)=>{if(t>=a&&t<b)m=Math.floor(mix(m0,m1,(t-a)/(b-a)))+"'"};run(0,3,1,11);run(4.6,8.3,12,23);run(25.2,33,46,69);run(35.3,41.2,70,79);run(43.2,49.2,80,90);if(t>=17&&t<25.2)m='HALF-TIME';
 c.fillStyle='rgba(8,9,14,.9)';c.fillRect(x+70,y+12,w-140,64);c.font='46px B';c.textAlign='center';c.textBaseline='middle';c.fillStyle='#fff';c.fillText(`BRA ${s[0]} - ${s[1]} GER   ${m}`,x+w/2,y+46);
 for(const q of G){const u=bump(t,q[0],.45);if(u){c.fillStyle=`rgba(255,255,255,${u*.5})`;c.fillRect(x,y,w,h)}}
 if(t>25.2&&t<32.9||t>17&&t<25.2){}}
function fig(c,n,x,y,w,o={}){const i=I[n];if(n==='fan4c')w*=.72;const h=w*i.height/i.width;c.save();c.translate(x,y);c.rotate((o.rot||0)*Math.PI/180);c.scale((o.flip?-1:1)*(1-(o.sq||0)*.5),1+(o.sq||0));if(o.dark)c.filter='brightness(0) blur(5px)';if(o.a!=null)c.globalAlpha=o.a;c.drawImage(i,-w/2,-h,w,h);c.restore();return h}
const goalBad=t=>G.reduce((s,g)=>g[5]?s:s+bump(t,g[0],.5),0);
function door(c,t){const[x,y,w,h]=DR;const inside=t>=7.4&&t<17||t>=47.8;c.fillStyle='#4b3a2c';c.fillRect(x-22,y-22,w+44,h+22);c.fillStyle='#14100c';c.fillRect(x-6,y-6,w+12,h+6);const op=t<6.3?0:t<7.3?r(t,6.3,6.6):t<7.4?1-r(t,7.25,7.4):t<17?0:t<20.5?pop(t,17,.35):t<21.2?1-r(t,20.6,21.2):t<46.7?0:t<47.6?r(t,46.7,46.9):t<47.8?1-r(t,47.65,47.8):0;
 c.drawImage(I.in_ok,x,y,w,h);if(t>7.0&&t<7.4||t>47.4&&t<47.8)fig(c,'fan1',x+w/2,y+h*.95,300);const lw=w*Math.max(.12,Math.cos(op*1.35)),lx=x+w-lw;c.drawImage(I.leaf_ok,lx,y,lw,h);
 if(op<.05){const px=x+w*.13,py=y+h*.06,pw=w*.74,ph=h*.5;c.fillStyle='#15171b';c.fillRect(px-7,py-7,pw+14,ph+14);c.fillStyle=inside?'#ffdf9c':'#7b8b86';c.fillRect(px,py,pw,ph);if(inside){c.save();c.beginPath();c.rect(px,py,pw,ph);c.clip();const joy=G.reduce((s,g)=>s+(t>g[0]+.35&&t<g[0]+1.9?1:0),0);fig(c,joy?'fan1':'fan1c',x+w/2+10+(joy?10*wv(t,2.4):0),y+h*.66-(joy?Math.abs(wv(t,2.4))*46:6*wv(t,.7)),250,{dark:1,rot:joy?7*wv(t,2.4):3*wv(t,.7)});c.restore()}
  const oc=inside;c.fillStyle='#15171b';c.fillRect(x+w*.12,y+h*.62,w*.76,62);c.fillStyle=oc?'#cf2230':'#1e9a4b';c.fillRect(x+w*.12+6,y+h*.62+6,w*.76-12,50);c.fillStyle='#fff';c.font='40px B';c.textAlign='center';c.textBaseline='middle';c.fillText(oc?'OCCUPIED':'VACANT',x+w/2,y+h*.62+33)}}
function gramps(c,t,front){ // x of the old man: sofa seat 905, door 890 behind the sofa
 if(t>=7.4&&t<17||t>=47.8)return;const walk=(a,b)=>r(t,a,b);let x=870,y=1600,n='fan1',o={},back=false;const j=goalBad(t);
 if(t<5.4){n=t<3?'fan1c':t<4.2?'fan1c':'fan1';o.rot=-4*j+2*wv(t,.4);y+=j*30+(t>4.2?-16*Math.abs(wv(t,1.6)):0)}
 else if(t<7.4){const u=walk(5.4,6.8);back=true;x=mix(870,890,u);y=mix(1600,1090,u)-26*Math.abs(wv(t,1.9))*(1-u);o.w=mix(400,330,u);o.flip=u>.3?1:0;if(t>6.95)return}
 else if(t<20.6){back=t<19.9;const u=pop(t,17,.45),d=walk(19.2,20.6);x=mix(880,870,d);y=mix(1200-u*40,1600,d);o.w=mix(360,400,d);const joy=t<18.9;if(joy){y-=Math.abs(wv(t,2.2))*60;o.rot=9*wv(t,1.1)}n=t<19?'fan1':'fan1c'}
 else if(t<31){const p=r(t,25.2,30.5);n='fan1c';o.rot=2*wv(t,.3)+p*3*wv(t,7);x+=p*9*wv(t,9);y+=p*14*wv(t,5.5)-(t>28.1&&t<29.2?20:0);o.sq=p*.03*wv(t,11);if(t<25.2&&t>23.9){y+=40*r(t,24,24.2)}}
 else if(t<33.0){back=true;const u=walk(31,32.5);x=mix(870,905,u);y=mix(1600,1190,u);o.w=mix(400,350,u);o.rot=5*wv(t,2);n='fan1c'}
 else if(t<36.6){back=t<35.6;const u=walk(35.0,36.2);x=mix(905,870,u);y=mix(1190,1600,u)-bump(t,33,.4)*90;o.w=mix(350,400,u);n='fan1';o.rot=-6*bump(t,33,.5)+3*wv(t,1.7)}
 else if(t<46.5){const p=t<41.3?r(t,37,41):0;n='fan1c';x+=p*13*wv(t,10);y+=p*18*wv(t,7)+(t>42.5?24:0);o.rot=p*4*wv(t,9)+(t>42.4?-5:0);o.sq=p*.05*wv(t,12)}
 else{const u=r(t,46.5,47.4);back=true;x=mix(870,900,u);y=mix(1600,1120,u)-40*Math.abs(wv(t,3));o.w=mix(400,320,u);n='fan1';o.rot=14*wv(t,3)}
 if(back!==!front)return;fig(c,n,x,y,o.w||400,o);
 if(t>36.6&&t<46.4){c.strokeStyle='#ffd83a';c.lineWidth=34;for(const q of[1440,1505]){c.strokeStyle='#17351f';c.lineWidth=44;c.beginPath();c.moveTo(680,q);c.quadraticCurveTo(870,q+34,1070,q);c.stroke();c.strokeStyle=q<1450?'#ffd83a':'#1f9a4b';c.lineWidth=32;c.stroke()}}
 if(t>26&&t<33||t>37&&t<41.3){c.fillStyle='#8fd0f2';for(let i=0;i<4;i++){const u=(t*1.1+i*.27)%1;c.beginPath();c.ellipse(x-120+i*85,y-440+u*190,8,13,0,0,7);c.fill()}}}
function family(c,t){const j=goalBad(t),win=t>49.2&&t<53,W=[['fan4',150,1590,340,.2],['fan2',400,1600,390,.5],['fan3',630,1640,310,.8]];
 for(const[n,x0,y0,w,p]of W){let x=x0,y=y0+4*wv(t,.4,p),o={rot:1.5*wv(t,.27,p)},k=n;const seen=G.filter(g=>!g[5]&&t>=g[0]).length;if(j){y-=j*50;o.rot+=j*(p>.6?8:-7)}if(t>7&&t<17&&seen>1){y+=(seen-1)*13;k=n+'c'}
  if(t>=17&&t<20.3){k=n+'c';y+=40}
  if(t>=20.3&&t<22.6&&n==='fan3'){y-=34+8*wv(t,3);o.flip=1}if(t>=22.6&&t<25&&n!=='fan3')o.flip=t>23.2?1:0;if(t>=23.8&&t<25&&n==='fan2'){y-=60;o.rot=5}
  if(t>=33.5&&t<36.6){o.flip=1;if(n==='fan2')y-=40+20*bump(t,35.8,.6)}
  if(t>41.5&&t<44){y-=r(t,41.7,41.95)*130;o.flip=t>42?1:0;k=n}
  if(t>=44&&t<46.3&&n==='fan3'){y-=60+14*Math.abs(wv(t,2));o.flip=t>45?1:0}
  if(t>=46.4&&t<48){x+=r(t,46.4,47)*110;y-=80*r(t,46.4,47)-24*Math.abs(wv(t,3,p));o.flip=1;k=n}
  if(win){y-=Math.abs(wv(t,1.7,p))*170;o.rot=10*wv(t,1.7,p*2);k=n}
  if(t>=53){k=n+'c';o.flip=1}
  fig(c,k,x,y,w,o)}}
function shot(f){const t=f/15,c=document.getElementById('c').getContext('2d');c.setTransform(1,0,0,1,0,0);
 // camera: stays wide; leans to the door, the old man or the TV only for a line
 let z=1,cx=540,cy=960;const to=(a,b,Z,X,Y,e=.35)=>{const u=r(t,a,a+e)*(1-r(t,b-e,b));z=mix(z,Z,u);cx=mix(cx,X,u);cy=mix(cy,Y,u)};
 to(4.2,5.6,1.35,760,1240);to(17.0,20.2,1.28,740,1000,.15);to(20.3,22.5,1.5,600,1340,.2);to(26.2,31,1.45,800,1340,3);to(32.4,35,1.4,790,830,.3);to(39.3,41.0,1.75,830,1400,.2);to(42.2,44,1.35,700,1350,.2);to(44.1,46.2,1.45,620,1350,.2);to(51.0,53,1.35,740,900);to(53.1,LEN+1,1.7,800,780,.8);
 const sh=goalBad(t)*9;c.fillStyle='#000';c.fillRect(0,0,1080,1920);c.translate(540+sh*wv(t,11),960+sh*wv(t,13));c.scale(z,z);c.translate(-cl(cx,540/z,1080-540/z),-cl(cy,960/z,1920-960/z));
 const g=c.createLinearGradient(0,0,0,1500);g.addColorStop(0,'#2f6f73');g.addColorStop(1,'#1f5054');c.fillStyle=g;c.fillRect(0,0,1080,1920);c.fillStyle='rgba(255,255,255,.05)';for(let i=0;i<1080;i+=90)c.fillRect(i,0,45,1500);c.fillStyle='#5b4130';c.fillRect(0,1120,1080,800);
 for(let i=0;i<9;i++){c.fillStyle=i%2?'#ffd83a':'#1f9a4b';c.beginPath();c.moveTo(i*124,120+18*Math.sin(i));c.lineTo(i*124+110,120+18*Math.sin(i+1));c.lineTo(i*124+55,215);c.fill()}
 tv(c,t);door(c,t);gramps(c,t,false);
 c.fillStyle='#14100c';c.beginPath();c.roundRect(-40,1170,1160,700,70);c.fill();c.fillStyle='#8c3b2e';c.beginPath();c.roundRect(-30,1180,1140,690,62);c.fill();c.fillStyle='rgba(0,0,0,.16)';for(const x of[270,540,800])c.fillRect(x,1185,8,400);
 family(c,t);gramps(c,t,true);
 // the blanket: the flag's colours over four laps
 const bl=t>41.6&&t<44?r(t,41.7,41.95)*26:0;c.fillStyle='#14100c';c.beginPath();c.moveTo(-20,1530-bl);c.quadraticCurveTo(540,1470-bl*2,1100,1530-bl);c.lineTo(1100,1960);c.lineTo(-20,1960);c.fill();c.fillStyle='#1f9a4b';c.beginPath();c.moveTo(-20,1542-bl);c.quadraticCurveTo(540,1482-bl*2,1100,1542-bl);c.lineTo(1100,1960);c.lineTo(-20,1960);c.fill();c.fillStyle='#ffd83a';c.beginPath();c.moveTo(540,1560);c.lineTo(900,1730);c.lineTo(540,1900);c.lineTo(180,1730);c.fill();c.fillStyle='#1c3f94';c.beginPath();c.arc(540,1730,100,0,7);c.fill();
 if(t>41.3&&t<46.4){c.fillStyle='rgba(255,226,90,.85)';c.beginPath();c.ellipse(870,1800,190*r(t,41.3,42.6),46*r(t,41.3,42.6),0,0,7);c.fill()}
 if(t>25.9&&t<28.1){c.save();c.translate(700,1240);c.rotate(-.9*r(t,25.9,26.4)*(1-r(t,27.6,28.1)));c.fillStyle='#e8772e';c.fillRect(-45,-110,90,190);c.fillStyle='#fff';c.font='38px B';c.textAlign='center';c.fillText('JUICE',0,-10);c.restore();if(t>26.4&&t<27.6){c.fillStyle='#ff9d3c';c.fillRect(592,1200,16,250)}}
 if(t>22.6&&t<25){const u=pop(t,22.6,.4);c.save();c.translate(380,1010);c.rotate(-.05);c.scale(u,u);c.fillStyle='#14100c';c.fillRect(-330,-150,660,300);c.fillStyle='#fffdf2';c.fillRect(-320,-140,640,280);c.textAlign='center';c.textBaseline='middle';c.fillStyle='#1c2030';c.font='92px H';c.fillText('GRANDPA PEES',0,-62);c.fillStyle='#c4182a';c.fillText('= THEY SCORE',0,52);c.restore()}
 if(t>49.2&&t<53)for(let i=0;i<70;i++){const u=t-49.2,x=(i*157)%1080,y=((i*97)%600)-300+u*(260+(i%7)*60);c.save();c.translate(x+20*wv(t,.8,i*.1),y+300);c.rotate(t*4+i);c.fillStyle=['#ffd83a','#1f9a4b','#fff','#3b6fd4'][i%4];c.fillRect(-10,-6,20,12);c.restore()}
 c.setTransform(1,0,0,1,0,0);const words=(s,y,z,col='#fff')=>{c.font=`${z}px B`;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.strokeStyle='#0c0d10';c.lineWidth=z*.2;c.strokeText(s,540,y);c.fillStyle=col;c.fillText(s,540,y)};
 const L=[[.15,2.2,'DO YOU REMEMBER THIS MATCH?','#ffd83a'],[4.3,6.6,"RELAX! IT'S ONLY ONE."],[8.95,10.1,'GOAL?! IS IT US?!'],[11.2,12.3,'ANOTHER ONE! YES!'],[13.1,14.5,'FOUR! COME ON BRAZIL!'],[15.2,16,'FIVE!!!'],[17.35,18.9,'FIVE! WE SCORED FIVE!'],[20.3,22.5,'YOU WERE GONE SIX MINUTES.'],[23.9,24.9,'SIT. DOWN.'],[28.2,29.2,"I'M FINE."],[33.75,35.2,'I ONLY TOUCHED THE DOOR!'],[35.8,36.7,'TIE HIM UP.'],[42.6,43.6,'...SORRY.'],[44.2,46.2,'WHAT IF HE GOES... FOR US?'],[46.4,47.7,'GO! GO! GO! GO!'],[51.2,52.6,'WHAT?! WHAT DID I MISS?!'],[53.4,55.2,'DO YOU REMEMBER THIS MATCH?','#ffd83a'],[55.6,57.6,'NO. I WAS IN THE TOILET.']];
 for(const[a,b,s,col]of L)if(t>=a&&t<b)words(s,t>33.7&&t<35.2?1570:t>51&&t<53?1800:t>53?125:1690,s.length>24?78:s.length>17?88:108,col);
 if(t>29.6&&t<32.4){words('REAL: 40 MINUTES, NO GOALS',250,72,'#ffd83a')}
 c.fillStyle='rgba(12,12,16,.75)';c.fillRect(20,20,250,48);c.fillStyle='#fff';c.font='24px DejaVu Sans,sans-serif';c.textAlign='left';c.fillText('BẢN PHÁC THÔ',40,46);return document.getElementById('c').toDataURL('image/jpeg',.88)}
