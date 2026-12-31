// node ve.js <phan1|phan2|phan3> <thư mục ra> to            -> hai hình mỗi cảnh
// node ve.js <phan1> <thư mục ra> phim 24 <dài giây> 0/4    -> khung hình, chia 4 tiến trình
const {chromium}=require('playwright'),fs=require('fs'),d=__dirname,[,,ph,out,mode='to',fps0,dai0,ik]=process.argv,fps=+fps0||24;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:540,height:960}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.setContent('<canvas id=c width=720 height=1280></canvas>');await p.addScriptTag({content:['nguoi','chung',ph].map(f=>fs.readFileSync(`${d}/${f}.js`,'utf8')).join('\n')+';C=document.getElementById("c").getContext("2d");C.scale(4/3,4/3);window.shot=T=>{ve(T);return document.getElementById("c").toDataURL("image/jpeg",.92)};window.DS=CANH.map(c=>[c[0],c[1],c[2]]);'});
const ds=await p.evaluate(()=>DS);fs.mkdirSync(out,{recursive:true});let l=[];if(mode==='to')ds.forEach(c=>l.push([c[2],c[0]+c[1]*.3],[c[2]+'z',c[0]+c[1]*.92]));else{const n=Math.round(+dai0*fps),[i,k]=(ik||'0/1').split('/').map(Number);for(let f=0;f<n;f++)if(f%k===i)l.push([String(f).padStart(5,'0'),f/fps])}
for(const[n,T]of l){const u=await p.evaluate(T=>shot(T),T);fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from(u.split(',')[1],'base64'))}await b.close()})();
