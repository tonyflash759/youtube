import json,re
src=open('/home/user/youtube/studio/engine/hyperframes/example.html').read()
T=json.load(open('web/timing.json'))['words'];w=lambda i:T[i][1]
D=17.2;f=lambda t:round(t*30)/30
C={1:w(6)-.06,2:w(12)-.06,3:w(16)-.06,4:w(25)-.06,5:w(26)-.06,6:w(32)-.06,7:w(35)-.06,8:w(39)-.06,9:w(50)-.06}
cuts=[f(C[i]) for i in(1,2,5,6,8,9)]
h=2/15
panes=[];b=[0]+cuts+[D]
for i in range(7):
    a=b[i]-(h if i else 0);e=b[i+1]+(h if i<6 else 0);panes.append((a,e-a))
json.dump([[round(x*30) for x in b]],open('segs.json','w'))
spl=lambda s:''.join('&nbsp;' if c==' ' else f'<i>{c}</i>' for c in s)
H=[('TORNADO',0,1.5,120,250,'gold'),('BEHIND YOU!',0,1.5,385,190,'fire'),
('HIDE UNDER',w(8)-.05,C[2],110,170,'white'),('THE BRIDGE?',w(10)-.05,C[2],290,190,'gold'),
('YOU SAID YES?',w(16),w(19)+.3,130,165,'white'),('FLYING DEBRIS!',w(23)-.03,C[4],130,170,'fire'),
('GET INSIDE!',w(29),C[6],130,205,'ice'),('OUT OF TIME?',w(32),C[7],120,180,'gold'),
('PULL OVER',w(35),C[8],110,200,'white'),('AND PARK!',w(38)-.05,C[8],320,200,'ice'),
('STAY BUCKLED',w(39),w(41),120,170,'white'),('HEAD DOWN!',w(43)-.05,w(47)-.05,120,205,'gold'),('COVER IT!',w(48)-.03,C[9],120,215,'ice'),
('NEW CAR SECRET DAILY',C[9]+.05,D,130,112,'white'),('NEXT: TIRES THAT FLOAT!',C[9]+.3,D,560,100,'gold')]
hs=''.join(f'<div id="h{i+1}" class="clip head" data-start="{s:.3f}" data-duration="{e-s:.3f}" data-track-index="{40+i}" style="top:{y}px;font-size:{z}px"><div class="hw {c}">{spl(t)}</div></div>\n' for i,(t,s,e,y,z,c) in enumerate(H))
ch=[];c=[]
for i,x in enumerate(T):
    c.append(i);n=T[i+1] if i+1<len(T) else None
    if not n or n[3]!=x[3] or len(c)==3 or re.search(r'[,?.!]$',x[0]): ch.append(c);c=[]
cap=''
for g,k in enumerate(ch):
    e=min(T[k[-1]][2]+.45,w(ch[g+1][0])-.03 if g+1<len(ch) else D)
    cap+=f'<div class="cg" id="g{g}" data-s="{w(k[0])}" data-e="{e:.3f}">'+''.join(f'<span class="w" id="w{i}">{re.sub("[.,]$","",T[i][0].upper())}</span>' for i in k)+'</div>\n'
