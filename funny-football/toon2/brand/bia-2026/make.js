const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2560,height:1440}});
await p.goto('file://'+__dirname+'/bia.html?v='+(process.argv[2]||'a'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:'/tmp/w/bia.png'});await b.close()})()
