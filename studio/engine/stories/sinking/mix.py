import numpy as np,json,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
sr=48000;T=json.load(open('web/timing.json'));w=lambda i:T['words'][i][1];D=709/30;N=int(D*sr);rng=np.random.default_rng(1)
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

C=[w(i)-.06 for i in(4,19,25,26,28,38,45,55,66,70)];POV=w(11)-.06;SW=w(44)-.08;HIT=w(51)
def splash(d=.9): x=t(d);return (bp(rng.normal(size=len(x)),300,2600)*np.exp(-x*5)*np.minimum(1,x*60)+bp(rng.normal(size=len(x)),2500,8000)*np.exp(-x*8)*.5)
def blub(f=300): x=t(.12);return np.sin(2*np.pi*(f*x+f*4*x*x))*np.sin(np.pi*x/.12)
def bubbles(a,b,g=.2,r=14):
    for k in range(int((b-a)*r)): add(blub(180+420*rng.random()),a+rng.random()*(b-a),g*(.4+.6*rng.random()))
def water(a,b,g=.12):
    n=int((b-a)*sr);x=np.arange(n)/sr;add(bp(rng.normal(size=n),200,1400)*(.6+.4*np.sin(2*np.pi*.7*x))*np.minimum(1,np.minimum(x,(b-a)-x)*8),a,g)
def glass(): x=t(.8);return sum(np.sin(2*np.pi*f*x+f)*np.exp(-x*(6+i)) for i,f in enumerate((3100,4350,5230,6700,7900)))*.18+bp(rng.normal(size=len(x)),3500,11000)*np.exp(-x*12)*.8
water(0,D,.07);add(splash(1.2),0,1.0);add(boom(),0,.8);bubbles(.2,C[0],.18)
for c in C+[POV,SW]: add(whoosh(),c-.25,.33);add(boom(),c,.2)
wind(C[0],C[1],55,80,.08);bubbles(C[0],C[1],.2,16);[add(beep(330,.12),w(12)+i*.45,.08) for i in range(4)]
add(beep(880),w(16),.14);add(beep(590),w(18),.14)
bubbles(C[1],C[2],.3,30);rumble(C[1],C[2],.2,.5);add(beep(190,.4),w(24),.16);add(boom(),w(24),.8);add(rewind(C[3]-C[2]),C[2],.3)
add(click(1800),w(27),1.2);add(thunk(),w(27)+.03,.7);add(shing(),w(27)+.08,.12)
n=w(33)-w(30);x=t(n);add(lpf(np.sign(np.sin(2*np.pi*(95*x+15*x*x))),900)*np.minimum(1,np.minimum(x,n-x)*20),w(30)-.1,.13)
for k in range(9): add(bp(rng.normal(size=int(.05*sr)),2000,9000)*np.exp(-t(.05)*60),w(36)+k*.055+.02*rng.random(),.5)
add(beep(900,.08),w(38),.1);add(splash(.7),w(41)+.02,.6);add(beep(1100,.08),w(42),.1);add(splash(.8),w(43)+.3,.7)
for k in range(3): add(splash(.35),SW+.05+k*.2,.35)
add(quack(),SW+.3,.22)
for k in range(2): add(thunk(),w(45)+.1+k*.17,.5)
add(whoosh(.25),HIT-.27,.4);add(glass(),HIT,.8);add(thunk(),HIT,.7)
add(beep(1200,.08),w(62),.12);add(shing(),w(65)-.1,.16)
add(whoosh(.2),w(67)-.22,.4);add(glass(),w(67),.9);add(thunk(),w(67),.8)
add(whoosh(.2),w(69)-.22,.4);add(thunk(),w(69),1.3);add(boom(),w(69),.6);add(beep(200,.25),w(69)+.08,.14)
bubbles(C[9],D,.15);add(beep(1046,.09),C[9]+.05,.12);add(beep(1568,.16),C[9]+.15,.12);[add(quack(),C[9]+.6+i*.32,.24) for i in range(3)]
M=np.zeros(N);b=60/134;roots=[49,58.27,43.65,51.9]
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
