# Sous-titres : horodatage mot à mot (whisper) aligné sur le texte du script, blocs de ~7 mots.
import json,subprocess,difflib,unicodedata,re,numpy as np
from faster_whisper import WhisperModel
ps=[p.strip() for p in open('script.txt').read().split('\n\n') if p.strip()]
off=dict(json.load(open('plan.json'))['audio'])
m=WhisperModel('small',compute_type='int8')
def n(w): w=unicodedata.normalize('NFD',w.lower()); return re.sub(r'[^a-z0-9]','',''.join(c for c in w if unicodedata.category(c)!='Mn'))
subs=[]
for i,p in enumerate(ps):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f'voix/p{i:02d}.mp3','-ar','16000','-ac','1','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language='fr',word_timestamps=True,initial_prompt="Lamborghini, Ferruccio, Ferrari, Miura, Countach, J-TRACK, crew")
    W=[(n(w.word),w.start,w.end) for s in segs for w in s.words]
    T=p.split()
    tn=[n(x) for x in T]; st=[None]*len(T); en=[None]*len(T)
    for b in difflib.SequenceMatcher(None,tn,[w[0] for w in W],autojunk=False).get_opcodes():
        tag,i1,i2,j1,j2=b
        if tag=='equal':
            for k in range(i2-i1): st[i1+k]=W[j1+k][1]; en[i1+k]=W[j1+k][2]
        elif j2>j1:  # remplacement : répartir
            for k in range(i1,i2):
                f=(k-i1)/(i2-i1); g=(k-i1+1)/(i2-i1)
                st[k]=W[j1][1]+f*(W[j2-1][2]-W[j1][1]); en[k]=W[j1][1]+g*(W[j2-1][2]-W[j1][1])
    # combler les trous par interpolation
    last=0
    for k in range(len(T)):
        if st[k] is None:
            nx=next((st[j] for j in range(k,len(T)) if st[j] is not None),last+0.3)
            st[k]=last; en[k]=max(last,nx)
        last=en[k]
    # blocs
    ch=[];cur=[]
    for k,x in enumerate(T):
        cur.append(k)
        if len(cur)>=7 or (re.search(r'[.!?:;]$',x) and len(cur)>=2) or (x.endswith(',') and len(cur)>=4):
            ch.append(cur);cur=[]
    if cur: ch.append(cur)
    for c in ch:
        t0=off[i]+st[c[0]]; t1=off[i]+en[c[-1]]+0.15
        subs.append([round(t0,3),round(t1,3),' '.join(T[k] for k in c)])
for k in range(len(subs)-1): subs[k][1]=min(subs[k][1],subs[k+1][0])
json.dump(subs,open('subs.json','w'),ensure_ascii=False,indent=0)
print(len(subs),'sous-titres')