vids=''.join(f'<div class="pan" id="p{i}" style="z-index:{i+1};visibility:visible" data-layout-allow-overflow><video id="v{i}" class="clip" src="assets/s{i}.mp4" data-start="{a:.4f}" data-duration="{d:.4f}" data-track-index="{i}" muted playsinline></video></div>\n' for i,(a,d) in enumerate(panes))
css=src[:src.index('<div id="root"')]
css=re.sub(r'#pa\{.*?\}#pb\{.*?\}#pc\{.*?\}','',css).replace('top:370px','top:250px').replace('width:350px;height:170px','width:380px;height:200px').replace('font:112px/150px','font:130px/180px').replace('#caps{position:absolute;left:0;top:1330px','#caps{position:absolute;left:0;top:1200px').replace('font:900 98px/1','font:900 104px/1')
css=css.replace('</style>','#sub{position:absolute;left:200px;top:290px;width:680px;height:190px;border-radius:52px;border:7px solid #fff;background:#ff0033;color:#fff;font:134px/172px "Anton Local";text-align:center;z-index:21}\n</style>')
body=f'''<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-fps="30" data-width="1080" data-height="1920">
<div id="stage">
{vids}</div>
<div id="flash"></div><div id="dots"></div>
{hs}<div id="pills" class="clip" data-start="{w(13)-.05:.3f}" data-duration="{C[3]-w(13)+.05:.3f}" data-track-index="60"><div class="pill" id="yes">YES</div><div class="pill" id="no">NO</div></div>
<div id="subw" class="clip" data-start="{C[9]+.05:.3f}" data-duration="{D-C[9]-.05:.3f}" data-track-index="61"><div id="sub">SUBSCRIBE</div></div>
<div id="caps" class="clip" data-start="0" data-duration="{D}" data-track-index="62" data-track-kind="captions">
{cap}</div>
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="63" data-volume="1"></audio>
</div>
'''
js=src[src.index('<script>\nwindow.__t'):]
js=re.sub(r'W=\[\[.*?\]\];','W='+json.dumps([[x[0],x[1],x[2]] for x in T])+';',js,count=1)
wh=''.join(f'whip("#p{i}","#p{i+1}",{c-h:.4f},{1 if i%2==0 else -1});' for i,c in enumerate(cuts))
js=re.sub(r'whip\("#pa".*?\n',lambda m:wh+'\n',js,count=1)
i=js.index('slam("#h3"');j=js.index('// captions')
fr=['{y:-160,rotation:-14,opacity:0}','{scale:0,opacity:0}','{x:-220,opacity:0}','{y:130,scale:.4,opacity:0}','{scale:2.6,opacity:0}']
sl=''.join(f'slam("#h{k+1}",{H[k][1]:.3f},{fr[4] if k==5 else fr[k%4]});' for k in range(2,len(H)))
fl=[(2,.1,1.4),(6,w(24),C[4]-.15)]
js=js[:i]+sl+'\nfor(const [h,a,b] of '+json.dumps([[f'#h{a}',b,c] for a,b,c in fl])+')for(let t=a,k=0;t<b;t+=.1,k++)tl.to(h+" i",{color:n=>["#ffe14d","#ff9a1a","#ff5a10"][(n+k)%3],duration:.09,ease:"none"},t);\n'+f'''tl.fromTo("#yes",{{scale:0}},{{scale:1,duration:.22,ease:"back.out(2)"}},{w(13)-.03:.3f});tl.fromTo("#no",{{scale:0}},{{scale:1,duration:.22,ease:"back.out(2)"}},{w(15)-.03:.3f});
tl.fromTo("#sub",{{scale:0}},{{scale:1,duration:.25,ease:"back.out(2)"}},{C[9]+.1:.3f});tl.to("#sub",{{scale:1.06,duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{C[9]+.5:.3f});
'''+js[j:]
js=js.replace('z=9+r()*20','z=22+r()*38').replace('background:${','box-shadow:0 0 26px #ff9a1a;background:${')
hit=w(23)+.02
i=js.index('burst(540,1430');j=js.index('window.__timelines["main"]')
js=js[:i]+f'''burst(540,260,{w(8):.3f},22,620,2);burst(560,900,{hit:.3f},64,1000,4);burst(540,250,{w(29):.3f},22,620,5);burst(540,230,{w(43):.3f},22,620,6);burst(540,380,{C[9]+.12:.3f},30,700,7);
tl.fromTo("#flash",{{opacity:.75}},{{opacity:0,duration:.22,immediateRender:false}},{hit:.3f});
for(const c of {json.dumps([round(C[k],3) for k in(3,4,7)])})tl.fromTo("#flash",{{opacity:.4}},{{opacity:0,duration:.1,immediateRender:false}},c);
const r=rnd(9);for(let k=0;k<16;k++){{const q=44*Math.exp(-k*.2);tl.set("#stage",{{x:(r()-.5)*q*2,y:(r()-.5)*q*2,scale:1.05}},{hit:.3f}+k/30)}}tl.set("#stage",{{x:0,y:0,scale:1}},{hit:.3f}+16/30);
'''+js[j:]
open('hfc/index.html','w').write(css+body+js)
print(cuts,panes)
