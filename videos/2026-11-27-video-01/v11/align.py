import numpy as np, soundfile as sf, re
from kokoro_onnx import Kokoro
KK=Kokoro('/home/claude/voice/kokoro-v1.0.onnx','/home/claude/voice/voices-v1.0.bin')
def active(x,sr,th=0.012):
    a=np.abs(x); idx=np.where(a>th)[0]
    return (idx[0]/sr,idx[-1]/sr) if len(idx) else (0,len(x)/sr)
def word_times(wavfile,text,speed):
    x,sr=sf.read(wavfile); s0,e0=active(x,sr)
    words=text.split()
    d=[]
    for w in words:
        y,r=KK.create(re.sub(r'[^\w\' .]','',w) or w,voice='am_michael',speed=speed,lang='en-us'); a,b=active(y,r); d.append(max(0.08,b-a))
    # detect internal gaps in the full line
    env=np.convolve(np.abs(x),np.ones(int(sr*0.02))/int(sr*0.02),'same'); quiet=env<0.01
    gaps=[];i=int(s0*sr);end=int(e0*sr)
    while i<end:
        if quiet[i]:
            j=i
            while j<end and quiet[j]: j+=1
            if (j-i)/sr>=0.09: gaps.append((i/sr,j/sr))
            i=j
        else: i+=1
    punct=[k for k,w in enumerate(words[:-1]) if re.search(r'[.,:;?!]$',w) or w.endswith('.:')]
    # P.O.V.: counts; keep simple: use gaps only if count matches punct
    starts=[None]*len(words)
    if len(gaps)==len(punct) and gaps:
        bounds=[s0]+[g for g in gaps]; segs=[];prev=s0;prevk=0
        for g,k in zip(gaps,punct):
            segs.append((prevk,k+1,prev,g[0])); prev=g[1]; prevk=k+1
        segs.append((prevk,len(words),prev,e0))
        for (a,b,t0,t1) in segs:
            tot=sum(d[a:b]); t=t0
            for k in range(a,b): starts[k]=t; t+=(t1-t0)*d[k]/tot
    else:
        tot=sum(d); t=s0
        for k in range(len(words)): starts[k]=t; t+=(e0-s0)*d[k]/tot
    ok=all(starts[k]<starts[k+1] for k in range(len(starts)-1)) and starts[-1]<e0-0.12
    if not ok:
        tot=sum(d); t=s0
        for k in range(len(words)): starts[k]=t; t+=(e0-s0)*d[k]/tot
    return [float(x) for x in starts]
