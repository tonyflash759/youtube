import numpy as np,json,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
sr=48000;T=json.load(open('web/timing.json'));w=lambda i:T['words'][i][1];D=761/30;N=int(D*sr);rng=np.random.default_rng(1)
v,_=sf.read('tts/voice.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:len(v)]=v[:N]
t=lambda d:np.arange(int(d*sr))/sr
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);lpf=lambda x,a:sosfilt(butter(2,a,fs=sr,output='sos'),x)
F=np.zeros(N)
def add(x,at,g,B=F):
    i=max(0,int(at*sr));x=x[:N-i];B[i:i+len(x)]+=x*g
def whoosh(d=.4):
    x=t(d);n=rng.normal(size=len(x));return (bp(n,300,1200)*(1-x/d)+bp(n,1500,6000)*(x/d))*np.sin(np.pi*x/d)**2
click=lambda f=2500:(rng.normal(size=int(.03*sr))*.5+np.sin(2*np.pi*f*t(.03)))*np.exp(-t(.03)*180)
def shing(): x=t(.9);return sum(np.sin(2*np.pi*f*x)/k for k,f in enumerate([3100,4270,5630,7210],1))*np.exp(-x*6)*.4
def thunk(): x=t(.35);return np.sin(2*np.pi*(90*x-60*x*x))*np.exp(-x*14)+bp(rng.normal(size=len(x)),200,900)*np.exp(-x*30)
def beep(f,d=.1): x=t(d);return np.sin(2*np.pi*f*x)*np.minimum(1,np.minimum(x,d-x)*200)
def boom(): x=t(.7);return np.sin(2*np.pi*(45*x+12*(1-np.exp(-x*9))))*np.exp(-x*5)
def engine():
    x=t(1.7);f=np.interp(x,[0,.3,.55,.9,1.7],[18,24,95,60,42]);p=2*np.pi*np.cumsum(f)/sr
    y=sum(np.sin(k*p+k)/k**.8 for k in range(1,14))+.5*rng.normal(size=len(x))*(1+np.sin(p));return lpf(np.tanh(y*.8),1800)*np.interp(x,[0,.05,.5,.9,1.7],[0,.5,1,.6,0])
C=[w(5)-.06,w(10)-.06,w(19)-.06,w(31)-.06,w(32)-.06,w(41)-.06,w(50)-.06,w(57)-.06,w(63)-.06,w(79)-.06];HIT=w(30)+.12;WIN=w(52)-.1
def wind(a,b,g0,g1,gn=.3):
    n=int((b-a)*sr);x=np.arange(n)/sr;e=np.minimum(1,np.minimum(x,(b-a)-x)*12);f0=np.linspace(g0,g1,n)
    p=2*np.pi*np.cumsum(f0)/sr;y=sum(np.sin(k*p+k)/k for k in range(1,9))*.35+bp(rng.normal(size=n),200,1600)*.8;add(lpf(y,1900)*e,a,gn)
def road(a,b,gn=.12): n=int((b-a)*sr);x=np.arange(n)/sr;add(bp(rng.normal(size=n),150,900)*np.minimum(1,np.minimum(x,(b-a)-x)*10),a,gn)
def horn(): x=t(.42);return (np.sign(np.sin(2*np.pi*311*x))+np.sign(np.sin(2*np.pi*392*x)))*.3*np.minimum(1,np.minimum(x,.42-x)*60)
def screech(d=.55): x=t(d);return bp(np.sin(2*np.pi*(1500*x+30*np.sin(2*np.pi*31*x)))+.7*rng.normal(size=len(x)),1000,3200)*np.sin(np.pi*x/d)**.6
def rewind(d=.95): x=t(d);f=900+1500*np.abs(np.sin(2*np.pi*5*x))+900*x;return lpf(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.3+rng.normal(size=len(x))*.25,3500)*np.minimum(1,np.minimum(x,d-x)*20)
def crash(): x=t(.8);return rng.normal(size=len(x))*np.exp(-x*9)*.8+sum(np.sin(2*np.pi*f*x) for f in(2900,4100,5300))*np.exp(-x*7)*.15

