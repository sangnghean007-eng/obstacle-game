// Whole painted figures on one skinned mesh: the drawing is never cut into limbs, so neck, shoulders and hips stay one piece.
// Bones come from FIG[name]; weights follow the distance walked inside the figure, so an arm never drags the hip beside it.
const PAD=60, STEP=18, D=Math.PI/180;
const W=1080,H=1920; let gl,P;
const VS=`#version 300 es
in vec2 p;in vec2 t;out vec2 uv;out vec2 sp;uniform vec4 cam;uniform vec2 off;void main(){uv=t;vec2 s=(p-cam.xy)*cam.z+vec2(${W/2}.,${H/2}.)+off;sp=s;gl_Position=vec4(s.x/${W/2}.-1.,1.-s.y/${H/2}.,0,1);}`;
const FS=`#version 300 es
precision highp float;in vec2 uv;in vec2 sp;out vec4 o;uniform sampler2D tx;uniform vec4 tint;uniform vec3 mul;uniform float flat_,lod;uniform vec4 lite;uniform vec3 liteC;
void main(){vec4 c=textureLod(tx,uv,lod);if(flat_>.5){o=vec4(tint.rgb*tint.a*c.a,tint.a*c.a);return;}
float d=length((sp-lite.xy)/lite.z);vec3 L=mul+liteC*lite.w*exp(-d*d);vec3 q=c.a>0.?c.rgb*L/c.a:vec3(0);q=mix(q,.78+.22*(1.-exp(-(q-.78)/.22)),step(.78,q)*step(1.02,max(L.r,L.g)));o=vec4(q*c.a,c.a)*tint.a;}`;
function init(cv){gl=cv.getContext('webgl2',{alpha:false,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:true});
 const sh=(t,s)=>{const q=gl.createShader(t);gl.shaderSource(q,s);gl.compileShader(q);if(!gl.getShaderParameter(q,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(q);return q};
 const p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,VS));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(p,0,'p');gl.bindAttribLocation(p,1,'t');gl.linkProgram(p);gl.useProgram(p);
 P={p,u:Object.fromEntries(['cam','off','tx','tint','mul','flat_','lod','lite','liteC'].map(n=>[n,gl.getUniformLocation(p,n)])),b:gl.createBuffer(),t:gl.createBuffer(),i:gl.createBuffer()};
 gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.enableVertexAttribArray(0);gl.enableVertexAttribArray(1);}
function tex(src){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src);gl.generateMipmap(gl.TEXTURE_2D);
 for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return t}
const img=u=>new Promise((r,j)=>{const i=new Image;i.onload=()=>r(i);i.onerror=()=>j(u);i.src=u});
let CAM={x:540,y:960,z:1},LIT={mul:[1,1,1],lite:[0,0,1,0],liteC:[1,1,1]};
function mesh(t,pos,uv,idx,o={}){const u=P.u;gl.bindTexture(gl.TEXTURE_2D,t);gl.uniform4f(u.cam,CAM.x,CAM.y,CAM.z,0);gl.uniform2f(u.off,...(o.off||[0,0]));gl.uniform4f(u.tint,...(o.tint||[0,0,0,o.a??1]));gl.uniform1f(u.flat_,o.tint?1:0);gl.uniform1f(u.lod,o.lod??Math.max(0,Math.log2(1/(CAM.z*(o.s||1)))-.35));
 const L={...LIT,...(o.lit||{})};gl.uniform3f(u.mul,...L.mul);gl.uniform4f(u.lite,...L.lite);gl.uniform3f(u.liteC,...L.liteC);
 gl.bindBuffer(gl.ARRAY_BUFFER,P.b);gl.bufferData(gl.ARRAY_BUFFER,pos,gl.STREAM_DRAW);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,P.t);gl.bufferData(gl.ARRAY_BUFFER,uv,gl.STREAM_DRAW);gl.vertexAttribPointer(1,2,gl.FLOAT,false,0,0);
 gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,P.i);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,idx,gl.STREAM_DRAW);gl.drawElements(gl.TRIANGLES,idx.length,gl.UNSIGNED_INT,0)}
