// Draws every caption (3 sizes for a short pop) and the thumbnail. node cards.js <workdir with shot1.png> [captions-long.json]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const W=process.argv[2],caps=JSON.parse(fs.readFileSync(path.join(__dirname,process.argv[3]||'captions.json')));
const font='data:font/woff2;base64,'+fs.readFileSync(path.join(__dirname,'../../fonts/bangers.woff2')).toString('base64');
const css=`<style>@font-face{font-family:B;src:url(${font})}*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:B}
.c{position:absolute;transform:translate(-50%,-50%);text-align:center;white-space:nowrap;line-height:1.02;letter-spacing:.02em;paint-order:stroke;-webkit-text-stroke:.17em #111;filter:drop-shadow(0 8px 0 rgba(0,0,0,.45))}
.c span{padding:.02em .22em}.bg{border-radius:18px;-webkit-text-stroke:0;padding:.04em .1em}</style>`;
const html=(c,k)=>`<div class="c ${c.bg?'bg':''}" style="left:${c.x||540}px;top:${c.y}px;font-size:${c.size*k}px;color:${c.c};${c.bg?`background:${c.bg}`:''}">${c.text.split('|').map(t=>`<span>${t}</span>`).join('<br>')}</div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const c of caps)for(const [i,k] of (c.still?[1]:[.8,1.1,1]).entries()){await p.setContent(css+html(c,k));await p.evaluate(()=>document.fonts.load('50px B'));
  const r=await p.evaluate(()=>{const q=document.querySelector('.c').getBoundingClientRect();return [q.left,q.right,q.top,q.bottom]});if(r[0]<20||r[1]>1060)console.log('WIDE',c.id,k,r.map(Math.round));
  await p.screenshot({path:`${W}/cap_${c.id}_${i}.png`,omitBackground:true})}
 const im=f=>'data:image/png;base64,'+fs.readFileSync(`${W}/${f}`).toString('base64');
 await p.setContent(css+`<img src="${im('shot1.png')}" style="position:absolute;width:1080px">
 <img src="${im('loew.png')}" style="position:absolute;left:-40px;top:1190px;height:860px;transform:scaleX(-1)"><img src="${im('muller.png')}" style="position:absolute;left:500px;top:1210px;height:840px">`
 +html({y:178,size:74,c:'#ffffff',bg:'#d4202c',text:'BRAZIL 1-7 GERMANY'},1)+html({y:375,size:146,c:'#ffe14a',text:'HE MISSED|THE MEETING'},1));
 await p.evaluate(()=>document.fonts.load('50px B'));await p.waitForTimeout(200);await p.screenshot({path:`${W}/thumb.png`});await b.close()})()
