# python3 trim.py (from vN): shortens pauses over .2 s to .17 s and moves the word times with them
import json,numpy as np,soundfile as sf
T=json.load(open('web/timing.json'));a,sr=sf.read('tts/voice.wav');W=T['words'];h=int(.01*sr);q=[np.sqrt(np.mean(a[i*h:(i+1)*h]**2))<.012 for i in range(len(a)//h)]
R=[];s=None
for i,x in enumerate(q+[False]):
    if x and s is None:s=i
    if not x and s is not None:
        if i-s>20:k=(i-s)*.01-.17;m=(s+i)/2*.01;R.append((m-k/2,m+k/2))
        s=None
f=int(.012*sr);seg=[];p=0
for x,z in R:seg.append(a[p:int(x*sr)]);p=int(z*sr)
seg.append(a[p:]);y=seg[0].copy()
for s in seg[1:]:r=np.linspace(0,1,f);y[-f:]*=1-r;y[-f:]+=s[:f]*r;y=np.concatenate([y,s[f:]])
mp=lambda t:round(max(0,t-sum(min(max(t-x,0),z-x) for x,z in R)-.012*sum(z<=t+.02 for x,z in R)),2)
for w in W:w[1],w[2]=mp(w[1]),mp(w[2])
d=len(y)/sr;sf.write('tts/voice.wav',y,sr);json.dump(dict(words=W,dur=d),open('web/timing.json','w'));n=round((d+.55)*30);open('n.txt','w').write(str(n));print(len(R),d,n,[(i,w[0],w[1]) for i,w in enumerate(W)])