const quad=(t,x,y,w,h,o)=>mesh(t,new Float32Array([x,y,x+w,y,x,y+h,x+w,y+h]),new Float32Array([0,0,1,0,0,1,1,1]),new Uint32Array([0,1,2,1,3,2]),o);
const quad4=(t,q,o)=>{const n=8,p=[],u=[],ix=[];for(let j=0;j<=n;j++)for(let i=0;i<=n;i++){const a=i/n,b=j/n;p.push((q[0]*(1-a)+q[2]*a)*(1-b)+(q[6]*(1-a)+q[4]*a)*b,(q[1]*(1-a)+q[3]*a)*(1-b)+(q[7]*(1-a)+q[5]*a)*b);u.push(a,b);if(i<n&&j<n){const k=j*(n+1)+i;ix.push(k,k+1,k+n+1,k+1,k+n+2,k+n+1)}}mesh(t,new Float32Array(p),new Float32Array(u),new Uint32Array(ix),o)};
// bone: [name, parent, joint x, y, end x, y, half width]
function rig(J){const B=[],a=(n,p,j,e,r)=>j&&B.push({n,p:B.findIndex(b=>b.n===p),j,e,r});
 a('pel',null,J.pel,[J.pel[0],J.pel[1]+70],90);a('ch','pel',J.pel,J.ch,120);a('nk','ch',J.ch,J.nk,70);a('hd','nk',J.nk,J.top,190);
 for(const s of'LR'){const A=J['a'+s],G=J['l'+s];if(A){a('ua'+s,'ch',A[0],A[1],46);a('fa'+s,'ua'+s,A[1],A[2],34)}if(G){a('th'+s,'pel',G[0],G[1],62);a('sh'+s,'th'+s,G[1],G[2],42);a('ft'+s,'sh'+s,G[2],G[3],36)}}return B}
function weigh(im,B){const w=im.width,h=im.height,c=document.createElement('canvas');const nx=Math.ceil(w/STEP)+1,ny=Math.ceil(h/STEP)+1;c.width=nx;c.height=ny;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,-.5,-.5,w/STEP,h/STEP);const A=x.getImageData(0,0,nx,ny).data,on=new Uint8Array(nx*ny);for(let i=0;i<nx*ny;i++)on[i]=A[i*4+3]>40?1:0;
 const seg=(px,py,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((px-a[0])*dx+(py-a[1])*dy)/(dx*dx+dy*dy+1e-6)));return Math.hypot(px-a[0]-t*dx,py-a[1]-t*dy)};
 const N=nx*ny,dist=B.map(b=>{const d=new Float32Array(N).fill(1e9),bk=[];const push=(i,v)=>{const k=v/6|0;(bk[k]??=[]).push(i)};
  for(let i=0;i<N;i++)if(on[i]){const v=seg((i%nx)*STEP,(i/nx|0)*STEP,b.j,b.e);if(v<STEP*1.1){d[i]=v;push(i,v)}}
  for(let k=0;k<bk.length;k++){const l=bk[k];if(!l)continue;for(let q=0;q<l.length;q++){const i=l[q];if((d[i]/6|0)<k)continue;const X=i%nx,Y=i/nx|0;for(let a=-1;a<2;a++)for(let e=-1;e<2;e++){if(!a&&!e)continue;const xx=X+a,yy=Y+e;if(xx<0||yy<0||xx>=nx||yy>=ny)continue;const n=yy*nx+xx;if(!on[n])continue;const v=d[i]+STEP*Math.hypot(a,e);if(v<d[n]-.01){d[n]=v;push(n,v)}}}}
  return d});
 const Wt=new Float32Array(N*B.length);for(let i=0;i<N;i++){let s=0;const e=B.map((b,k)=>{let v=dist[k][i];if(v>1e8)v=seg((i%nx)*STEP,(i/nx|0)*STEP,b.j,b.e)+400;return Math.max(0,v-b.r*.6)+4});const m=Math.min(...e);const q=e.map(v=>Math.pow(m/v,3.2)*Math.exp(-(v-m)/55));s=q.reduce((a,b)=>a+b);q.forEach((v,k)=>Wt[i*B.length+k]=v/s)}
 const use=new Uint8Array(N);for(let i=0;i<N;i++)if(on[i])for(let a=-2;a<3;a++)for(let e=-2;e<3;e++){const X=i%nx+a,Y=(i/nx|0)+e;if(X>=0&&Y>=0&&X<nx&&Y<ny)use[Y*nx+X]=1}
 const rest=new Float32Array(N*2),uv=new Float32Array(N*2),ix=[];for(let i=0;i<N;i++){rest[2*i]=(i%nx)*STEP;rest[2*i+1]=(i/nx|0)*STEP;uv[2*i]=rest[2*i]/w;uv[2*i+1]=rest[2*i+1]/h}
 for(let y=0;y<ny-1;y++)for(let X=0;X<nx-1;X++){const k=y*nx+X;if(use[k]||use[k+1]||use[k+nx]||use[k+nx+1])ix.push(k,k+1,k+nx,k+1,k+nx+1,k+nx)}
 return{rest,uv,ix:new Uint32Array(ix),Wt,N}}
