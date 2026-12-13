// Rendu image par image : node rendu.js <début s> <fin s> <sortie.mp4>   (ou: node rendu.js check <dossier>)
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const plan=JSON.parse(fs.readFileSync(__dirname+'/plan.json'));const FPS=25;
(async()=>{
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1920,height:1080}});
 await pg.goto('http://localhost:8765/lambo/film.html');await pg.evaluate(p=>window.setup(p),plan);
 if(process.argv[2]==='check'){const d=process.argv[3];fs.mkdirSync(d,{recursive:true});
  for(const [i,s] of plan.shots.entries()){const t=s.t0+(s.t1-s.t0)*.6;await pg.evaluate(t=>window.render(t),t);
   await pg.screenshot({path:`${d}/${String(i).padStart(2,'0')}.jpg`,type:'jpeg',quality:70});}
  await b.close();return;}
 const t0=+process.argv[2],t1=+process.argv[3];
 const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-r',FPS,process.argv[4]]);
 const f0=Math.round(t0*FPS),f1=Math.round(t1*FPS);let n=0;
 for(let f=f0;f<f1;f++){await pg.evaluate(t=>window.render(t),f/FPS);const buf=await pg.screenshot({type:'jpeg',quality:92});
  if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(++n%500==0)console.log(process.argv[4],n,'/',f1-f0);}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('fini',process.argv[4]);
})();