def rainfx(): n=N;add(bp(rng.normal(size=n),2500,9000),0,.035);add(lpf(rng.normal(size=n),300),0,.05)
def quack(): x=t(.16);return lpf(np.sign(np.sin(2*np.pi*(430*x-500*x*x))),2200)*np.sin(np.pi*x/.16)
def creak(d=.4): x=t(d);return bp(np.sign(np.sin(2*np.pi*(180*x+260*x*x))),400,2500)*np.sin(np.pi*x/d)
rainfx();wind(0,C[1],80,84,.28);wind(C[1],C[2],80,82,.2);wind(C[2],w(23),82,70,.2);road(w(23),HIT);wind(C[4],C[5],78,64,.2);wind(C[5],C[7],60,50,.18);road(C[7],C[7]+1.3)
add(crash(),.05,.35);add(boom(),0,.6);add(thunk(),.16,1.1);add(thunk(),.45,.5)
for k in range(12): add(thunk(),.8+k*.16,.22)
for c in C+[WIN]: add(whoosh(),c-.25,.35);add(boom(),c,.24)
add(lpf(horn(),3000),C[1]+.6,.2);add(lpf(horn(),3000),w(25),.3);add(lpf(horn(),3000),w(25)+.5,.3)
add(beep(880),w(16),.14);add(beep(590),w(18),.14);add(screech(.9),w(23),.28)
add(crash(),HIT,.6);add(boom(),HIT,.7);add(rewind(),C[3],.28)
for k in range(4): add(click(1300),C[4]+.3+k*.45,.35)
add(beep(700,.12),w(36),.12);add(whoosh(),w(42)-.1,.4);add(shing(),w(43),.12);add(whoosh(.3),WIN,.4);add(beep(900,.09),WIN+.1,.1)
add(screech(.7),C[7]+.3,.16);[add(click(1300),C[7]+1+k*.45,.35) for k in range(3)]
add(creak(),C[8]+.5,.18);add(beep(280,.2),w(68),.13);add(creak(.25),w(72),.15);add(thunk(),w(73)+.12,1.3);add(thunk(),w(75)+.08,.5);add(shing(),w(75)+.15,.13)
add(thunk(),C[9]+.3,1);add(beep(1046,.09),C[9]+.05,.12);add(beep(1568,.16),C[9]+.15,.12)
for d in(.5,.95,1.3): add(quack(),C[9]+d,.24)
M=np.zeros(N);b=60/126;roots=[46.25,55,61.74,41.2]
for k in range(int(D/(b/2))+1):
    a=k*b/2;f=roots[(k//8)%4];x=t(b/2*.9)
    add(lpf(np.sign(np.sin(2*np.pi*f*x))*np.exp(-x*5),500),a,.5,M)
    m=[1,1.5,2,2.4,2,1.5,3,2][k%8];add(np.sin(2*np.pi*f*4*m*x)*np.exp(-x*9),a,.22,M)
    if k%2==0: x=t(.25);add(np.sin(2*np.pi*(50*x+8*(1-np.exp(-x*30))))*np.exp(-x*12),a,.8,M)
    else: add(bp(rng.normal(size=int(.04*sr)),6000,12000)*np.exp(-t(.04)*90),a,.35,M)
    if k%4==2: add(bp(rng.normal(size=int(.15*sr)),900,5000)*np.exp(-t(.15)*25),a,.4,M)
env=lpf(np.abs(V),6);env/=env.max();M*=1-.45*env
rms=lambda x:np.sqrt(np.mean(x**2));V*=.13/rms(V);M*=.13*10**(-19/20)/rms(M);fade=np.minimum(1,(D-np.arange(N)/sr)/.35)
sf.write('tts/mix.wav',np.clip((V+F*.5+M)*fade*.7,-1,1),sr)
