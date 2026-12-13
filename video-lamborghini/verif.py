# Vérifie la voix : transcription (faster-whisper) de chaque paragraphe, comparaison mot à mot avec le texte.
import sys,os,re,subprocess,difflib,json,unicodedata,numpy as np,wave
from faster_whisper import WhisperModel
ps=[p.strip() for p in open('script.txt').read().split('\n\n') if p.strip()]
m=WhisperModel('small',device='cpu',compute_type='int8')
def norm(s):
    s=s.lower().replace('’',"'").replace('-',' ')
    s=re.sub(r'(\d)[\s  ](?=\d{3}\b)',r'\1',s)   # 10 000 -> 10000
    s=re.sub(r"[^\w\s']",' ',s); s=s.replace("'"," ")
    return s.split()
res={}
ids=[int(a) for a in sys.argv[1:]] or range(len(ps))
for i in ids:
    f=f'voix/p{i:02d}.mp3'
    if not os.path.exists(f): continue
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-ar','16000','-ac','1','/tmp/claude-0/s/419223612055/scratchpad/v.wav'])
    w=wave.open('/tmp/claude-0/s/419223612055/scratchpad/v.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language='fr',initial_prompt="Lamborghini, Ferruccio, Ferrari, Enzo, Miura, Countach, Gallardo, Aventador, Urus, Murciélago, Huracán, Revuelto, Bizzarrini, Gandini, Bertone, Dallara, Stanzani, Sant'Agata, J-TRACK")
    hyp=' '.join(s.text for s in segs)
    A,B=norm(ps[i]),norm(hyp)
    sm=difflib.SequenceMatcher(a=A,b=B,autojunk=False)
    errs=[(' '.join(A[i1:i2]),' '.join(B[j1:j2])) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
    dur=len(a)/16000
    res[i]={'dur':round(dur,1),'ratio':round(sm.ratio(),3),'errs':errs,'hyp':hyp}
    print(f'p{i:02d} {dur:5.1f}s accord {sm.ratio():.3f} écarts {errs}',flush=True)
json.dump(res,open('verif.json','w'),ensure_ascii=False,indent=1)
