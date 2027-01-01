import numpy as np,json,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
sr=48000;T=json.load(open('web/timing.json'));w=lambda i:T['words'][i][1];D=547/30;N=int(D*sr);rng=np.random.default_rng(1)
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

def splash(d=.9): x=t(d);return (bp(rng.normal(size=len(x)),300,2600)*np.exp(-x*5)*np.minimum(1,x*60)+bp(rng.normal(size=len(x)),2500,8000)*np.exp(-x*8)*.5)
def blub(f=300): x=t(.12);return np.sin(2*np.pi*(f*x+f*4*x*x))*np.sin(np.pi*x/.12)
def bubbles(a,b,g=.2,r=14):
    for k in range(int((b-a)*r)): add(blub(180+420*rng.random()),a+rng.random()*(b-a),g*(.4+.6*rng.random()))
def water(a,b,g=.12):
    n=int((b-a)*sr);x=np.arange(n)/sr;add(bp(rng.normal(size=n),200,1400)*(.6+.4*np.sin(2*np.pi*.7*x))*np.minimum(1,np.minimum(x,(b-a)-x)*8),a,g)
def glass(): x=t(.8);return sum(np.sin(2*np.pi*f*x+f)*np.exp(-x*(6+i)) for i,f in enumerate((3100,4350,5230,6700,7900)))*.18+bp(rng.normal(size=len(x)),3500,11000)*np.exp(-x*12)*.8

def zap(d=.35):
    x=t(d);gate=(rng.random(int(d*70)+1)>.35).repeat(int(sr/70)+1)[:len(x)];return bp(rng.normal(size=len(x)),1800,9000)*gate*np.exp(-x*4)+.35*lpf(np.sign(np.sin(2*np.pi*120*x)),2500)*gate*np.exp(-x*3)
def hum(a,b,g=.06): n=int((b-a)*sr);x=np.arange(n)/sr;add(lpf(np.sign(np.sin(2*np.pi*60*x))+.5*np.sign(np.sin(2*np.pi*120*x)),900)*np.minimum(1,np.minimum(x,(b-a)-x)*12),a,g)
def fire(a,b,g=.2):
    n=int((b-a)*sr);x=np.arange(n)/sr;add(lpf(rng.normal(size=n),500)*3*(.8+.2*np.sin(2*np.pi*5*x))*np.minimum(1,np.minimum(x,(b-a)-x)*8),a,g)
    for _ in range(int((b-a)*14)): add(click(900+1800*rng.random()),a+rng.random()*(b-a),g*1.2*rng.random())

def bleat(): x=t(.4);f=430+60*np.sin(2*np.pi*13*x)-120*x;return lpf(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.6,2400)*np.sin(np.pi*x/.4)**.7
def clop(a,b,g=.4,st=.11):
    k=a;i=0
    while k<b: add(click(420+90*(i%3)),k,g);add(thunk()[:4000],k,g*.35);k+=st*(1.7 if i%4==3 else .8);i+=1
def cricket(a,b,g=.05):
    k=a
    while k<b:
        for j in range(3): x=t(.03);add(np.sin(2*np.pi*4300*x)*np.sin(np.pi*x/.03),k+j*.045,g)
        k+=.42

def passby(at,g=.6,d=1.3):
    x=t(d);u=(x-d/2)*9;f=150*(1-.16*np.tanh(u*1.4));p=2*np.pi*np.cumsum(f)/sr;y=sum(np.sin(k*p+k)/k for k in range(1,9))*.5+bp(rng.normal(size=len(x)),300,2500);add(y*np.exp(-u*u*.35),at-d/2,g)
def siren(a,b,g=.12):
    n=int((b-a)*sr);x=np.arange(n)/sr;f=900+380*np.sin(2*np.pi*2.6*x);add(lpf(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),2600)*np.linspace(.4,1,n)*np.minimum(1,(b-a-x)*12),a,g)
def blink(a,b):
    k=a
    while k<b: add(click(1500),k,.55);k+=.2856

C=[w(i)-.06 for i in(5,8,13,17,23,31,35,39,45,47,50,58)]
def bang(): x=t(.9);return np.clip(rng.normal(size=len(x))*np.exp(-x*16)*2,-1,1)+1.3*np.sin(2*np.pi*(55*x+16*(1-np.exp(-x*12))))*np.exp(-x*5)
def flap(a,b,r0,r1,g=.5):
    k=a
    while k<b: add(thunk()[:3600],k,g);add(bp(rng.normal(size=900),600,3000)*np.exp(-np.arange(900)/200),k,g*.5);k+=1/L2(r0,r1,(k-a)/(b-a))
