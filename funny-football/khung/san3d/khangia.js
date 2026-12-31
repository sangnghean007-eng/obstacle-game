// Khán giả nét phẳng Ep78, vẽ bằng code, đổi được cảm xúc. node khangia.js vui|lo|hut ra.png
// 1 m = 131 px (cùng tỉ lệ khan.png). Vẽ dải tầng dưới: 8192 x 990
const {chromium}=require('playwright');const [,,mood,out]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:4096,height:495},deviceScaleFactor:2});
await p.setContent('<body style="margin:0"><canvas id=c width=8192 height=990 style="width:4096px;height:495px;display:block"></canvas>');
await p.evaluate(mood=>{const c=document.getElementById('c').getContext('2d');let s=77;const R=()=>(s=(s*16807)%2147483647)/2147483647,pick=a=>a[Math.floor(R()*a.length)];
const INK='#1c181d';c.fillStyle='#1d1a20';c.fillRect(0,0,8192,990);c.lineJoin=c.lineCap='round';
const skin=[['#e9b891','#cf9670'],['#f0c6a2','#d8a47e'],['#dba67c','#bd8459'],['#8a5a3c','#6d432b'],['#b97e55','#99623d']];
const coat=[['#b3262b','#8b1a20'],['#b3262b','#8b1a20'],['#34363f','#24262e'],['#454852','#31343d'],['#2b3346','#1e2434'],['#5a4a44','#43362f'],['#7d1d22','#5e1317']];
function path(f,fill,lw){c.beginPath();f();c.fillStyle=fill;c.fill();if(lw){c.lineWidth=lw;c.strokeStyle=INK;c.stroke()}}
function fan(x,y,k){const S=pick(skin),C=pick(coat),r=17*k,lw=3.1*k,hat=R(),act=R();c.save();c.translate(x,y);
 const tilt=(R()-.5)*(mood=='hut'?.34:.18);
 // thân áo khoác
 path(()=>{c.moveTo(-33*k,95*k);c.quadraticCurveTo(-37*k,34*k,-22*k,27*k);c.quadraticCurveTo(0,18*k,22*k,27*k);c.quadraticCurveTo(37*k,34*k,33*k,95*k);c.closePath()},C[0],lw);
 path(()=>{c.moveTo(12*k,27*k);c.quadraticCurveTo(34*k,32*k,31*k,95*k);c.lineTo(18*k,95*k);c.closePath()},C[1]);
 c.beginPath();c.moveTo(0,34*k);c.lineTo(0,95*k);c.lineWidth=lw*.6;c.strokeStyle=INK;c.stroke();
 c.save();c.rotate(tilt);
 // cổ, tai, mặt
 path(()=>c.rect(-7*k,10*k,14*k,16*k),S[1],lw*.8);
 for(const q of[-1,1])path(()=>c.ellipse(q*16.5*k,1*k,4*k,5.5*k,0,0,7),S[0],lw*.8);
 path(()=>{c.moveTo(-16*k,-8*k);c.bezierCurveTo(-17*k,14*k,-9*k,22*k,0,22*k);c.bezierCurveTo(9*k,22*k,17*k,14*k,16*k,-8*k);c.bezierCurveTo(12*k,-24*k,-12*k,-24*k,-16*k,-8*k)},S[0],lw);
 path(()=>{c.moveTo(15*k,-6*k);c.bezierCurveTo(16*k,13*k,8*k,20*k,1*k,20.5*k);c.bezierCurveTo(8*k,14*k,10*k,4*k,9*k,-7*k);c.closePath()},S[1]);
 // tóc hoặc mũ
 if(hat<.42){const h=pick(['#b3262b','#24262e','#8b1a20','#3a3d47']);path(()=>{c.moveTo(-17.5*k,-6*k);c.bezierCurveTo(-18*k,-30*k,18*k,-30*k,17.5*k,-6*k);c.closePath()},h,lw);path(()=>c.roundRect(-19*k,-11*k,38*k,8*k,3*k),h=='#b3262b'?'#e8e2da':'#b3262b',lw*.8);if(R()<.5)path(()=>c.arc(0,-28*k,5.5*k,0,7),'#e8e2da',lw*.7)}
 else{const h=pick(['#2a211f','#4a3426','#6d4c30','#8d8a88','#b98a4c']);path(()=>{c.moveTo(-17*k,-1*k);c.bezierCurveTo(-21*k,-29*k,20*k,-31*k,17*k,-1*k);c.bezierCurveTo(14*k,-10*k,8*k,-13*k,-1*k,-12*k);c.bezierCurveTo(-9*k,-12*k,-14*k,-8*k,-17*k,-1*k)},h,lw)}
 // mắt, mày, mũi, miệng
 c.strokeStyle=INK;c.lineWidth=2.1*k;const gx=(R()-.5)*2*k;
 for(const q of[-1,1]){if(mood=='hut'&&act<.35){c.beginPath();c.moveTo(q*3.5*k,1*k);c.lineTo(q*9.5*k,2.5*k);c.stroke()}else{path(()=>c.ellipse(q*6.3*k,0,3.4*k,mood=='vui'?2.5*k:3.7*k,0,0,7),'#fff',1.4*k);path(()=>c.arc(q*6.3*k+gx,.4*k,1.6*k,0,7),INK)}
  c.beginPath();c.lineWidth=2.3*k;c.strokeStyle=INK;if(mood=='vui'){c.moveTo(q*3*k,-6*k);c.quadraticCurveTo(q*7*k,-9*k,q*11*k,-6*k)}else{c.moveTo(q*3*k,-8.5*k);c.lineTo(q*11*k,-5*k)}c.stroke()}
 c.beginPath();c.lineWidth=1.8*k;c.moveTo(-1*k,2*k);c.lineTo(2*k,7*k);c.lineTo(-1.5*k,7.5*k);c.stroke();
 if(mood=='vui'){path(()=>{c.moveTo(-8*k,10*k);c.quadraticCurveTo(0,12*k,8*k,10*k);c.quadraticCurveTo(6*k,19*k,0,19*k);c.quadraticCurveTo(-6*k,19*k,-8*k,10*k)},'#5a1618',1.7*k);path(()=>c.roundRect(-6*k,10.8*k,12*k,2.6*k,1*k),'#fff')}
 else if(mood=='lo'){c.beginPath();c.lineWidth=2*k;if(act<.5){c.moveTo(-5*k,13.5*k);c.lineTo(5*k,13*k)}else{c.moveTo(-5*k,14.5*k);c.quadraticCurveTo(0,11*k,5*k,14.5*k)}c.stroke()}
 else path(()=>c.ellipse(0,14*k,4*k,act<.5?5*k:3*k,0,0,7),'#5a1618',1.7*k);
 // khăn
 if(R()<.42){const W=R()<.8?['#c22a2f','#eee7de']:['#2f7d3c','#e0b030'];path(()=>c.roundRect(-15*k,19*k,30*k,9*k,4*k),W[0],lw*.8);path(()=>c.rect(-5*k,20.5*k,6*k,6*k),W[1]);path(()=>c.roundRect(4*k,26*k,10*k,30*k,2*k),W[0],lw*.8);for(let i=0;i<2;i++)path(()=>c.rect(5.5*k,(32+i*11)*k,7*k,5*k),W[1])}
 c.restore();
 // tay
 const arm=(q,ex,ey,hx,hy)=>{for(const[w,col]of[[15*k+lw*1.9,INK],[15*k,q>0?C[1]:C[0]]]){c.beginPath();c.moveTo(q*25*k,40*k);c.quadraticCurveTo(q*ex*k,ey*k,hx*q*k,hy*k);c.lineWidth=w;c.strokeStyle=col;c.stroke()}path(()=>c.ellipse(q*hx*k,(hy-7)*k,7.5*k,8.5*k,0,0,7),S[0],lw*.8)};
 if(mood=='vui'){if(act<.34)for(const q of[-1,1])arm(q,42,10,34+R()*8,-34-R()*12);else if(act<.5)arm(pick([-1,1]),42,10,36,-38);else if(act<.72)for(const q of[-1,1])arm(q,36,62,8,50)}
 if(mood=='lo'){if(act<.2)for(const q of[-1,1])arm(q,33,58,6,32);else if(act<.3)arm(1,36,60,6,26)}
 if(mood=='hut'){if(act<.4)for(const q of[-1,1])arm(q,46,8,18,-10);else if(act<.55)for(const q of[-1,1])arm(q,33,58,7,30)}
 c.restore()}
for(let row=11;row>=0;row--){const k=1.0-row*.012,y=905-row*76;if(y<-60)continue;const st=70*k;for(let x=-40+(row%2)*st/2+R()*8;x<8240;x+=st*(.96+R()*.12)){
  const m=((x+8192*3)%2560);
  fan(x,y+(R()-.5)*14,k*(.95+R()*.1))}
  c.fillStyle='rgba(20,17,26,'+(row?0.085:0)+')';c.fillRect(0,0,8192,990)}
},mood);
await p.screenshot({path:out});await b.close()})()
