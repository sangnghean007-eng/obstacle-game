// Phác thảo có mốc giây, vẽ từ lam-lai/bang-tran-that.md
const CH=(t,y,s=52,c='#fff')=>{C.save();C.font=`900 ${s}px Arial`;C.textAlign='center';C.lineJoin='round';C.lineWidth=s*.2;C.strokeStyle='#14161c';C.strokeText(t,W/2,y);C.fillStyle=c;C.fillText(t,W/2,y);C.restore()};
const TEN=(t,x,y)=>{C.save();C.font='800 22px Arial';C.textAlign='center';C.lineJoin='round';C.lineWidth=6;C.strokeStyle='#14161c';C.strokeText(t,x,y);C.fillStyle='#ffe11f';C.fillText(t,x,y);C.restore()};
const troi=(y=330)=>{C.fillStyle='#8aa0bd';C.fillRect(0,0,W,y)};
const run=(p,side=1)=>{const s=Math.sin(p*2*Math.PI),c=Math.cos(p*2*Math.PI);return{lean:14*side,ll:[side*s*42,-side*(22+34*Math.max(0,c))],rl:[-side*s*42,-side*(22+34*Math.max(0,-c))],la:[-side*s*48,side*75],ra:[side*s*48,side*75],y:-Math.abs(c)*.15}};
const sit={hip:.35,ll:[70,-60],rl:[95,-75]};
function bang(t,k){ // k: 0 dưới, 1 trên
 C.fillStyle='#20242e';C.fillRect(0,0,W,H);khan(640,960,t,0);C.fillStyle='#0c0e14';C.fillRect(34,150,472,430);C.strokeStyle='#555';C.lineWidth=8;C.strokeRect(34,150,472,430);
 const the=(y,c,n,h,g)=>{C.fillStyle=c;C.fillRect(56,y,428,120);C.fillStyle='#fff';C.font='900 40px Arial';C.textAlign='left';C.font='900 38px Arial';C.fillText(n,150,y+56);C.font='800 28px Arial';C.fillText('17 PTS',150,y+98);C.fillStyle='#ffe11f';C.fillText('GD '+g,300,y+98);C.fillStyle='#fff';C.font='900 56px Arial';C.fillText(h,70,y+80)};
 const yM=mix(400,200,k),yS=mix(200,400,k);the(yS,NA,'SUNDERLAND',k>.5?'16':'15',k>.03?'-11':'-10');the(yM,DO,'MAN UNITED',k>.5?'15':'16',k>.03?'-10':'-11')}
function ve(T){const c=CANH.find(s=>T>=s[0]&&T<s[0]+s[1])||CANH[CANH.length-1];C.save();C.clearRect(0,0,W,H);c[3](Math.min(T-c[0],c[1]));C.restore();
 C.save();C.fillStyle='rgba(255,255,255,.10)';C.fillRect(0,0,W,H);C.fillStyle='#fff';C.fillRect(0,0,W,30);C.fillStyle='#111';C.font='bold 17px Arial';C.textAlign='left';C.fillText(`PHÁC THẢO   cảnh ${c[2]}   ${(T+DAU).toFixed(1)} s`,10,21);C.restore()}
