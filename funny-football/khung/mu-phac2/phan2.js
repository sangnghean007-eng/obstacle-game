// Phần 2: cảnh 5-7 theo kich-ban-4.md. Giây 0 của file = giây DAU của phim.
const DAU=29;
const LOI=(s,x,y,z=30)=>{C.save();C.font=`800 ${z}px Arial`;C.textAlign='center';const w=C.measureText(s).width+30;C.fillStyle='#fff';C.strokeStyle=INK;C.lineWidth=4;C.beginPath();C.roundRect(x-w/2,y-z,w,z*1.5,14);C.fill();C.stroke();C.fillStyle=INK;C.fillText(s,x,y+z*.12);C.restore()};
const CANH=[
// 5a Rashford chạy ngang về vị trí, nói qua vai; Bruno cúi, không dám nhìn
[0,2.3,'5a',t=>{troi();khan(40,330,t);bien(330,56,"SEASON'S GREETINGS");co(386);vach([[[0,470],[540,470]]]);
 const x=K(t,[[0,560],[.45,430],[1.55,375],[2.3,-60]]);
 nguoi('rash',x,850,72,{...run(t*2.1,-1),lean:-8},K(t,[[0,{look:[-1,.1],m:'flat',lid:1}],[.5,{look:[-1,.1],m:'smirk',lid:.8,brow:-.4}],[.7,{look:[-1,.1],m:'open',mo:.35,lid:.9,brow:-.5}],[1.4,{look:[-1,.1],m:'open',mo:.2,lid:.9,brow:-.5}],[1.6,{look:[.9,.1],m:'flat',lid:.5,brow:-.6}],[2.3,{look:[.9,.1],m:'smirk',lid:.5}]]));
 nguoi('bruno',160,915,86,{...K(t,[[0,{ll:[-6,0],rl:[8,-4],la:[-14,-6],ra:[14,6],hd:-6}],[1.1,{ll:[4,-6],rl:[-4,0],la:[-10,-4],ra:[16,8],hd:-10}],[2.3,{ll:[-8,0],rl:[8,-6],la:[-14,-8],ra:[12,4],hd:-12}]])},K(t,[[0,{look:[-.4,.9],m:'sad',lid:.7,brow:-.5}],[.9,{look:[-.4,.9],m:'sad',lid:.7,brow:-.5}],[1.15,{look:[.9,.2],m:'flat',lid:1,brow:.3}],[1.5,{look:[-1,.6],m:'sad',lid:.6,brow:-.8}]]));
 if(t<.6){TEN('RASHFORD',Math.min(x,460),945);TEN('BRUNO',160,945)}else if(t<1.75)LOI('“EASY”, YEAH?',380,235,34)}],
// 5b chỉ một hình bảng điện: thẻ MU nhảy, đụng đáy thẻ Sunderland, kẹt
[2.3,2.4,'5b',t=>{const k=K(t,[[0,-.05],[.35,-.05],[.6,1],[.68,.72],[.85,.95],[1,.88],[1.2,.93],[2.4,.93]]),r=t>.6&&t<1.1?Math.sin(t*60)*5*(1.1-t)*2:0;
 C.fillStyle='#20242e';C.fillRect(0,0,W,H);khan(690,960,t,0);C.fillStyle='#0c0e14';C.fillRect(34,170,472,470);C.strokeStyle='#555';C.lineWidth=8;C.strokeRect(34,170,472,470);
 const the=(y,c,n,h,g)=>{C.fillStyle=c;C.fillRect(56,y,428,120);C.fillStyle='#fff';C.textAlign='left';C.font='900 38px Arial';C.fillText(n,150,y+56);C.font='800 28px Arial';C.fillText('17 PTS',150,y+98);C.fillStyle='#ffe11f';C.fillText('GD '+g,300,y+98);C.fillStyle='#fff';C.font='900 56px Arial';C.fillText(h,70,y+80)};
 the(210+r,NA,'SUNDERLAND','15','-10');the(mix(500,320,k)+0,DO,'MAN UNITED','16','-11');
 if(t>.6&&t<.95){C.strokeStyle='#ffe11f';C.lineWidth=7;for(const a of[-60,-20,20,60]){const x=270+a*3;path([[x,331],[x+a*.25,331]]);C.stroke()}}
 CH('1-0',120,66);if(t>1.25)CH('ONE MORE GOAL',745,54,'#ffe11f')}],
// 5c Pochettino đếm ngón tay, tắt cười
[4.7,1.3,'5c',t=>{troi();khan(0,430,t);bien(430,60,"SEASON'S GREETINGS");co(490);const n=1;
 nguoi('poch',270,1010,100,{la:[-15,-8],ra:K(t,[[0,[20,30]],[.35,[42,118]]]),hd:-4},K(t,[[0,{look:[-.7,-.5],m:'grin',mo:.3,lid:.9}],[.4,{look:[-.7,-.5],m:'grin',mo:.2,lid:.9}],[.7,{look:[.9,.2],m:'flat',lid:1.3,brow:-.4}],[1.3,{look:[.9,.3],m:'sad',lid:1.1,brow:-.8}]]),{after:(at,go)=>{const sh=at(.98,2.28),q=K(t,[[0,[20,30]],[.35,[42,118]]]),el=go(sh,q[0],1.25),ha=go(el,q[0]+q[1],1.28);C.lineCap='round';if(t>.25)for(let i=0;i<n;i++)for(const[w,c]of[[.2,INK],[.11,'#e8bd97']]){C.strokeStyle=c;C.lineWidth=w;path([[ha[0]-.1+i*.2,ha[1]-.12],[ha[0]-.16+i*.34,ha[1]-.55]]);C.stroke()}}});TEN('POCHETTINO',270,190)}],
// 6a máy thấp sát cột: Rashford trả ngược, Mbeumo chân trái vọt xà
[6,2.35,'6a',u=>{const t=Math.max(0,u-.95);troi();khan(40,330,t);co(330);gon(-190,130,150,560);nguoi('roefs',62,560,36,K(t,[[0,{la:[-30,0],ra:[30,0]}],[.9,{la:[-120,0],ra:[120,0],y:-.3}],[1.4,{la:[-30,0],ra:[30,0]}]]),{look:[1,-1],m:'o'});
 nguoi('mbeu',440,565,44,K(t,[[0,{ll:[-4,0],rl:[55,-70],lean:4,la:[-60,0],ra:[30,0]}],[.4,{ll:[-4,0],rl:[50,-80],lean:4,la:[-60,0],ra:[30,0]}],[.55,{ll:[0,0],rl:[-10,0],lean:0,la:[-20,0],ra:[60,0]}],[.75,{ll:[4,0],rl:[-60,0],lean:14,la:[-10,0],ra:[70,0]}],[1.5,{ll:[-6,0],rl:[6,0],lean:0,la:[-12,0],ra:[12,0]}]]),K(t,[[0,{look:[-.8,.6],m:'flat',brow:.7}],[.8,{look:[-1,-.6],m:'o',mo:.4,lid:1.3}],[1.6,{look:[-.2,-1],m:'flat',lid:.7}]]));TEN('MBEUMO',440,178);
 if(t<1.15)bong(u<.95?K(u,[[0,75],[.95,250]]):K(t,[[0,250],[.5,415]])+(t>.55?-430*clamp((t-.55)/.55):0),t<.55?K(t,[[0,850],[.5,556]]):mix(556,45,clamp((t-.55)/.5)),t<.5?mix(19,12,t/.5):12,u*9);
 nguoi('rash',K(u,[[0,20],[.95,205]]),945,68,u<.85?run(u*2.2,1):K(t,[[0,{la:[-50,-40],ra:[50,40],ll:[-6,0],rl:[30,0],lean:-6}],[.5,{la:[-50,-40],ra:[50,40],ll:[-6,0],rl:[10,0],lean:0}],[.85,{la:[-50,-60],ra:[50,60],ll:[-6,0],rl:[6,0]}],[1.08,{la:[-155,-70],ra:[155,70],ll:[-6,0],rl:[6,0]}],[2,{la:[-155,-70],ra:[155,70],ll:[-6,0],rl:[6,0],lean:-7}]]),K(t,[[0,{look:[.8,-.4],m:'flat'}],[.55,{look:[.3,-1],m:'open',mo:.4}],[.85,{look:[-.6,-1],m:'open',mo:.6,lid:1.3}],[1.15,{look:[0,.6],m:'sad',lid:.3,brow:-1}]]));if(t>.9)CH('OVER!',110,88)}],
// 6b cao sau lưng Bruno: cứa lòng chân phải, Roefs bay đẩy qua xà
[8.35,1.5,'6b',t=>{troi(280);khan(0,250,t);bien(250,34,'UNITED ALL THE WAY');co(284);vach([[[0,404],[540,404]],[[0,590],[540,590]]]);gon(110,430,176,404);
 const k=clamp((t-.45)/.6),b=[mix(245,382,k)+80*Math.sin(k*Math.PI),mix(845,200,k)],c=t>1.05?[mix(382,440,clamp((t-1.05)/.4)),mix(200,120,clamp((t-1.05)/.4))]:b;
 nguoi('roefs',K(t,[[0,262],[.6,268],[1.05,330]]),K(t,[[0,404],[.6,404],[1.05,340],[1.6,404]]),23,K(t,[[0,{lean:0,la:[-40,0],ra:[40,0]}],[.6,{lean:0,la:[-40,0],ra:[40,0],ll:[-20,30],rl:[20,-30]}],[1.05,{lean:42,la:[120,0],ra:[150,0],ll:[-30,0],rl:[-10,0]}],[1.7,{lean:0,la:[-40,-110],ra:[40,110]}]]),{look:[.5,-.5],m:t>1.5?'grin':'o'});
 nguoi('sun',60,585,31,{la:[-30,0],ra:[30,0]},{look:[1,.4]});nguoi('sun',490,575,30,{la:[-30,0],ra:[30,0]},{look:[-.5,.4]});
 if(t<1.5)bong(c[0],c[1],t<.45?20:K(t,[[.45,20],[1.05,8]]),t*8);
 nguoi('bruno',165,890,60,K(t,[[0,{lean:-8,rl:[-45,-60],ll:[0,0],la:[-70,0],ra:[40,20]}],[.3,{lean:-8,rl:[-50,-70],ll:[0,0],la:[-70,0],ra:[40,20]}],[.48,{lean:4,rl:[30,-5],ll:[0,0],la:[-70,0],ra:[-30,-20]}],[1.1,{lean:0,rl:[6,0],ll:[-6,0],la:[-150,-10],ra:[150,10],y:-.1}],[1.5,{lean:0,rl:[6,0],ll:[-6,0],la:[-155,-6],ra:[155,6]}]]),{},{back:1});if(t>1.1)CH('SAVED AGAIN!',90,66)}],
// 6c sau lưới nhìn ra: Maguire đánh đầu, bóng đập MẶT NGOÀI cột trái của MU (bên phải màn hình)
[9.85,1.25,'6c',t=>{troi();khan(60,330,t);co(330);vach([[[0,480],[540,480]]]);nguoi('rein',80,690,48,{la:[-40,-60],ra:[40,60],y:-.35*Math.sin(clamp(t/.9)*3.1)},{look:[.6,-.8],m:'o'});
 const j=Math.sin(clamp(t/.9)*Math.PI)*.9;nguoi('magu',215,1108,95,{y:-j,lean:K(t,[[0,0],[.3,-14],[.48,14],[1,0]]),la:[-70,-40],ra:[70,40],...K(t,[[0,{ll:[-15,-20],rl:[15,-30]}],[.8,{ll:[-15,-20],rl:[15,-30]}],[1,{ll:[-10,-4],rl:[10,-4]}]])},K(t,[[0,{look:[.6,-1],m:'flat',brow:.8}],[.45,{look:[.3,-.6],m:'het',mo:.8,brow:1}],[1,{look:[1,-.3],m:'open',mo:.8,lid:1.4,brow:-.6}],[1.5,{look:[1,0],m:'sad',lid:1.2,brow:-1}],[2.1,{look:[1,0],m:'sad',lid:.4,brow:-1}]]));TEN('MAGUIRE',215,925);
 const h=[268,300],r=t>.85?Math.max(0,1-(t-.85)/1.1)*8:0,rx=Math.sin(t*50)*r,b=t<.45?[mix(520,h[0],t/.45),mix(90,h[1],t/.45)]:t<.85?[mix(h[0],474,(t-.45)/.4),mix(h[1],420,(t-.45)/.4)]:[mix(474,640,clamp((t-.85)/.45)),mix(420,620,clamp((t-.85)/.45))];
 C.strokeStyle='rgba(255,255,255,.45)';C.lineWidth=2;for(let i=0;i<9;i++){path([[i*52+rx*.6,150],[i*52-rx*.6,960]]);C.stroke()}for(let i=0;i<=16;i++){path([[0,160+i*50],[430+rx,160+i*50]]);C.stroke()}
 for(const[w,c]of[[36,INK],[28,'#fff']]){C.strokeStyle=c;C.lineWidth=w;C.lineJoin='round';path([[430+rx,960],[430+rx,150],[-20,150]]);C.stroke()}
 bong(b[0],b[1],t<.45?mix(12,18,t/.45):mix(18,30,clamp((t-.45)/.4)),t*9);
 if(t>.85&&t<1.1){C.strokeStyle='#ffe11f';C.lineWidth=6;for(const a of[-50,-10,30]){path([[470+20,410+a],[505,400+a*1.6]]);C.stroke()}}if(t>.88)CH('POST!',105,96,'#ffe11f')}],
// 6d cột bên phải khung như 6c: Roefs hoảng, sờ thấy cột còn nguyên, ôm hôn, thấy trọn mặt; Bruno phía sau tay mới rơi
[11.1,2.6,'6d',t=>{troi();khan(60,360,t);bien(360,50,'UNITED ALL THE WAY');co(410);const mr=P=>({...P,la:[-P.ra[0],-P.ra[1]],ra:[-P.la[0],-P.la[1]],lean:-P.lean});
 nguoi('bruno',88,745,50,K(t,[[0,{la:[-155,-8],ra:[155,8]}],[.7,{la:[-155,-8],ra:[155,8]}],[1.7,{la:[-10,0],ra:[10,0]}],[2.6,{la:[-6,0],ra:[6,0]}]]),K(t,[[0,{look:[.5,-.2],m:'grin',mo:.5,lid:1.1}],[.5,{look:[.5,-.2],m:'grin',mo:.4,lid:1.2}],[.9,{look:[.6,0],m:'flat',lid:1.4,brow:-.4}],[1.6,{look:[.4,.2],m:'sad',lid:1,brow:-.8}],[2,{look:[0,-1],m:'sad',lid:.9,brow:-1}]]));TEN('BRUNO',88,782);
 const px=430,cot=()=>{for(const[w,c]of[[46,INK],[36,'#fff']]){C.strokeStyle=c;C.lineWidth=w;C.lineCap='butt';path([[px,960],[px,-20]]);C.stroke()}};
 const hon=t>1.35&&t<2.2,gx=K(t,[[0,262],[.5,266],[1,300],[2.6,302]]),P=mr(K(t,[[0,{la:[-60,-70],ra:[14,20],lean:3}],[.3,{la:[-60,-100],ra:[18,30],lean:-3}],[.65,{la:[-88,0],ra:[14,30],lean:-4}],[1,{la:[-72,10],ra:[-58,-14],lean:-9}],[2.6,{la:[-72,10],ra:[-58,-14],lean:-9}]])),M=K(t,[[0,{look:[-.8,-.6],m:'open',mo:.9,lid:1.5,brow:-1}],[.3,{look:[.8,-.8],m:'open',mo:.9,lid:1.5,brow:-1}],[.7,{look:[1,0],m:'o',mo:.4,lid:1.4,brow:-.7}],[1,{look:[1,0],m:'grin',mo:.3,lid:.5}],[1.3,{look:[1,0],m:'grin',mo:.3,lid:.2}]]);
 if(hon){M.m='o';M.mo=.05;M.lid=.13;M.look=[2.6,0];P.lean=11+3*Math.sin((t-1.35)*7)}
 cot();nguoi('roefs',gx,925,86,P,M);TEN('ROEFS',300,948);
 if(t>1){C.save();C.beginPath();C.rect(px-24,405,48,H);C.clip();cot();C.restore()}
 if(hon)CH('MWAH!',150,50,'#ffb3c7')}],
// 7a trên cao: Mainoo cướp bóng, Rashford nhận, Bruno chạy
[13.7,1.8,'7a',t=>{co(0);C.save();C.translate(K(t,[[0,0],[.9,0],[2.1,200]]),0);vach([[[-400,90],[600,90]],[[-400,930],[600,930]],[[380,90],[380,930]]]);C.strokeStyle='#fff';C.lineWidth=4;C.beginPath();C.ellipse(380,510,120,170,0,0,7);C.stroke();
 const m=K(t,[[0,470],[.7,400]]);nguoi('sun',K(t,[[0,372],[.7,385],[2.1,430]]),645,32,t<.7?run(t*2,-1):{lean:-30,la:[-60,0],ra:[60,0]},{look:[-1,.5],m:'o'},{side:1});nguoi('main',m,662,33,t<.7?run(t*2.4,-1):{lean:-8},{look:[-1,.6],brow:.8},{side:1});TEN('MAINOO',m+20,700);
 const rx=K(t,[[0,250],[.9,215],[2.1,30]]);nguoi('rash',rx,500,33,run(t*2.3,-1),{look:[-1,.3]},{side:1});TEN('RASHFORD',rx,540);const br=K(t,[[0,225],[2.1,50]]);nguoi('bruno',br,870,34,run(t*2.6,-1),{look:[-1,-.3]},{side:1});TEN('BRUNO',br,910);
 nguoi('sun',K(t,[[0,60],[2.1,-90]]),430,30,run(t*2,-1),{look:[1,.3]},{side:1});bong(K(t,[[0,352],[.6,352],[1.1,178],[2.1,-8]]),K(t,[[0,655],[.6,655],[1.1,497],[2.1,499]]),11,t*9);C.restore();CH("67'",80,66)}],
// 7b máy ở phía khung thành nhìn ra: Rashford dẫn bóng vào, Bruno chạy chồng phía ngoài (trái của MU = phải màn hình)
[15.5,2.1,'7b',u=>{const t=u*1.143;troi();khan(40,310,t);bien(310,36,'UNITED ALL THE WAY');co(346);vach([[[0,520],[540,520]]]);
 const bx=K(t,[[0,350],[1.2,455],[2.4,450]]),by=K(t,[[0,560],[2.4,750]]),bs=K(t,[[0,34],[2.4,56]]);
 nguoi('bruno',bx,by,bs,{...run(t*2.4,1),lean:4,ra:t>.35&&t<1.6?[148,14*Math.sin(t*16)]:[40,60]},K(t,[[0,{look:[-.8,.1],m:'open',mo:.4}],[.4,{look:[-1,.2],m:'open',mo:.8,lid:1.3}],[1.5,{look:[-.8,.6],m:'open',mo:.3,lid:1.1}],[2,{look:[-.7,1],m:'flat',brow:.8}]]));
 if(t>.45&&t<1.45)LOI('“MARCUS! HERE!”',395,by-bs*7.9-8,26);else if(t<.45)TEN('BRUNO',bx,by+26);
 nguoi('sun',75,700,52,{la:[-50,-30],ra:[50,30],lean:6,ll:K(t,[[0,[-10,0]],[1.2,[-25,10]],[2.4,[-8,0]]])},{look:[.9,.5],brow:.8});
 const day=t<1.45;nguoi('rash',235,930,76,day?{...run(t*2,1),lean:-3}:K(t,[[1.45,{ll:[-6,-4],rl:[-14,-30],lean:-5,la:[-70,-20],ra:[60,20]}],[1.65,{ll:[-6,-4],rl:[34,0],lean:-7,la:[-70,-20],ra:[70,20]}],[2.4,{ll:[-6,0],rl:[8,0],lean:0,la:[-20,-10],ra:[20,10]}]]),K(t,[[0,{look:[0,1],brow:.5}],[.5,{look:[-.3,-.3],brow:.8,m:'flat',lid:1.1}],[1.1,{look:[-.3,-.3],brow:.8,m:'flat',lid:.8}],[1.4,{look:[1,.1],m:'flat',lid:1}],[1.8,{look:[1,.2],m:'smirk',lid:.9}]]));
 bong(t<1.6?245+8*Math.sin(t*9):K(t,[[1.6,262],[2.4,415]]),t<1.6?915:K(t,[[1.6,915],[2.4,800]]),t<1.6?21:K(t,[[1.6,21],[2.4,17]]),t*8);
 if(t<1.5)CH('SHOOT!',110,92);else CH('TO HIM?!',110,88,'#ffe11f')}],
// 7c thẳng mặt Bruno: lặng 0,8 giây (chậm lại), chân phải một chạm, bóng đi chéo; Rashford nín thở phía sau
[17.6,1.5,'7c',t=>{troi();khan(40,330,0);bien(330,40,'UNITED ALL THE WAY');co(370);vach([[[0,455],[540,455]]]);
 C.save();C.translate(0,-95);nguoi('rash',95,690,50,{la:[-25,165],ra:[25,-165]},{look:[1,.2],m:'flat',lid:1.5,brow:-.9},{tay:'mieng'});if(t<1.1)TEN('RASHFORD',95,728);
 const vung={lean:9,ll:[-48,-75],rl:[8,-4],la:[-50,-10],ra:[85,10],y:0},cham={lean:3,ll:[8,-4],rl:[10,-4],la:[-60,-10],ra:[60,10],y:0};
 nguoi('bruno',K(t,[[0,372],[.35,345]]),K(t,[[0,860],[.35,905]]),K(t,[[0,78],[.35,88]]),K(t,[[0,{lean:4,ll:[14,-10],rl:[14,-50],la:[-30,-60],ra:[40,60]}],[.35,vung],[1.15,{...vung,ll:[-52,-82]}],[1.25,cham],[1.4,{lean:-4,ll:[-58,-4],rl:[8,-4],la:[-40,0],ra:[70,20],y:0}],[1.9,{lean:-6,ll:[-64,-6],rl:[8,-4],la:[-40,0],ra:[70,20],y:0}]]),K(t,[[0,{look:[-.4,1],brow:.6,lid:1.1}],[1.2,{look:[-.4,1],brow:1,lid:.9}],[1.5,{look:[-.9,.1],m:'o',mo:.4,lid:1.4}]]));
 bong(t<.35?K(t,[[0,215],[.35,262]]):t<1.22?mix(262,300,(t-.35)/.87):mix(300,-120,clamp((t-1.22)/.35)),t<.35?K(t,[[0,860],[.35,915]]):t<1.22?915:mix(915,985,clamp((t-1.22)/.35)),t<1.22?24:mix(24,60,clamp((t-1.22)/.35)),t<.35||t>1.22?t*9:3.1+t*1.8);C.restore()}],
// 7d sau lưới: góc xa
[19.1,1.2,'7d',t=>{troi();khan(60,300,t,t>.4?1:0);co(300);vach([[[0,420],[540,420]]]);nguoi('bruno',450,560,34,{ll:[-50,0],la:[-60,0],ra:[60,0]},{look:[-1,0],m:'o'});nguoi('rash',225,520,29,{la:[-25,165],ra:[25,-165]},{look:[-.6,.2],m:'flat',lid:1.4},{tay:'mieng'});nguoi('rein',350,500,28,{la:[-20,0],ra:[20,0]},{look:[-.8,0],m:'o'});vach([[[0,720],[540,720]]],7);
 const b=K(t,[[0,[430,565]],[.33,[92,672]],[.7,[96,850]],[1.2,[112,872]]]),B=()=>bong(b[0],b[1],K(t,[[0,12],[.33,30],[.75,33]]),t*9);if(t<.3)B();
 nguoi('roefs',K(t,[[0,350],[.35,335]]),K(t,[[0,715],[.35,735]]),46,K(t,[[0,{lean:0,la:[-40,0],ra:[40,0],hip:3}],[.35,{lean:-72,la:[-110,0],ra:[-95,0],ll:[50,0],rl:[60,10],hip:1.2}],[.75,{lean:-85,la:[-110,0],ra:[-95,0],ll:[60,0],rl:[70,10],hip:.6}]]),{look:[-1,.2],m:'open',mo:.8,lid:1.4});
 for(const[w,c]of[[22,INK],[15,'#fff']]){C.strokeStyle=c;C.lineWidth=w;path([[40,722],[40,170],[500,170],[500,722]]);C.stroke()}
 if(t>=.3)B();const r=t>.33?Math.max(0,1-(t-.33))*28:0;C.strokeStyle='rgba(255,255,255,.55)';C.lineWidth=2;for(let i=0;i<=11;i++){C.beginPath();C.moveTo(i*50,170);C.quadraticCurveTo(i*50-r*(i<5?1.6:.3),700,i*50,960);C.stroke()}for(let i=3;i<=19;i++){C.beginPath();C.moveTo(0,i*50);C.quadraticCurveTo(110,i*50+r,540,i*50);C.stroke()}if(t>.33)CH('GOAL!',130,116,'#ffe11f')}],
// 7e sau lưới nhìn ra: Roefs nằm ôm khoảng không, bóng đã nằm trong lưới; Rashford nín thở sang bật cười
[20.3,1.8,'7e',t=>{troi(240);khan(20,240,t,1);co(240);nguoi('rash',330,600,46,K(t,[[0,{la:[-25,165],ra:[25,-165]}],[.55,{la:[-25,165],ra:[25,-165]}],[.85,{la:[-150,-20],ra:[150,20],lean:6,y:-.25}],[1.15,{la:[-140,-30],ra:[140,30],lean:-6}],[1.45,{la:[-150,-20],ra:[150,20],lean:6,y:-.2}],[1.8,{la:[-140,-30],ra:[140,30],lean:-4}]]),K(t,[[0,{look:[-.6,.6],m:'flat',lid:1.5,brow:-.9}],[.5,{look:[-.6,.6],m:'flat',lid:1.5,brow:-.9}],[.8,{look:[.3,-.1],m:'grin',mo:.9,lid:.35,brow:-.4}]]),t<.85?{tay:'mieng',k:K(t,[[0,1],[.55,1],[.8,0]])}:{});vach([[[0,770],[540,770]]],7);
 C.save();C.translate(520,735);C.rotate(-1.52);nguoi('roefs',0,0,60,K(t,[[0,{la:[95,10],ra:[100,-10],ll:[-6,10],rl:[10,-24]}],[.4,{la:[40,60],ra:[20,-70],ll:[-6,10],rl:[10,-24]}],[1.8,{la:[40,60],ra:[20,-70],ll:[-6,10],rl:[10,-24]}]]),K(t,[[0,{look:[.8,.3],m:'flat',lid:1}],[.5,{look:[.8,.7],m:'grin',mo:.4,lid:.2}],[.95,{look:[.8,.7],m:'grin',mo:.3,lid:.2}],[1.15,{look:[.9,.9],m:'open',mo:.9,lid:1.5,brow:-1}]]),{arms1:1});C.restore();
 C.strokeStyle='rgba(255,255,255,.5)';C.lineWidth=2;for(let i=0;i<=11;i++){path([[i*50,170],[i*50,960]]);C.stroke()}for(let i=3;i<=19;i++){path([[0,i*50],[540,i*50]]);C.stroke()}for(const[w,c]of[[22,INK],[15,'#fff']]){C.strokeStyle=c;C.lineWidth=w;path([[12,770],[12,170],[528,170],[528,770]]);C.stroke()}
 bong(112+K(t,[[0,0],[.8,14]]),872,34,1+K(t,[[0,0],[.8,.5]]));CH('2-0',130,110)}]
];
