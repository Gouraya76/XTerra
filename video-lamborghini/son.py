# Mixage : voix (pNN à leur place) + musique (3 morceaux Kevin MacLeod enchaînés, baissée sous la voix) + whoosh aux coupes.
import json,subprocess
P=json.load(open('plan.json')); T=P['total']
S='rendu/'
# 1) piste voix
inp=[];fl=[]
for k,(i,t) in enumerate(P['audio']):
    inp+=['-i',f'voix/p{i:02d}.mp3']; fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(t*1000)}|{int(t*1000)}[v{k}]')
n=len(P['audio'])
fl.append(''.join(f'[v{k}]' for k in range(n))+f'amix=inputs={n}:normalize=0,apad=whole_dur={T}[out]')
subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[out]','-t',str(T),S+'voix.wav'],check=True)
# 2) musique
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','musique/impact_prelude.mp3','-i','musique/hitman.mp3','-i','musique/volatile_reaction.mp3','-filter_complex',
 '[0:a][1:a]acrossfade=d=5[a];[a][2:a]acrossfade=d=5,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=%s[m]'%T,'-map','[m]','-t',str(T),S+'musique.wav'],check=True)
# 3) whoosh
cuts=[s['t0'] for s in P['shots'][1:]]
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','lavfi','-i','anoisesrc=color=pink:duration=0.6:amplitude=0.6','-af','highpass=f=600,lowpass=f=6000,afade=t=in:d=0.25:curve=exp,afade=t=out:st=0.3:d=0.3,aresample=48000,aformat=channel_layouts=stereo',S+'whoosh.wav'],check=True)
fl=[f'[0:a]asplit={len(cuts)}'+''.join(f'[w{k}]' for k in range(len(cuts)))]
for k,c in enumerate(cuts):
    d=max(0,int((c-0.3)*1000)); fl.append(f'[w{k}]adelay={d}|{d}[x{k}]')
fl.append(''.join(f'[x{k}]' for k in range(len(cuts)))+f'amix=inputs={len(cuts)}:normalize=0,apad=whole_dur={T}[out]')
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',S+'whoosh.wav','-filter_complex',';'.join(fl),'-map','[out]','-t',str(T),S+'whooshs.wav'],check=True)
# 4) mix final : musique baissée (sidechain sur la voix), fondu entrée/sortie, normalisation -14 LUFS (YouTube)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',S+'voix.wav','-i',S+'musique.wav','-i',S+'whooshs.wav','-filter_complex',
 f'[0:a]asplit[v][sc];[1:a]volume=0.22,afade=t=in:d=1.5,afade=t=out:st={T-4}:d=4[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[md];'
 '[2:a]volume=0.5[w];[v][md][w]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]','-map','[o]','-c:a','pcm_s16le',S+'mix.wav'],check=True)
print('son ok')
