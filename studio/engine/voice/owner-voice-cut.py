import numpy as np,soundfile as sf
a,sr=sf.read('owner_raw.wav')
def env(t):i=int(t*sr);return np.sqrt((a[max(0,i-240):i+240]**2).mean())
def quiet(t,w=.07):
    c=np.arange(t-w,t+w,.004);return float(c[np.argmin([env(x) for x in c])])
def trim(s,t,th=.008):
    while env(s)<th and s<t:s+=.01
    while env(t)<th and t>s:t-=.01
    return s-.05,t+.09
# (start,end,gap after, snap start, snap end)
P=[(6.0,7.6,.12),(7.6,9.1,.30),(9.2,10.1,.18),(10.1,11.9,.02),(12.4,14.75,.28),(14.85,16.95,.22),(17.2,18.6,.16),(18.6,20.5,.26)]
out=[]
def add(x,gap):
    f=int(.008*sr);x=x.copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);out.append(x);out.append(np.zeros(int(gap*sr)))
for s,t,g in P:
    s,t=trim(s,t);add(a[int(s*sr):int(t*sr)],g)
# "But you" + "still can't see the road"
s,_=trim(26.2,27);c1=quiet(26.80);c2=quiet(27.18);print('splice1',c1,c2,env(c1),env(c2))
_,t=trim(27.5,28.95);x=a[int(s*sr):int(c1*sr)];y=a[int(c2*sr):int(t*sr)]
f=int(.015*sr);r=np.linspace(0,1,f);j=np.concatenate([x[:-f],x[-f:]*(1-r)+y[:f]*r,y[f:]]);add(j,.24)
for s,t,g in [(29.4,31.0,.14),(31.1,32.95,.10),(33.05,35.0,.22),(35.1,37.2,.24)]:
    s,t=trim(s,t);add(a[int(s*sr):int(t*sr)],g)
s,_=trim(37.5,38.1);c=quiet(38.12);add(a[int(s*sr):int(c*sr)],.03)
s,t=trim(39.1,41.6);add(a[int(s*sr):int(t*sr)],.26)
s,t=trim(42.05,45.0);add(a[int(s*sr):int(t*sr)],.26)
s,t=trim(45.1,47.9);add(a[int(s*sr):int(t*sr)],0)
o=np.concatenate(out);sf.write('cut.wav',o,sr);print(len(o)/sr)
