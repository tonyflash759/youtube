import numpy as np,json,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
sr=48000;T=json.load(open('web/timing.json'));w=lambda i:T['words'][i][1];D=18.2;N=int(D*sr);rng=np.random.default_rng(1)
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

M=np.zeros(N);b=60/116;roots=[55,51.91,55,46.25]
for k in range(int(D/(b/2))+1):
    a=k*b/2;f=roots[(k//8)%4];x=t(b/2*.9)
    add(lpf(np.sign(np.sin(2*np.pi*f*x))*np.exp(-x*5),500),a,.5,M)
    m=[1,1.5,2,2.4,2,1.5,3,2][k%8];add(np.sin(2*np.pi*f*4*m*x)*np.exp(-x*9),a,.22,M)
    if k%2==0: x=t(.25);add(np.sin(2*np.pi*(50*x+8*(1-np.exp(-x*30))))*np.exp(-x*12),a,.8,M)
    else: add(bp(rng.normal(size=int(.04*sr)),6000,12000)*np.exp(-t(.04)*90),a,.35,M)
    if k%4==2: add(bp(rng.normal(size=int(.15*sr)),900,5000)*np.exp(-t(.15)*25),a,.4,M)
env=lpf(np.abs(V),6);env/=env.max();M*=1-.45*env
rms=lambda x:np.sqrt(np.mean(x**2));V*=.13/rms(V);M*=.13*10**(-19/20)/rms(M);fade=np.minimum(1,(D-np.arange(N)/sr)/.35)
sf.write('../hfs/followed/assets/music.wav',np.clip(M*fade*2,-1,1),sr)
print(rms(V),rms(M))
