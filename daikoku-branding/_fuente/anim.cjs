const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const J=JSON.parse(fs.readFileSync(process.argv[2]));const FPS=30;
(async()=>{const b=await chromium.launch();let n=0;const w=async()=>{while(n<J.length){const j=J[n++];const p=await b.newPage({viewport:{width:j.w,height:j.h}});await p.goto('file://'+__dirname+'/anim.html');await p.evaluate(()=>document.fonts.load('700 40px A'));await p.evaluate(q=>ini(q),j);
const a=['-v','error','-y','-f','image2pipe','-framerate',FPS,'-c:v',j.alfa?'png':'mjpeg','-i','-'];if(j.audio)a.push('-i',j.audio);
if(j.alfa)a.push('-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le',j.out);else a.push('-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',...(j.audio?['-c:a','aac','-b:a','192k','-af','apad','-t',j.dur]:[]),j.out);
const f=spawn('ffmpeg',a.map(String),{stdio:['pipe','inherit','inherit']});
for(let i=0;i<j.dur*FPS;i++){await p.evaluate(t=>f(t),i/FPS);const im=await p.screenshot(j.alfa?{type:'png',omitBackground:true}:{type:'jpeg',quality:96});if(!f.stdin.write(im))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await new Promise(r=>f.on('close',r));await p.close();console.log(j.out.split('/').pop())}};await Promise.all([w(),w(),w()]);await b.close()})();