L2=lambda p,q,f:p+(q-p)*f
def grind(a,b,g=.12): n=int((b-a)*sr);x=np.arange(n)/sr;add(bp(rng.normal(size=n),1800,5200)*(.6+.4*np.sin(2*np.pi*13*x))*np.minimum(1,np.minimum(x,(b-a)-x)*12),a,g)
def waves(a,b,g=.1): n=int((b-a)*sr);x=np.arange(n)/sr;add(lpf(rng.normal(size=n),900)*(.5+.5*np.sin(2*np.pi*.35*x))*np.minimum(1,np.minimum(x,(b-a)-x)*5),a,g)
def gull(): x=t(.35);f=1500-900*x+200*np.sin(2*np.pi*9*x);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*x/.35)

def slide(a,b,g=.2): n=int((b-a)*sr);x=np.arange(n)/sr;add(bp(rng.normal(size=n),900,3200)*(.55+.45*np.sin(2*np.pi*3.1*x))*np.minimum(1,np.minimum(x,(b-a)-x)*14),a,g)
def frz(at,g=.2):
    for i in range(16): add(beep(1800+rng.random()*2400,.05),at+i*.045,g*.45)
    add(shing(),at,g)
def gust(a,b,g=.2): n=int((b-a)*sr);x=np.arange(n)/sr;y=bp(rng.normal(size=n),250,1500)*(.6+.4*np.sin(2*np.pi*.6*x+1));add(y*np.minimum(1,np.minimum(x,(b-a)-x)*8),a,g)
def hiss(a,b,g=.12): n=int((b-a)*sr);x=np.arange(n)/sr;add(bp(rng.normal(size=n),3500,9500)*(.7+.3*np.sin(2*np.pi*3*x))*np.minimum(1,np.minimum(x,(b-a)-x)*10),a,g)
def bang2(g=1): x=t(.3);return (np.sin(2*np.pi*(120*x-90*x*x))*np.exp(-x*13)+lpf(rng.normal(size=len(x)),1200)*np.exp(-x*26)*.9)*g
def bangs(a,b,st,g):
    k=a
    while k<b: add(bang2(),k,g);k+=st
def buzz(a,b,g):
    n=int((b-a)*sr);x=np.arange(n)/sr;f=190+25*np.sin(2*np.pi*1.7*x)+12*np.sin(2*np.pi*6*x);p=2*np.pi*np.cumsum(f)/sr;add(lpf(np.sign(np.sin(p))+.5*np.sin(2*p),2400)*(.65+.35*np.sin(2*np.pi*1.3*x))*np.minimum(1,np.minimum(x*3,(b-a-x)*6)),a,g)

def tick(at,g=.3): add(click(1800),at,g)
def rattle(a,b,g=.5,f=.48):
    k=a
    while k<b-.08: add(click(900),k,g*1.2);add(thunk(),k+.03,g*.6);k+=f
add(boom(),0,.5);add(shing(),.02,.12);gust(0,D-.2,.1);rattle(.1,C[0],.4,.24)
for c in C: add(whoosh(),c-.22,.3);add(boom(),c,.16)
rattle(C[0]+.1,C[1],.35,.24);add(bang(),C[0],.2)
rattle(C[1]+.05,C[2],.65,.42);add(beep(180,.3),w(11),.16)
add(thunk(),w(15)+.05,.7);add(click(1400),w(15)+.05,.8);add(shing(),w(15)+.1,.18)
rattle(C[3]+.05,C[4],.45,.48);add(beep(220,.25),w(19),.16)
add(shing(),w(29),.24);add(beep(880),w(29),.12);rattle(C[4]+.1,C[5]-.2,.2,.3)
add(click(1400),w(32)+.1,.9);add(thunk(),w(32)+.13,.7);add(beep(988,.1),w(32)+.15,.13)
hum(C[6]+.12,C[6]+.85,.2);add(thunk(),C[6]+.86,.35);gust(C[6]+.3,C[9]-.05,.12)
add(whoosh(.3),C[7]+.05,.45);add(click(900),w(42)+.05,.9);add(thunk(),w(42)+.1,.7);add(creak(.35),w(43),.16)
add(thunk(),C[8]+.05,.5)
for i,f in enumerate([523,659,784,1046]): add(beep(f,.14),C[8]+.03+i*.07,.14)
for i in range(4): tick(C[9]+.1+i*.2,.6)
add(beep(180,.3),w(48),.15)
for i in range(3): add(thunk(),C[10]+.1+i*.24,.25)
add(click(900),w(54),.8);add(creak(.35),w(54)+.1,.15);add(beep(1046,.14),w(57),.13)
add(beep(1046,.09),C[11]+.05,.1);add(beep(1568,.16),C[11]+.15,.1)
engine_at=C[11]+.1
k=engine_at
while k<D-.3: add(boom(),k,.3);add(boom(),k+.2,.2);k+=.75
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
