// Người phác: khớp 2D, mặt đổi biểu cảm. Đơn vị 1 = một đầu.
let C,W=540,H=960,SEED=1;
const rnd=()=>{SEED=(SEED*16807)%2147483647;return SEED/2147483647};
const rad=a=>a*Math.PI/180, mix=(a,b,k)=>a+(b-a)*k, ease=k=>k*k*(3-2*k), clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
function lerp(a,b,k){ if(typeof a==='number'&&typeof b==='number')return mix(a,b,k);
 if(Array.isArray(a)&&Array.isArray(b))return a.map((x,i)=>lerp(x,b[i],k));
 if(a&&b&&typeof a==='object'){const o={...a,...b};for(const i in a)if(i in b)o[i]=lerp(a[i],b[i],k);return o}
 return k<.5?a:b}
function K(t,l){ if(t<=l[0][0])return l[0][1]; for(let i=1;i<l.length;i++)if(t<=l[i][0])return lerp(l[i-1][1],l[i][1],ease((t-l[i-1][0])/(l[i][0]-l[i-1][0]))); return l[l.length-1][1]}
const DO='#d8312c',NA='#24365f',VA='#f2c71d',INK='#23262e',REF='#4db7dc',DEN='#2b2b30';
const KIT={mu:{ao:DO,quan:'#f7f5ef',tat:'#26262b',day:'#d8312c',giay:'#e9f2ef',dai:1,soc:1},sun:{ao:NA,quan:NA,tat:'#b0884f',day:'#24365f',giay:'#d9662f'},gk:{ao:VA,quan:VA,tat:VA,day:VA,giay:'#fff',dai:1,gang:'#f5efdc'},ref:{ao:REF,quan:'#222',tat:'#222',day:'#222',giay:'#222'},poch:{ao:DEN,quan:DEN,tat:DEN,day:DEN,giay:'#111',dai:1,coat:1,tay:'#c9302c'},nha:{ao:'#6f8fae',quan:'#4a4f5a',tat:'#4a4f5a',day:'#4a4f5a',giay:'#eee',dai:1}};
const AI={bruno:{da:'#efc6a0',toc:'bru',rau:'#2a211d',may:'#231a16',kit:'mu',so:'8',ten:'B.FERNANDES',bang:1},
 rash:{da:'#a8714b',toc:'corn',ria:1,may:'#1c1512',kit:'mu',so:'9',ten:'RASHFORD',gang:'#1c1c20'},
 mbeu:{da:'#a5704c',toc:'troc',rau:'#16110f',may:'#1c1512',kit:'mu',so:'19',ten:'MBEUMO'},
 magu:{da:'#f2cdb0',toc:'mag',may:'#2b1f18',kit:'mu',so:'5',ten:'MAGUIRE',to:1.12,ngan:1,giay:'#26262b'},
 main:{da:'#7f5437',toc:'xoan',may:'#1c1512',kit:'mu',so:'37',ten:'MAINOO'},
 rein:{da:'#7c5238',toc:'flat',may:'#1c1512',kit:'sun',so:'17',ten:'REINILDO',giay:'#e2482a',ngan:1},
 sun:{da:'#c79a78',toc:'flat',may:'#1c1512',kit:'sun',so:'',ten:''},
 mu:{da:'#d9ab86',toc:'mag',may:'#1c1512',kit:'mu',so:'',ten:''},
 roefs:{da:'#f3d2b6',toc:'roe',may:'#5a3d25',kit:'gk',so:'22',ten:'ROEFS'},
 ref:{da:'#efc9aa',toc:'cat',may:'#33261e',kit:'ref'},
 poch:{da:'#e8bd97',toc:'poc',may:'#3c281b',kit:'poch'}};