class Fig{
 static async load(name,J,faces){const f=new Fig;const q=J=>Array.isArray(J)?Array.isArray(J[0])?J.map(q):[J[0],J[1]+PAD]:J;f.J=Object.fromEntries(Object.entries(J).map(([k,v])=>[k,q(v)]));f.B=rig(f.J);const b=await img(`../ai/who/${name}_body.png`);f.w=b.width;f.h=b.height;f.body=tex(b);f.face={};let calm;for(const n of faces){const i=await img(`../ai/who/${name}_${n}.png`);f.face[n]=tex(i);calm??=i}
  const u=document.createElement('canvas');u.width=b.width;u.height=b.height;const x=u.getContext('2d');x.drawImage(b,0,0);x.drawImage(calm,0,0);f.m=weigh(u,f.B);f.pos=new Float32Array(f.m.N*2);f.hpos=new Float32Array(f.m.N*2);f.foot=f.J.foot?f.J.foot[1]:Math.max(...['lL','lR'].filter(k=>f.J[k]).map(k=>f.J[k][3][1]));return f}
 // p: {x,y,s,flip, px,py (pelvis shift, feet stay), lean, ch,nk,hd (angles), uaL,faL,..., yaw,nod, sq, run:{thL..}} ; world position of the middle between the feet
 pose(p){const M=[],B=this.B,A=(o)=>o||0;
  for(const b of B){let a=A(p[b.n]);const j=b.j;const R=(m,a,c,dx=0,dy=0)=>{const C=Math.cos(a*D),S=Math.sin(a*D);const n=[C,S,-S,C,c[0]-C*c[0]+S*c[1]+dx,c[1]-S*c[0]-C*c[1]+dy];return[m[0]*n[0]+m[2]*n[1],m[1]*n[0]+m[3]*n[1],m[0]*n[2]+m[2]*n[3],m[1]*n[2]+m[3]*n[3],m[0]*n[4]+m[2]*n[5]+m[4],m[1]*n[4]+m[3]*n[5]+m[5]]};
   const pm=b.p<0?[1,0,0,1,0,0]:M[b.p];M.push(b.p<0?R(pm,a,j,A(p.px),A(p.py)):R(pm,a,j))}
  const at=(m,q)=>[m[0]*q[0]+m[2]*q[1]+m[4],m[1]*q[0]+m[3]*q[1]+m[5]];
  if(!p.fk)for(const s of'LR'){const g=this.J['l'+s];if(!g)continue;const it=B.findIndex(b=>b.n==='th'+s),off=(p['f'+s]||[0,0,0]);const hip=at(M[0],g[0]),tg=[g[2][0]+off[0],g[2][1]+off[1]];const l1=Math.hypot(g[1][0]-g[0][0],g[1][1]-g[0][1]),l2=Math.hypot(g[2][0]-g[1][0],g[2][1]-g[1][1]);let dx=tg[0]-hip[0],dy=tg[1]-hip[1],d=Math.min(Math.hypot(dx,dy),(l1+l2)*.9995);const side=Math.sign((g[2][0]-g[0][0])*(g[1][1]-g[0][1])-(g[2][1]-g[0][1])*(g[1][0]-g[0][0]))||1;const base=Math.atan2(dy,dx),c1=Math.acos(Math.max(-1,Math.min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))));const t1=base+side*c1,k=[hip[0]+l1*Math.cos(t1),hip[1]+l1*Math.sin(t1)],an=[hip[0]+d*Math.cos(base),hip[1]+d*Math.sin(base)],t2=Math.atan2(an[1]-k[1],an[0]-k[0]);
    const mk=(a,from,to)=>{const C=Math.cos(a),S=Math.sin(a);return[C,S,-S,C,to[0]-C*from[0]+S*from[1],to[1]-S*from[0]-C*from[1]]};M[it]=mk(t1-Math.atan2(g[1][1]-g[0][1],g[1][0]-g[0][0]),g[0],hip);M[it+1]=mk(t2-Math.atan2(g[2][1]-g[1][1],g[2][0]-g[1][0]),g[1],k);M[it+2]=mk((off[2]||0)*D,g[2],an)}
  const{rest,Wt,N}=this.m,n=B.length,hx=(this.J.nk[0]*.35+this.J.top[0]*.65),hy=(this.J.nk[1]+this.J.top[1])/2,ih=B.findIndex(b=>b.n==='hd'),ic=1,yaw=A(p.yaw),nod=A(p.nod),cy=A(p.cyaw);
  const cx=this.J.ch[0],cyy=(this.J.ch[1]+this.J.pel[1])/2;const s=p.s||1,fl=p.flip?-1:1,mid=p.mid??(this.J.foot?this.J.foot[0]:(this.J.lL[3][0]+this.J.lR[3][0])/2),sq=p.sq||0,sx=s*(1-sq*.6)*fl,sy=s*(1+sq);
  const mv=(x,y,q)=>[p.x+(q[0]-mid)*sx,p.y+(q[1]-this.foot)*sy];
  for(let i=0;i<N;i++){let x=rest[2*i],y=rest[2*i+1];const k=i*n;
   const hdep=Math.sqrt(Math.max(0,1-((x-hx)/230)**2-((y-hy)/300)**2)),cdep=Math.sqrt(Math.max(0,1-((x-cx)/210)**2-((y-cyy)/420)**2));const wh=Wt[k+ih],wc=Wt[k+ic];
   const X=x+yaw*hdep*wh+cy*cdep*wc,Y=y+nod*hdep*wh;let a=0,b=0;for(let j=0;j<n;j++){const w=Wt[k+j];if(w<.002)continue;const m=M[j];a+=w*(m[0]*X+m[2]*Y+m[4]);b+=w*(m[1]*X+m[3]*Y+m[5])}
   [this.pos[2*i],this.pos[2*i+1]]=mv(0,0,[a,b]);const hd=Math.sqrt(Math.max(0,1-((x-hx)/230)**2-((y-hy)/300)**2));const tc=p.turn?Math.cos(p.turn*Math.PI):1,ax=this.J.ax?this.J.ax[0]:hx;const q=at(M[ih],[ax+(x+yaw*hd-ax)*(Math.abs(tc)<.3?.3*(tc<0?-1:1):tc),y+nod*hd]);[this.hpos[2*i],this.hpos[2*i+1]]=mv(0,0,q)}
  this.M=M;this.map=q=>mv(0,0,q);this.s=s;return this}
 draw(face,o={}){const m=this.m;o={s:this.s,...o};mesh(this.body,this.pos,m.uv,m.ix,o);mesh(this.face[face]||this.face.calm,this.hpos,m.uv,m.ix,o)}
 // shadow thrown on the floor: the same figure, squashed flat and leaning away from the lamp
 shadow(yf,k=.16,sh=.35,a=.38){const n=this.m.N,q=new Float32Array(n*2);for(let i=0;i<n;i++){const d=yf-this.pos[2*i+1];q[2*i]=this.pos[2*i]+d*sh;q[2*i+1]=yf-d*k*-1}mesh(this.body,q,this.m.uv,this.m.ix,{tint:[.03,.04,.07,a],lod:3.4});for(let i=0;i<n;i++){const d=yf-this.hpos[2*i+1];q[2*i]=this.hpos[2*i]+d*sh;q[2*i+1]=yf+d*k}mesh(this.face.calm,q,this.m.uv,this.m.ix,{tint:[.03,.04,.07,a],lod:3.4})}
}
const FIG={
 k:{foot:[270,1340],nk:[290,400],top:[360,30],pel:[260,1000],ch:[270,520]},
 s:{foot:[470,1240],nk:[540,420],top:[600,40],pel:[440,950],ch:[500,500],aL:[[350,510],[240,550],[60,550]],aR:[[720,550],[860,610],[1110,650]]},
 p:{nk:[420,420],top:[380,40],pel:[480,780],ch:[450,500],aL:[[285,500],[200,640],[40,700]],aR:[[620,480],[740,590],[850,720]],lL:[[420,780],[280,830],[370,1060],[350,1180]],lR:[[570,830],[645,990],[755,1220],[700,1330]]},
 h:{nk:[610,540],top:[590,50],pel:[640,1000],ch:[640,620],aL:[[470,610],[270,690],[70,660]],aR:[[800,590],[900,690],[1080,760]],lL:[[540,1080],[405,1240],[290,1470],[180,1560]],lR:[[730,1080],[800,1230],[935,1480],[950,1590]]},
 m:{nk:[480,440],top:[400,50],pel:[560,870],ch:[540,520],aL:[[300,560],[230,700],[60,840]],aR:[[700,540],[800,740],[950,800]],lL:[[430,900],[400,1050],[455,1310],[370,1400]],lR:[[610,920],[510,1060],[590,1330],[540,1440]]},
 r:{nk:[425,480],top:[370,40],pel:[540,920],ch:[480,580],aL:[[280,580],[230,740],[70,660]],aR:[[620,560],[740,690],[820,840]],lL:[[450,960],[240,1040],[220,1370],[100,1450]],lR:[[600,1000],[720,1160],[960,1130],[1060,1260]]},
 w:{nk:[510,430],top:[560,40],pel:[500,890],ch:[510,520],aL:[[320,440],[220,270],[110,90]],aR:[[670,440],[830,330],[990,200]],lL:[[400,960],[330,1130],[270,1400],[200,1530]],lR:[[600,980],[720,1110],[860,1370],[900,1510]]},
 l:{nk:[580,480],top:[600,40],pel:[580,970],ch:[580,580],aL:[[390,520],[250,420],[90,180]],aR:[[770,520],[940,460],[1180,230]],lL:[[480,1080],[400,1380],[330,1690],[220,1790]],lR:[[700,1080],[780,1380],[890,1690],[910,1810]]},
 lx:{nk:[300,490],top:[310,40],pel:[280,970],ch:[290,600],lL:[[200,1080],[230,1400],[270,1720],[150,1800]],lR:[[360,1080],[390,1400],[400,1730],[410,1850]]}};
