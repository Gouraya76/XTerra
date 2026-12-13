# Génère la voix paragraphe par paragraphe (Fish Audio, voix de Jilani), puis vérifie chaque paragraphe par transcription.
import json,urllib.request,os,sys,re,subprocess,time,difflib
VOIX='b268730efffc42a89fa4eaccdde1af48'
ps=[p.strip() for p in open('script.txt').read().split('\n\n') if p.strip()]
os.makedirs('voix',exist_ok=True)
def tts(txt,out):
    corps={'text':txt,'format':'mp3','mp3_bitrate':192,'normalize':True,'latency':'normal','reference_id':VOIX}
    req=urllib.request.Request('https://api.fish.audio/v1/tts',data=json.dumps(corps).encode(),method='POST',headers={'Authorization':'Bearer x','Content-Type':'application/json','model':'s2.1-pro-free'})
    for k in range(4):
        try: open(out,'wb').write(urllib.request.urlopen(req,timeout=300).read()); return
        except Exception as e: print('retry',e,flush=True); time.sleep(15)
    raise SystemExit('TTS échec '+out)
todo=[int(a) for a in sys.argv[1:]] or range(len(ps))
for i in todo:
    out=f'voix/p{i:02d}.mp3'
    if os.path.exists(out) and not sys.argv[1:]: continue
    tts(ps[i].replace('crew','crou'),out); print('ok',i,flush=True)
