// node render.cjs trabajos.json  -> PNG/JPG/PDF. Avisa si un texto se desborda.
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const T=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();let i=0;
const w=async()=>{const p=await b.newPage();while(i<T.length){const t=T[i++];const c=await b.newContext({viewport:{width:t.w,height:t.h},deviceScaleFactor:t.k||1});const q=await c.newPage();
await q.goto('file://'+t.html,{waitUntil:'load'});await q.evaluate(()=>document.fonts.ready);
await q.evaluate(()=>{for(const e of document.querySelectorAll('.t')){if(!e.innerHTML.includes('\n'))continue;const n=e.textContent.split('\n').length;let fs=parseFloat(getComputedStyle(e).fontSize),i=0;const lh=parseFloat(getComputedStyle(e).lineHeight)/fs;while((e.offsetHeight>n*lh*fs*1.1||e.scrollWidth>e.clientWidth+1)&&i++<40){fs*=.98;e.style.fontSize=fs+'px';e.style.lineHeight=lh}}});
const bad=await q.evaluate(()=>[...document.querySelectorAll('[data-t]')].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+parseFloat(getComputedStyle(e).fontSize)*.3||(()=>{const r=e.getBoundingClientRect();return !e.closest('.pag')&&(r.right>innerWidth||r.bottom>innerHeight+1||r.left<0||r.top<0)})()).map(e=>e.textContent.slice(0,40)));
if(bad.length)console.log('DESBORDA',t.out,bad);
if(t.pdf)await q.pdf({path:t.out,printBackground:true,preferCSSPageSize:true});
else await q.screenshot({path:t.out,omitBackground:!!t.alfa,type:t.out.endsWith('jpg')?'jpeg':'png',...(t.out.endsWith('jpg')?{quality:92}:{}),clip:{x:0,y:0,width:t.w,height:t.h}});
await c.close()}await p.close()};await Promise.all([w(),w(),w(),w()]);await b.close();console.log('listo',T.length)})();
