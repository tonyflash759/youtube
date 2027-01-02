import numpy as np,json,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
sr=48000;T=json.load(open('web/timing.json'));w=lambda i:T['words'][i][1];D=788/30;N=int(D*sr);rng=np.random.default_rng(1)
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

def rumble(a,b,g):
    x=t(b-a);y=lpf(rng.normal(size=len(x)),110);y/=abs(y).max();add(y*(1+.35*np.sin(2*np.pi*5.5*x))*np.interp(x,[0,.12,b-a-.15,b-a],[0,1,1,0]),a,g)
def noise(a,d,lo,hi,g,k=8): x=t(d);add(bp(rng.normal(size=len(x)),lo,hi)*np.exp(-x*k),a,g)
C=[0,1.83,2.64,4.4,5.4,6.2,7.3,9.0,9.9,12.33,13.6,15.45,16.58,19.9,20.45,21.85,23.5]
for c in C[1:]: add(whoosh(.3),c-.17,.28)
rumble(0,2.64,.55);rumble(4.4,7.3,.35);rumble(8.5,9.9,.5);rumble(11.35,12.3,.35);rumble(16.6,19.1,.45);rumble(20.7,21.85,.4);rumble(25.4,26.25,.5)
add(boom(),0,.6);add(boom(),1.85,.7);add(engine(),4.4,.4)
for a in(2.85,3.49): add(beep(880,.07),a,.25)
add(click(),4.08,.6);add(beep(240,.3)+beep(247,.3),5.43,.35)
for a in(5.55,6.3,6.75): noise(a,.35,1400,3200,.35,5)   # tyre squeal
add(thunk(),5.75,.7)
for i in range(13): noise(8.6+i*.1+rng.random()*.05,.09,300,2600,.35,40)
for i in range(9): noise(11.45+i*.095,.05,3000,9000,.4,50)
add(shing(),12.6,.3)
for a in(13.62,14.84,15.5,16.7): add(beep(660,.08),a,.28);add(beep(990,.12),a+.08,.28)
for i in range(6): add(click(1800),15.92+i*.045,.5)
add(beep(1320,.18),16.13,.3)
x=t(.9);f=150+45*np.sin(np.pi*x/.9);p=2*np.pi*np.cumsum(f)/sr;moo=lpf(np.tanh(sum(np.sin(k*p)/k for k in range(1,9))),900)*np.sin(np.pi*x/.9)**.6;add(moo,14.55,.2);add(moo,19.35,.16)
for k,f0 in enumerate((784,988,1175)): add(beep(f0,.14),19.93+k*.07,.24)
# truck bass
for i in range(6):
    a=21.85+i*.227*1.0
    if a<23.4: add(boom(),a,.75);noise(a+.11,.05,5000,12000,.3,60)
add(click(),24.4,.7);add(shing(),24.45,.3)
M=np.zeros(N);b=60/120;roots=[55,43.65,65.41,49]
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
