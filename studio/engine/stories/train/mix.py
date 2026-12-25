import numpy as np,json,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
sr=48000;T=json.load(open('web/timing.json'));w=lambda i:T['words'][i][1];D=869/30;N=int(D*sr);rng=np.random.default_rng(1)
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
C=[w(8)-.06,w(19)-.06,w(22)-.06,w(32)-.06,w(35)-.06,w(49)-.06,w(63)-.06,w(72)-.06,w(77)-.06,w(81)-.06,w(87)-.06];EMP=w(25)-.06;HB=w(42)-.05;HG=w(59)+.35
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

def bell(): x=t(.35);return (np.sin(2*np.pi*1050*x)+.6*np.sin(2*np.pi*2110*x)+.3*np.sin(2*np.pi*2890*x))*np.exp(-x*13)
def thorn(d=1.0): x=t(d);return lpf(sum(np.sign(np.sin(2*np.pi*f*x)) for f in(311,370,415,494,622)),2200)*.2*np.minimum(1,np.minimum(x,d-x)*14)
def rumble(a,b,g0,g1):
    n=int((b-a)*sr);x=np.arange(n)/sr;y=lpf(rng.normal(size=n),140)*6*(1+.5*np.sin(2*np.pi*7*x));add(np.clip(y,-1,1)*np.linspace(g0,g1,n)*np.minimum(1,np.minimum(x,(b-a)-x)*20),a,1)
def steps(a,b,g=.4):
    k=a
    while k<b: add(click(500),k,g);k+=.24
road(0,D,.03)
k=0.
while k<D:
    if not(EMP<k<C[3]) and not(C[6]<k<C[9]): add(bell(),k,.11 if k<C[2] else .06)
    k+=.42
rumble(0,C[0],.25,.6);rumble(C[0],C[1],.3,.6);rumble(C[4],C[5],.3,.75);rumble(C[5],C[6],.2,.75);rumble(C[7],C[8],.5,.2);rumble(C[10],D,.12,.5)
add(boom(),0,.6);add(thorn(1.1),.15,.4);add(thorn(.9),C[0]+.9,.32);add(thorn(.8),C[4]+.05,.35);add(thorn(.7),w(56),.3);add(thorn(.9),D-1.0,.32)
for c in C+[EMP]: add(whoosh(),c-.25,.35);add(boom(),c,.24)
add(beep(880),w(16),.14);add(beep(590),w(18),.14);steps(C[0],C[1]);add(thunk(),C[1]+.1,.9);add(quack(),w(21),.25);add(quack(),w(21)+.25,.2)
add(beep(280,.2),w(24),.14);steps(EMP,C[3]);[add(beep(620+120*(i%2),.1),C[3]+i*.22,.1) for i in range(5)]
steps(C[4],HB);add(crash(),HB,.7);add(boom(),HB,.8);add(beep(260,.25),w(46),.14);steps(w(50),w(62));add(crash(),HG,.5);add(boom(),HG,.7);add(shing(),w(57),.1)
add(shing(),w(65),.13);[add(beep(f,.08),w(69)+i*.13,.1) for i,f in enumerate((697,1209,852,1336,770,941))]
add(screech(1.1),C[7]+.1,.25);[add(beep(f,.1),w(80)+i*.2,.13) for i,f in enumerate((1477,1209,1209))]
def splat(): x=t(.4);return lpf(rng.normal(size=len(x)),900)*np.exp(-x*12)*2
add(boom(),w(84),1);add(splat(),w(84),.6);add(splat(),w(86)+.15,.4);add(beep(1046,.09),C[10]+.05,.12);add(beep(1568,.16),C[10]+.15,.12);add(quack(),C[10]+.95,.25);add(quack(),C[10]+1.2,.25)
M=np.zeros(N);b=60/138;roots=[55,43.65,49,41.2]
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