const DUNG={x:0,y:0,lean:0,hd:0,la:[-12,-8],ra:[12,8],ll:[-6,0],rl:[6,0]};
const NGUYEN={look:[0,0],brow:0,lid:1,m:'flat',mo:.3};
function path(p,close){C.beginPath();p.forEach((q,i)=>i?C.lineTo(q[0],q[1]):C.moveTo(q[0],q[1]));if(close)C.closePath()}
function limb(a,b,w1,w2,col){const d=Math.atan2(b[1]-a[1],b[0]-a[0]);C.beginPath();C.arc(a[0],a[1],w1,d+Math.PI/2,d-Math.PI/2);C.arc(b[0],b[1],w2,d-Math.PI/2,d+Math.PI/2);C.closePath();C.fillStyle=col;C.fill();C.stroke()}
const go=(p,ang,l)=>[p[0]+Math.sin(rad(ang))*l,p[1]+Math.cos(rad(ang))*l];
// ai: tên; X,Y: chỗ hai bàn chân (gót) hoặc hông nếu P.hip; S: cỡ một đầu (px)
function nguoi(ai,X,Y,S,P,M,o={}){ const A=AI[ai],k={...KIT[o.kit||A.kit]};P={...DUNG,...P};if(A.ngan)k.dai=0;if(A.giay)k.giay=A.giay;M={...NGUYEN,...M};const back=o.back;const to=A.to||1;
 C.save();C.translate(X,Y);C.scale(o.flip?-S:S,S);C.lineWidth=.075;C.strokeStyle=INK;C.lineJoin='round';C.lineCap='round';
 const legL=l=>1.75*Math.cos(rad(l[0]))+1.75*Math.cos(rad(l[0]+l[1]));
 const hip=[P.x,P.y-(P.hip!==undefined?P.hip:Math.max(legL(P.ll),legL(P.rl)))-.22];
 const ld=[Math.sin(rad(P.lean)),-Math.cos(rad(P.lean))],rd=[Math.cos(rad(P.lean)),Math.sin(rad(P.lean))];
 const at=(u,v)=>[hip[0]+rd[0]*u+ld[0]*v,hip[1]+rd[1]*u+ld[1]*v];
 const shw=(o.side?.55:.98)*to,hw=o.side?.42:.6;
 const leg=(l,s)=>{const h=at(s*hw*.58,.05),kn=go(h,l[0],1.75),f=go(kn,l[0]+l[1],1.65);const fd=o.foot!==undefined?o.foot:(o.side?1:s*.55);
  limb(kn,f,.3,.2,A.da);const mid=[mix(kn[0],f[0],.18),mix(kn[1],f[1],.18)];limb(mid,f,.31,.21,k.tat);const m2=[mix(kn[0],f[0],.3),mix(kn[1],f[1],.3)];limb(mid,m2,.31,.3,k.day);
  C.save();C.translate(f[0],f[1]);C.rotate(-rad((l[0]+l[1])*.6));C.beginPath();C.ellipse(fd*.3,.16,.18+Math.abs(fd)*.3,.17,0,0,7);C.fillStyle=k.giay;C.fill();C.stroke();C.restore();
  limb(h,kn,.4,.32,A.da);const q=[mix(h[0],kn[0],.62),mix(h[1],kn[1],.62)];limb(h,q,.47,.44,k.quan)};
 // o.tay=[[x,y]|null,[x,y]|null]: đặt hai bàn tay vào điểm trên hình (tự tính khuỷu)
 const ik=(sh,g,s,ha)=>{const dx=(g[0]-X)/S*(o.flip?-1:1)-sh[0],dy=(g[1]-Y)/S-sh[1],d=clamp(Math.hypot(dx,dy),.35,2.5),a=Math.atan2(dx,dy),A1=Math.acos(clamp((1.25**2+d*d-1.28**2)/(2.5*d),-1,1)),A0=(ha?Math.cos(a+A1)>Math.cos(a-A1):s*Math.sin(a+A1)>s*Math.sin(a-A1))?A1:-A1,a0=(a+A0)*180/Math.PI,el=go(sh,a0,1.25);return[a0,Math.atan2(sh[0]+dx-el[0],sh[1]+dy-el[1])*180/Math.PI-a0]};
 const arm=(a,s)=>{const sh=at(s*shw,2.28);const mi=o.tay==='mieng';let g=o.tay&&typeof o.tay!=='string'&&o.tay[s<0?0:1];if(o.tay==='tai'||mi){const n=at(0,2.45),w=rad(P.lean+P.hd),z=1.12*(o.dau?o.dau/1.12:1)*to,hx=n[0]+Math.sin(w)*.95+Math.cos(w)*s*(mi?.2:.62)*z,hy=n[1]-Math.cos(w)*(mi?.5:.95)+Math.sin(w)*s*(mi?.2:.62)*z+.06;g=[X+hx*S*(o.flip?-1:1),Y+hy*S]}
  if(g){const q=ik(sh,g,s,mi),b=a;let u=q[0],v=q[1];while(u-b[0]>180)u-=360;while(u-b[0]<-180)u+=360;while(v-b[1]>180)v-=360;while(v-b[1]<-180)v+=360;const f=o.k===undefined?1:o.k;a=[mix(b[0],u,f),mix(b[1],v,f)]}const el=go(sh,a[0],1.25),ha=go(el,a[0]+a[1],1.12);
  limb(el,ha,.24,.17,k.dai?(k.tay||k.ao):A.da);limb(sh,el,.31,.24,k.tay||k.ao);if(!k.dai){const q=[mix(sh[0],el[0],.7),mix(sh[1],el[1],.7)];limb(q,el,.23,.22,A.da)}
  if(k.soc&&k.dai){C.strokeStyle='#fff';C.lineWidth=.05;for(const e of[-.07,.07]){path([[sh[0]+e,sh[1]-.1],[el[0]+e,el[1]],[ha[0]+e*.7,ha[1]]]);C.stroke()}C.strokeStyle=INK;C.lineWidth=.075}
  if(A.bang&&s===(back?-1:1)*(o.flip?-1:1)){const a1=[mix(sh[0],el[0],.5),mix(sh[1],el[1],.5)],a2=[mix(sh[0],el[0],.78),mix(sh[1],el[1],.78)];limb(a1,a2,.28,.26,'#f7f3e2')}
  C.beginPath();C.arc(...go(el,a[0]+a[1],1.28),k.gang?.32:.23,0,7);C.fillStyle=k.gang||A.gang||A.da;C.fill();C.stroke();return ha};
 const torso=()=>{path([at(-shw,2.45),at(shw,2.45),at(shw*.93,1.2),at(hw+.05,-.12),at(-hw-.05,-.12),at(-shw*.93,1.2)],1);C.fillStyle=k.ao;C.fill();C.stroke();
  if(k.coat){path([at(-hw-.2,.3),at(hw+.2,.3),at(hw+.45,-2.2),at(-hw-.45,-2.2)],1);C.fillStyle=k.ao;C.fill();C.stroke();C.fillStyle='#f3f3f3';path([at(-.22,2.5),at(.22,2.5),at(0,1.9)],1);C.fill()}
  C.save();const c=at(0,1.35);C.translate(...c);C.rotate(rad(P.lean));if(o.flip)C.scale(-1,1);C.textAlign='center';C.fillStyle='#fff';
  if(back&&A.so){C.font='bold 1.15px Arial';C.fillText(A.so,0,.45);C.font='bold .3px Arial';C.fillText(A.ten||'',0,-.62)}else if(!back&&ai!=='ref'&&A.kit==='mu'&&!o.side){C.font='bold .3px Arial';C.fillText('Snapdragon',0,.15);C.fillStyle='#f2c71d';C.fillRect(.42,-.75,.24,.28)}C.restore()};
 const head=()=>{const n=at(0,2.45),hh=[n[0]+Math.sin(rad(P.lean+P.hd))*.95,n[1]-Math.cos(rad(P.lean+P.hd))*.95];limb(at(0,2.35),[mix(n[0],hh[0],.4),mix(n[1],hh[1],.4)],.27,.25,A.da);
  C.save();C.translate(hh[0],hh[1]);C.rotate(rad(P.lean+P.hd));const z=(o.dau||1.12)*(A.to||1);C.scale(z,z);dau(A,M,o);C.restore()};
 if(o.armsBack){arm(P.la,-1);arm(P.ra,1)}
 if(!o.noleg){leg(P.ll,-1);leg(P.rl,1)}
 if(!o.armsBack&&o.side)arm(P.la,-1);
 torso();if(o.arms1){arm(P.la,-1);arm(P.ra,1);head()}else{head();if(!o.armsBack){if(!o.side)arm(P.la,-1);arm(P.ra,1)}}
 if(o.after)o.after(at,go);
 C.restore();}
