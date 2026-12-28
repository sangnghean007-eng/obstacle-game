const {chromium}=require('playwright');
const F='/home/user/obstacle-game/funny-football/toon2/fonts/';
const pc=(x,y,s)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-9,-46h18l-4,28h24l0,-10h6v36h-6v-10h-24v42l6,14h-22l6,-14v-42h-24v10h-6v-36h6v10h24z" fill="#c8102e" stroke="#d9b45a" stroke-width="3"/><path d="M-22,-22h44v26q0,20 -22,28q-22,-8 -22,-28z" fill="#c8102e" stroke="#d9b45a" stroke-width="3"/><path d="M-13,-14h26v17q0,12 -13,18q-13,-6 -13,-18z" fill="#fff"/>${[[0,-7],[0,3],[0,13],[-8,3],[8,3]].map(p=>`<path d="M${p[0]-3},${p[1]-3}h6v4q0,3 -3,4q-3,-1 -3,-4z" fill="#1b3f8b"/>`).join('')}</g>`;
const ec=(x,y,s)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-26,-32q13,6 26,-4q13,10 26,4v34q0,24 -26,36q-26,-12 -26,-36z" fill="#fff" stroke="#14234f" stroke-width="4"/>${[-18,-2,14].map((q,i)=>`<path d="M${-17+i*1.5},${q+5}q3,-9 12,-7q8,2 13,-3l5,-4l3,4l-4,3l3,5l-6,-2l-3,6l-4,-5l-7,1l-2,5l-4,-4z" fill="#2459b8"/>`).join('')}${[[-20,-22],[0,-26],[20,-22],[-21,0],[21,0],[-13,16],[13,16],[0,26]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="2.6" fill="#d0202f"/>`).join('')}<path d="M0,-52l3,8l8,1l-6,6l2,8l-7,-4l-7,4l2,-8l-6,-6l8,-1z" fill="#d9a520"/></g>`;
const sw=(x,y,s,c,f=1)=>`<path transform="translate(${x},${y}) scale(${s*f},${s})" d="M-40,4 C-52,22 -40,34 -14,24 L52,-14 L-14,10 C-34,16 -42,14 -40,4z" fill="${c}"/>`;
const um=(x,y,s,c)=>`<g transform="translate(${x},${y}) scale(${s})" fill="none" stroke="${c}" stroke-width="5"><path d="M-34,0L0,-15L34,0L0,15z"/><path d="M-17,0L0,-7L17,0L0,7z"/></g>`;
const tx=(t,x,y,h,c,o='')=>`<text x="${x}" y="${y}" font-size="${h}" text-anchor="middle" fill="${c}" ${o}>${t}</text>`;
// shirt atlas 3072x1024 : front | back | sleeves (top half = player's left arm, bottom = right)
const P={
 porshirt:`<rect width="3072" height="1024" fill="#7d1022"/>
  <path d="M384,40 C364,200 330,300 236,410 C262,640 262,800 250,1024" fill="none" stroke="#c79a3c" stroke-width="5"/><path d="M640,40 C660,200 694,300 788,410 C762,640 762,800 774,1024" fill="none" stroke="#c79a3c" stroke-width="5"/>
  ${sw(400,340,.95,'#e0b64a')}${pc(622,330,1.35)}<g font-family="N">${tx('17',512,610,190,'#e0b64a')}</g>
  <g font-family="N">${tx('RONALDO',1536,330,86,'#e0b64a','letter-spacing="4"')}${tx('17',1536,720,390,'#e0b64a')}</g>
  <rect x="2048" y="428" width="1024" height="84" fill="#0c6b3c"/><rect x="2048" y="940" width="1024" height="84" fill="#0c6b3c"/><rect x="2048" y="418" width="1024" height="10" fill="#c79a3c"/><rect x="2048" y="930" width="1024" height="10" fill="#c79a3c"/>`,
 engshirt:`<rect width="3072" height="1024" fill="#f4f5f7"/>
  <path d="M212,60h52v360h-52z M100,170h250v50h-250z" fill="#cf1126" opacity="0"/>
  ${um(400,345,1.05,'#14234f')}${ec(622,345,1.35)}<g font-family="N">${tx('9',512,610,190,'#14234f')}</g>
  <g font-family="N">${tx('ROONEY',1536,330,90,'#14234f','letter-spacing="6"')}${tx('9',1536,720,400,'#14234f')}</g>
  <g fill="#cf1126"><path d="M262,60h50v235h-50z"/><path d="M185,170h204v46h-204z"/></g>
  <rect x="2048" y="490" width="1024" height="22" fill="#cf1126"/><rect x="2048" y="1002" width="1024" height="22" fill="#cf1126"/>`,
 porshorts:`<rect width="2048" height="1024" fill="#7d1022"/><g font-family="N">${tx('17',745,800,190,'#e0b64a')}</g>${sw(290,790,.9,'#e0b64a')}<rect y="996" width="2048" height="28" fill="#0c6b3c"/>`,
 engshorts:`<rect width="2048" height="1024" fill="#16244f"/><g font-family="N">${tx('9',745,800,190,'#fff')}</g>${um(290,790,1,'#fff')}`,
 porboot:`<rect width="1024" height="512" fill="#c9141f"/><rect y="418" width="1024" height="94" fill="#f2f2f2"/>${sw(520,270,3.1,'#fff')}`,
 engboot:`<rect width="1024" height="512" fill="#f3f3f3"/><rect y="418" width="1024" height="94" fill="#c9141f"/>${sw(520,270,3.1,'#c9141f')}`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage();const fs=require('fs');const f=fs.readFileSync(F+(process.argv[2]||'anton.woff2')).toString('base64');
for(const k in P){const w=k.includes('shirt')?3072:k.includes('shorts')?2048:1024,h=k.includes('boot')?512:1024;await p.setViewportSize({width:w,height:h});
await p.setContent(`<style>@font-face{font-family:N;src:url(data:font/woff2;base64,${f})}body{margin:0}</style><svg width="${w}" height="${h}">${P[k]}</svg>`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'/root/w/r3/tex/'+k+'.png'});}
await b.close()})()
