import json,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from math import gcd
from pocketsphinx import Decoder
a,sr=sf.read('tts/blake_raw.wav');a=a if a.ndim==1 else a.mean(1)
i=np.where(abs(a)>.015*abs(a).max()/.5)[0];a=a[max(0,i[0]-int(.02*sr)):i[-1]+int(.08*sr)]
k=gcd(sr,24000);a=resample_poly(a,24000//k,sr//k);sr=24000;a=a/abs(a).max()*.9
a16=(np.concatenate([np.zeros(4800),a,np.zeros(4800)]));a16=(resample_poly(a16,2,3).clip(-1,1)*32000).astype('<i2')
T=json.load(open('web/timing.json'));W=T['words'];cl=[w[0].lower().strip('?!.,') for w in W]
cl=['aysee' if c=='ac' else 'yuess' if c=='us' else c for c in cl]
d=Decoder(samprate=16000,lm=None)
for c in set(cl):
    if d.lookup_word(c) is None:
        print('NEW',c);d.add_word(c,{'headlights':'HH EH D L AY T S','tread':'T R EH D','braking':'B R EY K IH NG','buckled':'B AH K AH L D','hazards':'HH AE Z ER D Z','rewind':'R IY W AY N D','aysee':'EY S IY','yuess':'Y UW EH S',"nobody's":'N OW B AA D IY Z','longways':'L AO NG W EY Z','airbags':'EH R B AE G Z','fogging':'F AA G IH NG','dries':'D R AY Z','wiping':'W AY P IH NG','soggy':'S AA G IY','911':'N AY N W AH N W AH N','laminated':'L AE M AH N EY T IH D','tempered':'T EH M P ER D','seatbelt':'S IY T B EH L T','latched':'L AE CH T','pancake':'P AE N K EY K','visor':'V AY Z ER','unclip':'AH N K L IH P','headrest':'HH EH D R EH S T','extender':'IH K S T EH N D ER'}[c],True)
d.set_align_text(' '.join(cl));d.start_utt();d.process_raw(a16.tobytes(),full_utt=True);d.end_utt()
al=[s for s in d.seg() if re.sub(r'\(\d\)','',s.word) in cl];print(len(al),len(W));assert len(al)==len(W)
new=[[w[0],round(max(0,s.start_frame/100-.2),2),round(s.end_frame/100-.2,2),w[3]] for w,s in zip(W,al)]
dur=len(a)/sr;json.dump(dict(words=new,dur=dur),open('web/timing.json','w'));sf.write('tts/voice.wav',a,sr)
n=round((dur+.55)*30);open('n.txt','w').write(str(n));print(dur,n);print([(w[0],w[1]) for w in new])
