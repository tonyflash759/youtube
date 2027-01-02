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
        print('NEW',c);d.add_word(c,{'headlights':'HH EH D L AY T S','tread':'T R EH D','braking':'B R EY K IH NG','buckled':'B AH K AH L D','hazards':'HH AE Z ER D Z','rewind':'R IY W AY N D','aysee':'EY S IY','yuess':'Y UW EH S',"nobody's":'N OW B AA D IY Z','longways':'L AO NG W EY Z','airbags':'EH R B AE G Z','fogging':'F AA G IH NG','dries':'D R AY Z','wiping':'W AY P IH NG','soggy':'S AA G IY','911':'N AY N W AH N W AH N','laminated':'L AE M AH N EY T IH D','tempered':'T EH M P ER D','seatbelt':'S IY T B EH L T','latched':'L AE CH T','pancake':'P AE N K EY K','visor':'V AY Z ER','unclip':'AH N K L IH P','headrest':'HH EH D R EH S T','extender':'IH K S T EH N D ER','tailpipe':'T EY L P AY P','shutoff':'SH AH T AO F','underwater':'AH N D ER W AO T ER','blizzard':'B L IH Z ER D','snowman':'S N OW M AE N','nozzle':'N AA Z AH L','convertible':'K AH N V ER T AH B AH L',"everything's":'EH V R IY TH IH NG Z',"truck's":'T R AH K S',"driver's":'D R AY V ER Z','gary':'G EH R IY','responding':'R IH S P AA N D IH NG','blowout':'B L OW AW T','ballerina':'B AE L ER IY N AH','steer':'S T IH R','sinking':'S IH NG K IH NG','swerve':'S W ER V','penguin':'P EH NG G W IH N','pump':'P AH M P','skid':'S K IH D',"steering's":'S T IH R IH NG Z','puck':'P AH K',"car's":'K AA R Z',"you'll":'Y UW L','2002':'T UW TH AW Z AH N D T UW','latches':'L AE CH AH Z','latch':'L AE CH','tornado':'T AO R N EY D OW','pouring':'P AO R IH NG','whoosh':'W UH SH','sturdy':'S T ER D IY','unbuckled':'AH N B AH K AH L D','goldfish':'G OW L D F IH SH','honk':'HH AA NG K','clicks':'K L IH K S','wipers':'W AY P ER Z','ladder':'L AE D ER','stealing':'S T IY L IH NG','unlock':'AH N L AA K','hurry':'HH ER IY','buckle':'B AH K AH L','thrusts':'TH R AH S T S','tsunami':'S UW N AA M IY','necklace':'N EH K L AH S','wobble':'W AA B AH L','clicking':'K L IH K IH NG','choking':'CH OW K IH NG','candle':'K AE N D AH L','kite':'K AY T','bounces':'B AW N S AH Z','lug':'L AH G','nuts':'N AH T S','fumes':'F Y UW M Z','beams':'B IY M Z','honk':'HH AA NG K','unbuckle':'AH N B AH K AH L','bonk':'B AA NG K','pops':'P AA P S','duck':'D AH K','ow':'AW','glows':'G L OW Z','cracking':'K R AE K IH NG'}[c],True)
d.set_align_text(' '.join(cl));d.start_utt();d.process_raw(a16.tobytes(),full_utt=True);d.end_utt()
al=[s for s in d.seg() if re.sub(r'\(\d\)','',s.word) in cl];print(len(al),len(W));assert len(al)==len(W)
new=[[w[0],round(max(0,s.start_frame/100-.2),2),round(s.end_frame/100-.2,2),w[3]] for w,s in zip(W,al)]
dur=len(a)/sr;json.dump(dict(words=new,dur=dur),open('web/timing.json','w'));sf.write('tts/voice.wav',a,sr)
n=round((dur+.55)*30);open('n.txt','w').write(str(n));print(dur,n);print([(w[0],w[1]) for w in new])