function dau(A,M,o){ const lx=M.look[0],ly=M.look[1],back=o.back&&!o.quay;C.lineWidth=.065;
 if(A.toc==='poc'){C.beginPath();C.ellipse(0,-.05,.74,.82,0,0,7);C.fillStyle='#5a3a25';C.fill();C.stroke()}
 // tai
 for(const s of[-1,1]){C.beginPath();C.ellipse(s*.58,.05,.13,.2,0,0,7);C.fillStyle=A.da;C.fill();C.stroke()}
 C.beginPath();C.ellipse(0,0,.58,.74,0,0,7);C.fillStyle=A.da;C.fill();C.stroke();
 const toc=c=>{C.fillStyle=c;C.fill();C.stroke()};
 if(back){C.beginPath();C.ellipse(0,-.12,.6,.68,0,0,7);if(A.toc!=='troc')toc(A.toc==='roe'?'#7a5232':A.toc==='poc'?'#5a3a25':'#2a211d');if(A.toc==='corn'){C.strokeStyle='#6b4a35';for(let i=-2;i<=2;i++){path([[i*.18,-.7],[i*.14,.5]]);C.stroke()}C.strokeStyle=INK}return}
 if(A.do){C.globalAlpha=.4;C.fillStyle='#e23';C.beginPath();C.ellipse(0,0,.55,.7,0,0,7);C.fill();C.globalAlpha=1}
 if(A.rau){C.beginPath();C.moveTo(-.57,.02);C.quadraticCurveTo(-.62,.72,0,.86);C.quadraticCurveTo(.62,.72,.57,.02);C.quadraticCurveTo(.42,.3,.3,.24);C.quadraticCurveTo(0,.16,-.3,.24);C.quadraticCurveTo(-.42,.3,-.57,.02);C.fillStyle=A.rau;C.fill();C.stroke()}
 // mắt
 for(const s of[-1,1]){const ex=s*.23+lx*.09,ey=-.1+ly*.07;C.beginPath();C.ellipse(ex,ey,.15,.13*Math.max(.12,M.lid),0,0,7);C.fillStyle='#fff';C.fill();C.stroke();if(M.lid>.25){C.beginPath();C.arc(ex+lx*.08,ey+ly*.06*M.lid,.055,0,7);C.fillStyle='#111';C.fill()}
  C.save();C.translate(ex,ey-.2-.07*Math.max(0,M.lid-1)*3);C.rotate(-s*M.brow*.5);C.beginPath();C.moveTo(-.17,0);C.lineTo(.17,-.02);C.lineWidth=.1;C.strokeStyle=A.may;C.stroke();C.restore();C.lineWidth=.065;C.strokeStyle=INK}
 // mũi
 C.beginPath();C.moveTo(lx*.12,-.05);C.lineTo(lx*.2+.07,.2);C.lineTo(lx*.12-.05,.22);C.stroke();
 // miệng
 const mx=lx*.1,my=.44;C.beginPath();const g=M.mo;
 if(M.m==='flat'){C.moveTo(mx-.17,my);C.lineTo(mx+.17,my);C.strokeStyle=A.rau?'#e7a98f':INK;C.lineWidth=.08;C.stroke()}
 else if(M.m==='smirk'){C.moveTo(mx-.16,my+.03);C.quadraticCurveTo(mx+.05,my+.08,mx+.25,my-.1);C.strokeStyle=A.rau?'#f0b9a0':INK;C.lineWidth=.09;C.stroke()}
 else if(M.m==='sad'){C.moveTo(mx-.18,my+.07);C.quadraticCurveTo(mx,my-.08,mx+.18,my+.07);C.strokeStyle=A.rau?'#f0b9a0':INK;C.lineWidth=.08;C.stroke()}
 else if(M.m==='grin'){C.moveTo(mx-.3,my-.1);C.quadraticCurveTo(mx,my+.1+g*.5,mx+.3,my-.1);C.closePath();C.fillStyle='#fff';C.fill();C.stroke()}
 else {C.ellipse(mx,my+.02,M.m==='o'?.12:.23,.08+g*.24,0,0,7);C.fillStyle='#5d1a1c';C.fill();C.stroke();if(M.m==='het'){C.fillStyle='#fff';C.fillRect(mx-.16,my-.05-g*.2,.32,.08)}}
 C.lineWidth=.065;C.strokeStyle=INK;
 // tóc
 C.beginPath();
 if(A.toc==='bru'){C.moveTo(-.6,-.1);C.quadraticCurveTo(-.68,-.75,-.25,-.92);C.lineTo(-.1,-1.02);C.lineTo(.1,-.94);C.lineTo(.3,-1);C.quadraticCurveTo(.7,-.8,.6,-.1);C.quadraticCurveTo(.5,-.45,.3,-.5);C.quadraticCurveTo(-.1,-.62,-.45,-.42);C.closePath();toc('#2a211d')}
 if(A.toc==='mag'){C.moveTo(-.6,-.12);C.quadraticCurveTo(-.7,-.95,0,-.9);C.quadraticCurveTo(.7,-.95,.6,-.12);C.lineTo(.45,-.4);C.lineTo(-.4,-.36);C.closePath();toc('#33251d')}
 if(A.toc==='roe'){C.moveTo(-.6,-.15);C.quadraticCurveTo(-.66,-.8,-.3,-.88);C.lineTo(-.1,-1.02);C.lineTo(.05,-.9);C.lineTo(.3,-1.02);C.quadraticCurveTo(.68,-.7,.6,-.15);C.lineTo(.42,-.48);C.lineTo(-.42,-.45);C.closePath();toc('#7a5232')}
 if(A.toc==='poc'){C.moveTo(-.66,.15);C.quadraticCurveTo(-.78,-.95,.05,-.95);C.quadraticCurveTo(.8,-.9,.66,.15);C.quadraticCurveTo(.55,-.3,.2,-.52);C.quadraticCurveTo(-.2,-.28,-.5,-.25);C.closePath();toc('#5a3a25')}
 if(A.toc==='cat'){C.moveTo(-.57,-.2);C.quadraticCurveTo(-.5,-.78,0,-.78);C.quadraticCurveTo(.5,-.78,.57,-.2);C.quadraticCurveTo(0,-.72,-.57,-.2);toc('#4a3a30')}
 if(A.toc==='flat'||A.toc==='xoan'){C.moveTo(-.6,-.15);C.lineTo(-.58,-.8);C.quadraticCurveTo(0,A.toc==='xoan'?-1.1:-.95,.58,-.8);C.lineTo(.6,-.15);C.lineTo(.45,-.45);C.lineTo(-.45,-.45);C.closePath();toc('#17120f')}
 if(A.toc==='corn'){C.moveTo(-.59,-.12);C.quadraticCurveTo(-.6,-.82,0,-.82);C.quadraticCurveTo(.6,-.82,.59,-.12);C.quadraticCurveTo(.4,-.5,0,-.52);C.quadraticCurveTo(-.4,-.5,-.59,-.12);toc('#1d1613');C.strokeStyle='#8a6043';C.lineWidth=.04;for(let i=-2;i<=2;i++){path([[i*.19,-.5],[i*.13,-.8]]);C.stroke()}C.strokeStyle=INK;C.lineWidth=.065}
 if(A.ria){C.beginPath();C.moveTo(mx-.18,.33);C.lineTo(mx+.18,.33);C.lineWidth=.05;C.stroke();C.beginPath();C.arc(mx,.68,.06,0,7);C.fillStyle='#1d1613';C.fill()}
 if(M.mo2){}
 if(M.mohoi){C.fillStyle='#7fc8ee';for(const q of[[-.62,-.35],[.66,-.2],[.6,.25]]){C.beginPath();C.ellipse(q[0],q[1]+M.mohoi*.15,.07,.12,0,0,7);C.fill();C.stroke()}}
}
function bong(x,y,r,q=0){C.save();C.translate(x,y);C.rotate(q);C.beginPath();C.arc(0,0,r,0,7);C.fillStyle='#ffe11f';C.fill();C.strokeStyle=INK;C.lineWidth=Math.max(1.4,r*.12);C.stroke();C.fillStyle='#c22';C.beginPath();C.moveTo(-r*.1,-r*.7);C.lineTo(r*.5,-r*.1);C.lineTo(0,r*.1);C.fill();C.fillStyle='#333';C.beginPath();C.arc(-r*.4,r*.35,r*.2,0,7);C.fill();C.restore()}
function khan(y0,y1,t=0,vui=0,mau){C.fillStyle='#5b5f70';C.fillRect(0,y0,W,y1-y0);SEED=77;const n=Math.floor((y1-y0)*W/420);for(let i=0;i<n;i++){const x=rnd()*W,y=y0+rnd()*(y1-y0),c=rnd(),j=vui*Math.abs(Math.sin(t*9+i))*9;C.fillStyle=mau?(c<.75?mau:'#ddd'):c<.42?'#c8504a':c<.6?'#d9d2c4':c<.8?'#39405a':'#b98d6c';C.beginPath();C.arc(x,y-j,7,0,7);C.fill();C.fillStyle='#e2b796';C.beginPath();C.arc(x,y-9-j,4,0,7);C.fill()}}
function bien(y0,h,ch){C.fillStyle='#cf2a2a';C.fillRect(0,y0,W,h);C.fillStyle='#fff';C.font=`bold ${h*.5}px Arial`;C.textAlign='left';C.fillText(ch,14,y0+h*.68)}
function co(y0){const g=['#79bb4d','#6fb045'];C.fillStyle=g[0];C.fillRect(0,y0,W,H-y0);let y=y0,h=(H-y0)*.06,i=0;while(y<H){if(i++%2){C.fillStyle=g[1];C.fillRect(0,y,W,h)}y+=h;h*=1.32}}
function vach(l,w=4){C.strokeStyle='#fff';C.lineWidth=w;C.lineCap='round';l.forEach(p=>{path(p);C.stroke()})}
// khung thành nhìn từ sân: cột trước (x0,x1), xà y0, đất y1, chiều sâu lùi vào (dx,dy)
function gon(x0,x1,y0,y1,ph=.12,rung=0){const w=x1-x0,h=y1-y0,ix=w*ph*.4,iy=h*.16;C.strokeStyle='rgba(255,255,255,.75)';C.lineWidth=1.1;const n=16,m=9;for(let i=0;i<=n;i++){const x=x0+w*i/n,xx=x0+ix+(w-2*ix)*i/n;path([[x,y0],[xx,y0+iy],[xx+Math.sin(i+rung)*rung,y1-iy*.35]]);C.stroke()}for(let j=0;j<=m;j++){const y=y0+iy+(h-iy*1.35)*j/m;path([[x0,y0+(h)*j/m],[x0+ix,y],[x1-ix,y+Math.sin(j)*rung],[x1,y0+h*j/m]]);C.stroke()}
 for(const[wd,c]of[[9,INK],[6,'#fff']]){C.strokeStyle=c;C.lineWidth=wd;path([[x0,y1],[x0,y0],[x1,y0],[x1,y1]]);C.stroke()}}
