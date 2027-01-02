import json,sys,os,re
n=sys.argv[1];s=open('../v26/tts/mix.py').read();c=json.load(open(f's/{n}/cuts.json'))
a=s.index('C=[0,1.83');b=s.index('M=np.zeros(N)')
s=s.replace("D=788/30",f"D=round({c['E']}*30)/30")
a=s.index('C=[0,1.83');b=s.index('M=np.zeros(N)')
kit='''
def rain(a,b,g=.09): x=t(b-a);add(bp(rng.normal(size=len(x)),900,7000)*np.interp(x,[0,.15,b-a-.2,b-a],[0,1,1,0]),a,g)
def wind(a,b,g=.25): x=t(b-a);add(bp(rng.normal(size=len(x)),200,700)*(1+.6*np.sin(2*np.pi*.7*x))*np.interp(x,[0,.15,b-a-.2,b-a],[0,1,1,0]),a,g)
def thunder(a,g=.9): x=t(1.3);add(lpf(rng.normal(size=len(x)),260)*np.exp(-x*2.6)*4,a,g);add(bp(rng.normal(size=int(.12*sr)),1500,9000)*np.exp(-t(.12)*30),a,g*.8);add(boom(),a,g*.6)
def zap(a,d=.35,g=.25): x=t(d);add(np.sign(np.sin(2*np.pi*120*x))*rng.normal(size=len(x))*(rng.random(len(x))>.3)*np.exp(-x*5),a,g)
def splash(a,g=.5): noise(a,.6,500,5000,g,5)
def fireS(a,b,g=.16): x=t(b-a);y=lpf(rng.normal(size=len(x)),700)*1.6+bp(rng.normal(size=len(x)),1500,6000)*(rng.random(len(x))>.997)*9;add(y*np.interp(x,[0,.1,b-a-.1,b-a],[0,1,1,0]),a,g)
def siren(a,b,g=.13): x=t(b-a);f=900+350*np.sin(2*np.pi*1.1*x);add(lpf(np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/sr)),2600)*np.interp(x,[0,.1,b-a-.2,b-a],[0,1,1,0]),a,g)
def horn(a,d=.5,g=.28): x=t(d);add(lpf(sum(np.sign(np.sin(2*np.pi*f*x)) for f in(233,294)),1600)*np.minimum(1,np.minimum(x,d-x)*60),a,g)
def quack(a,g=.3): x=t(.16);f=np.interp(x,[0,.05,.16],[520,640,420]);add(lpf(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),2400)*np.sin(np.pi*x/.16)**.5,a,g)
def ding(a,g=.28): add(beep(660,.08),a,g);add(beep(990,.12),a+.08,g)
def nope(a,g=.35): add(beep(240,.3)+beep(247,.3),a,g)
def yay(a): [add(beep(f,.14),a+k*.07,.24) for k,f in enumerate((784,988,1175))]
def snore(a,g=.3): x=t(.8);add(bp(rng.normal(size=len(x)),90,420)*np.sin(np.pi*x/.8)**2*(1+np.sin(2*np.pi*28*x)),a,g)
def sweep(a,g=.3): noise(a,.22,600,3500,g,10)
'''
s=s[:a]+kit+"C="+repr(c['C'])+"\nfor q in C[1:]: add(whoosh(.3),q-.17,.28)\nadd(boom(),0,.45)\n"+open(f's/{n}/fx.py').read()+"\nadd(click(),C[-1]+.95,.7);add(shing(),C[-1]+1.0,.3)\n"+s[b:]
s=s.replace("open('web/timing.json')",f"open('s/{n}/web/timing.json')").replace("'tts/voice.wav'",f"'s/{n}/tts/voice.wav'").replace("'tts/mix.wav'",f"'s/{n}/mix.wav'")
exec(s)
