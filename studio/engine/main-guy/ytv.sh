# ytv.sh <name> <voice>: same story, "Subscribe" ending, for YouTube
cd /tmp/claude-0/s/954061900213/scratchpad/ig; n=$1; y=s/${n}_yt; rm -rf $y; mkdir -p $y/web/frames $y/tts; cp s/$n/story.js s/$n/fx.py $y/
python3 - $n $2 <<'P'
import sys,json,numpy as np,soundfile as sf
n,v=sys.argv[1:];T=json.load(open(f's/{n}/web/timing.json'));U=json.load(open(f'sub/{v}/web/timing.json'));W=T['words'];f=W[-7][1];a,sr=sf.read(f's/{n}/tts/voice.wav');b,_=sf.read(f'sub/{v}/tts/voice.wav');k=int((f-.02)*sr);rm=lambda x:np.sqrt(np.mean(x**2));b=b*rm(a)/rm(b)
L=W[-1][3];new=W[:-7]+[[w[0],round(w[1]+f,2),round(w[2]+f,2),L] for w in U['words']]
json.dump(dict(words=new,dur=f+U['dur']),open(f's/{n}_yt/web/timing.json','w'));sf.write(f's/{n}_yt/tts/voice.wav',np.concatenate([a[:k],np.zeros(int(.02*sr)),b]),sr)
import os;cut=int((f-.05)*30)-1
for i in range(cut):os.link(f's/{n}/web/frames/{i:04d}.jpg',f's/{n}_yt/web/frames/{i:04d}.jpg')
P
bash build.sh ${n}_yt; for i in 0 1; do node r.js ${n}_yt f $i 2 & done; wait; python3 mix.py ${n}_yt; bash hfb.sh ${n}_yt
