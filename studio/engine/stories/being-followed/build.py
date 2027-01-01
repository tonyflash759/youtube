import json,re,sys
sys.path.insert(0,'.')
tj=json.load(open('/tmp/claude-0/s/954061900213/scratchpad/v25/web/timing.json'))
import subprocess,ast
raw=open('/tmp/claude-0/s/954061900213/scratchpad/hfs/words.txt').read();W=ast.literal_eval(raw)
w=lambda i:W[i][2]
END=18.2
S=[0,w(4)-.06,w(9)-.06,w(18)-.06,w(30)-.06,w(37)-.06,w(43)-.06,w(54)-.06,END]
# ---------- shared art ----------
DEFS='''<defs>
<radialGradient id="P-gl"><stop offset="0" stop-color="#fff"/><stop offset=".18" stop-color="#fff3c0" stop-opacity=".95"/><stop offset=".5" stop-color="#ffc24a" stop-opacity=".35"/><stop offset="1" stop-color="#ff9a1a" stop-opacity="0"/></radialGradient>
<radialGradient id="P-rg"><stop offset="0" stop-color="#ff2a50" stop-opacity=".9"/><stop offset="1" stop-color="#ff2a50" stop-opacity="0"/></radialGradient>
<radialGradient id="P-bg"><stop offset="0" stop-color="#3a8aff" stop-opacity=".95"/><stop offset="1" stop-color="#3a8aff" stop-opacity="0"/></radialGradient>
<linearGradient id="P-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12083a"/><stop offset=".55" stop-color="#3a1a8a"/><stop offset="1" stop-color="#e0489a"/></linearGradient>
<linearGradient id="P-beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff2b0" stop-opacity=".75"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></linearGradient>
<linearGradient id="P-beamv" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff2b0" stop-opacity=".8"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></linearGradient>
<linearGradient id="P-sk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd9b8"/><stop offset="1" stop-color="#f0a47c"/></linearGradient>
<linearGradient id="P-hood" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb02a"/><stop offset="1" stop-color="#f0701a"/></linearGradient>
<linearGradient id="P-he" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4af0e0"/><stop offset="1" stop-color="#0a9aa8"/></linearGradient>
<linearGradient id="P-vi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff3a5a"/><stop offset="1" stop-color="#8a0a2a"/></linearGradient>
</defs>'''
def side(id,c,hoodie=False):
    return f'''<g id="{id}"><ellipse cx="262" cy="198" rx="250" ry="16" fill="#000" opacity=".4"/><polygon points="498,108 1000,40 1000,230 498,136" fill="url(#P-beam)"/>
<path d="M18 132Q18 96 70 88L146 80Q188 26 258 24L332 24Q386 28 422 82L482 92Q508 98 508 132L508 152Q508 164 492 164L32 164Q18 164 18 152Z" fill="url(#P-{c})"/><path d="M164 80Q196 42 250 41L252 80Z M268 41L328 41Q368 44 396 80L268 80Z" fill="#1a1444"/>
<path d="M268 41L328 41Q340 42 350 47L318 80L268 80Z" fill="#8ad4ff" opacity=".35"/>{'<path d="M282 80Q280 48 304 48Q328 48 326 80Z" fill="#05030f"/>' if hoodie else '<circle cx="306" cy="62" r="15" fill="#ffcba0"/><path d="M290 60Q292 42 308 44Q324 46 322 58Z" fill="#6a2a12"/><path d="M286 80Q290 74 306 74Q322 74 326 80Z" fill="#ffa02a"/>'}
<path d="M20 128H506" stroke="#fff" stroke-width="5" opacity=".28"/><rect x="226" y="98" width="34" height="8" rx="4" fill="#fff" opacity=".6"/><rect x="14" y="104" width="18" height="24" rx="6" fill="#ff3040"/><rect x="484" y="102" width="26" height="24" rx="9" fill="#fff6c8"/>
<g class="P-wh"><circle cx="122" cy="162" r="39" fill="#100c20"/><circle cx="122" cy="162" r="21" fill="#dfe6ff"/><path d="M122 143V181M103 162H141" stroke="#5a5a8a" stroke-width="6"/></g><g class="P-wh"><circle cx="404" cy="162" r="39" fill="#100c20"/><circle cx="404" cy="162" r="21" fill="#dfe6ff"/><path d="M404 143V181M385 162H423" stroke="#5a5a8a" stroke-width="6"/></g></g>'''
FRONT='''<ellipse cx="300" cy="392" rx="300" ry="26" fill="#000" opacity=".5"/><rect x="54" y="300" width="92" height="96" rx="20" fill="#08060f"/><rect x="454" y="300" width="92" height="96" rx="20" fill="#08060f"/>
<path d="M150 150L196 30Q202 16 220 16L380 16Q398 16 404 30L450 150Z" fill="#5a0a20"/><path d="M172 148L210 44Q214 34 226 34L374 34Q386 34 390 44L428 148Z" fill="#120a28"/><path d="M240 148Q232 62 300 60Q368 62 360 148Z" fill="#000"/><path d="M272 104L292 110M328 104L308 110" stroke="#ff3a4a" stroke-width="7" stroke-linecap="round"/>
<path d="M44 220Q48 158 150 148L450 148Q552 158 556 220L560 330Q560 352 536 352L64 352Q40 352 40 330Z" fill="url(#P-vi)"/><path d="M180 156L150 236M420 156L450 236" stroke="#5a0a20" stroke-width="6"/><path d="M190 250H410L390 316H210Z" fill="#150818"/><path d="M200 268H400M206 288H394" stroke="#6a4a5a" stroke-width="5"/><rect x="250" y="322" width="100" height="24" rx="5" fill="#eee"/>
<ellipse cx="116" cy="236" rx="52" ry="30" fill="#fff8d8"/><ellipse cx="484" cy="236" rx="52" ry="30" fill="#fff8d8"/>'''
GLOW='<circle class="P-glow" cx="116" cy="236" r="230" fill="url(#P-gl)"/><circle class="P-glow" cx="484" cy="236" r="230" fill="url(#P-gl)"/>'
def face(happy=False):
    return f'''<g id="P-bodyg"><path d="M-330 620Q-330 300 -120 262L120 262Q330 300 330 620Z" fill="url(#P-hood)"/><path d="M-120 262Q0 350 120 262L90 236L-90 236Z" fill="#d85a10"/><path d="M-40 330V420M40 330V420" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>
<g id="P-head"><rect x="-58" y="150" width="116" height="120" rx="40" fill="#e0956c"/><ellipse cx="-172" cy="10" rx="30" ry="42" fill="#f0a47c"/><ellipse cx="172" cy="10" rx="30" ry="42" fill="#f0a47c"/><path d="M-166 -60Q-166 -210 0 -210Q166 -210 166 -60L160 70Q140 218 0 222Q-140 218 -160 70Z" fill="url(#P-sk)"/>
<path d="M-184 -20Q-214 -246 -30 -252Q40 -290 110 -240Q214 -214 182 -20Q168 -60 158 -110Q110 -92 70 -140Q20 -96 -50 -136Q-96 -88 -152 -100Q-172 -60 -184 -20Z" fill="#5a2410"/><path d="M-120 -200Q-40 -240 30 -216" stroke="#9a4a20" stroke-width="14" fill="none" stroke-linecap="round"/>
<g id="P-eyes"><ellipse cx="-68" cy="-8" rx="50" ry="58" fill="#fff"/><ellipse cx="68" cy="-8" rx="50" ry="58" fill="#fff"/><g id="P-pup"><circle cx="-68" cy="-8" r="23" fill="#1a1030"/><circle cx="68" cy="-8" r="23" fill="#1a1030"/><circle cx="-60" cy="-17" r="8" fill="#fff"/><circle cx="76" cy="-17" r="8" fill="#fff"/></g></g>
<g id="P-brow" stroke="#5a2410" stroke-width="20" stroke-linecap="round"><path d="M-116 -76L-44 -100"/><path d="M116 -76L44 -100"/></g><path d="M-8 30Q-22 64 6 68" stroke="#d07a50" stroke-width="10" fill="none" stroke-linecap="round"/>
<g id="P-mouth"><ellipse cx="0" cy="136" rx="52" ry="44" fill="#5a0f22"/><path d="M-36 112Q0 100 36 112L32 126H-32Z" fill="#fff"/><ellipse cx="0" cy="162" rx="30" ry="14" fill="#ff6a7a"/></g><path id="P-sweat" d="M136 -96Q158 -60 136 -46Q114 -60 136 -96Z" fill="#8ae4ff"/></g>'''
def top(c,cls=''):
    return f'''<svg viewBox="-120 -330 240 440" width="240" height="440"><path d="M-34 -84L-96 -320H96L34 -84Z" fill="url(#P-beamv)"/><rect x="-46" y="-92" width="92" height="184" rx="30" fill="url(#P-{c})"/><rect x="-36" y="-46" width="72" height="40" rx="12" fill="#161038"/><rect x="-36" y="44" width="72" height="26" rx="10" fill="#161038"/><rect x="-34" y="-2" width="68" height="42" rx="8" fill="#fff" opacity=".18"/><circle cx="-30" cy="-84" r="10" fill="#fff6c8"/><circle cx="30" cy="-84" r="10" fill="#fff6c8"/><rect x="-38" y="82" width="22" height="10" rx="4" fill="#ff3040"/><rect x="16" y="82" width="22" height="10" rx="4" fill="#ff3040"/></svg>'''
HOUSE='''<g><rect x="-8" y="150" width="436" height="330" rx="10" fill="#ffd9a0"/><path d="M-50 168L210 -20L470 168Z" fill="#e8483a"/><path d="M-50 168L210 -20L470 168L430 168L210 12L-10 168Z" fill="#ff7a5a"/><rect x="330" y="10" width="54" height="110" fill="#b03a30"/><rect x="164" y="300" width="96" height="180" rx="10" fill="#6a2a5a"/><circle cx="240" cy="394" r="8" fill="#ffe14d"/><g fill="#fff3a0"><rect x="36" y="230" width="96" height="96" rx="8"/><rect x="292" y="230" width="96" height="96" rx="8"/></g><path d="M84 230V326M36 278H132M340 230V326M292 278H388" stroke="#a0602a" stroke-width="8"/></g>'''
def city(seed,n=9,y=900,hmax=420,op=1):
    import random;R=random.Random(seed);o='';x=-60
    while x<2300:
        bw=R.randint(120,200);h=R.randint(min(160,hmax//2),hmax);col=R.choice(['#1c1256','#24186a','#160e46'])
        o+=f'<rect x="{x}" y="{y-h}" width="{bw}" height="{h+10}" fill="{col}"/>'
        for a in range(x+18,x+bw-24,36):
            for b in range(y-h+22,y-20,44):
                if R.random()>.45:o+=f'<rect x="{a}" y="{b}" width="18" height="24" rx="3" fill="{R.choice(["#ffd98a","#8ae4ff","#ff9ad8"])}" opacity=".8"/>'
        x+=bw+R.randint(4,16)
    return f'<g opacity="{op}">{o}</g>'
shake=re.search(r'<script>(.*?)</script>\s*</body>',open('compositions/components/camera-shake.html').read(),re.S).group(1)
shake=shake[:shake.index('/* ---- self-preview')]+'})();'
TITLE='''.t{position:absolute;left:0;width:1080px;text-align:center;font-family:"League Gothic",sans-serif;line-height:.92;color:#fff;-webkit-text-stroke:22px #0c0524;paint-order:stroke fill;text-transform:uppercase;letter-spacing:.01em;opacity:0}'''
def scene(k,body,js,css='',shakejs=False):
    P=f's{k}';d=S[k]-S[k-1]
    h=f'''<template>
<style>#{P}-w{{position:absolute;inset:0;overflow:hidden;background:#12083a}}#{P}-w svg.full{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible}}#{P}-cam{{position:absolute;inset:0;will-change:transform}}{TITLE}{css}#root{{position:absolute;inset:0}}</style>
<div id="root" data-composition-id="{P}" data-width="1080" data-height="1920"><div id="{P}-w" class="clip" data-start="0" data-duration="{d:.3f}" data-track-index="0">{body}</div></div>
<script>{shake if shakejs else ''}(function(){{const D={d:.3f},q=s=>"#{P}-"+s;const tl=gsap.timeline({{paused:true}});
const slam=(id,t,o)=>{{o=o||{{}};tl.fromTo(q(id),{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"expo.out"}},t);tl.to(q(id),{{x:6,y:-5,duration:.033}},t+.3);tl.to(q(id),{{x:-4,y:4,duration:.033}},t+.333);tl.to(q(id),{{x:0,y:0,duration:.033}},t+.366)}};
const whip=(dir)=>{{const p={{b:16}};tl.fromTo(q("cam"),{{x:dir*1080}},{{x:0,duration:.3,ease:"expo.out"}},0);tl.fromTo(q("cam"),{{filter:"blur(14px)"}},{{filter:"blur(0px)",duration:.22,ease:"power3.out"}},0)}};
{js}
window.__timelines=window.__timelines||{{}};window.__timelines["{P}"]=tl}})();</script>
</template>'''.replace('P-',P+'-')
    open(f'compositions/{P}.html','w').write(h)
L=lambda i,k:round(w(i)-S[k-1],3)
# ---------- 1 and 5: dashboard view ----------
def dash(k,title,a,b,js):
    body=f'''<div id="P-cam" ><svg class="full" viewBox="0 0 1080 1920">{DEFS}<rect x="-80" y="-80" width="1240" height="2080" fill="#1c1048"/>
<clipPath id="P-win"><path d="M70 610Q540 560 1010 610L1060 1010Q540 1050 20 1010Z"/></clipPath><g clip-path="url(#P-win)"><rect y="540" width="1080" height="520" fill="url(#P-sky)"/><g id="P-city" filter="blur(3px)"><g transform="translate(-200,20) scale(.7)">{city(k,y=1130,hmax=420)}</g></g><path d="M330 810H560L1000 1060H-240Z" fill="#241a4a"/><g stroke="#ffe14d" stroke-width="12" stroke-dasharray="46 40" id="P-lane"><path d="M500 812L640 1060"/></g><circle cx="330" cy="860" r="420" fill="url(#P-rg)" opacity=".55"/>
<g id="P-vil"><g transform="translate(-300,-236)">{FRONT}{GLOW}</g></g></g><path d="M70 610Q540 560 1010 610L1060 1010Q540 1050 20 1010Z" fill="none" stroke="#0c0628" stroke-width="30"/>
<path d="M-20 1020Q540 1060 1100 1020V1990H-20Z" fill="#2c1a6a"/><rect x="60" y="1060" width="380" height="900" rx="90" fill="#3c2690"/><rect x="130" y="960" width="240" height="150" rx="50" fill="#4a30ac"/><rect x="520" y="1030" width="440" height="930" rx="100" fill="#3c2690"/><rect x="600" y="800" width="290" height="240" rx="70" fill="#4a30ac"/>
<g id="P-man"><g transform="translate(712,930) scale(1.0)">{face()}</g></g>
<g id="P-wheel"><path d="M420 1960Q430 1560 742 1550Q1054 1560 1064 1960" fill="none" stroke="#0e0a20" stroke-width="58"/><path d="M420 1960Q430 1560 742 1550Q1054 1560 1064 1960" fill="none" stroke="#3a3468" stroke-width="16"/><g fill="url(#P-sk)"><rect x="440" y="1560" width="120" height="130" rx="52" transform="rotate(-38 500 1620)"/><rect x="926" y="1560" width="120" height="130" rx="52" transform="rotate(38 986 1620)"/></g><path d="M462 1600l60 -34M476 1634l62 -36M1022 1600l-60 -34M1008 1634l-62 -36" stroke="#d07a50" stroke-width="7" stroke-linecap="round"/></g>
<rect id="P-red" x="-80" y="-80" width="1240" height="2080" fill="#ff1a3a" opacity="0"/></svg></div>{title}'''
    scene(k,body,js+('''
'''+"try{cameraShake(tl,q('cam'),{profile:'handheld-tele-mild',duration:D,intensity:%s})}catch(e){console.warn('shake',e.message)}"%(1.2 if k==1 else 2)),css='',shakejs=True)
idle='''
tl.fromTo(q("city"),{x:0},{x:-60,duration:D,ease:"none"},0);tl.fromTo(q("lane")+" path",{strokeDashoffset:0},{strokeDashoffset:-520,duration:D,ease:"none"},0);
tl.fromTo("."+"%s-glow",{opacity:.75},{opacity:1,duration:.11,repeat:Math.floor(D/.11)-1,yoyo:true,ease:"none"},0);
tl.fromTo(q("sweat"),{y:-10,opacity:1},{y:150,opacity:.2,duration:.9,ease:"power1.in"},.15);'''
dash(1,'''<div id="P-t1" class="t" style="top:170px;font-size:200px">Someone's</div><div id="P-t2" class="t" style="top:338px;font-size:200px;color:#ffe14d">following you!</div>''',0,0,idle.replace('%s','s1')+'''
tl.set([q("t1"),q("t2")],{opacity:1},0);tl.fromTo(q("t2"),{scale:1.04},{scale:1,duration:.3,ease:"expo.out"},0);
tl.fromTo(q("vil"),{x:330,y:830,scale:.74},{x:330,y:850,scale:1.0,duration:D,ease:"power1.in"},0);
tl.fromTo(q("pup"),{x:-16,y:-8},{x:-22,y:-14,duration:.3,ease:"power2.out"},0);tl.to(q("pup"),{x:6,y:6,duration:.12,ease:"power3.out"},.62);tl.to(q("pup"),{x:-22,y:-12,duration:.12,ease:"power3.out"},1.0);
tl.fromTo(q("head"),{rotation:-3,x:-6},{rotation:2,x:6,duration:.5,ease:"sine.inOut",svgOrigin:"0 200"},0);tl.to(q("head"),{rotation:-4,x:-10,duration:.3,ease:"power2.out",svgOrigin:"0 200"},.95);
tl.fromTo(q("mouth"),{scaleY:.8,svgOrigin:"0 136"},{scaleY:1.25,duration:.16,repeat:5,yoyo:true,ease:"sine.inOut",svgOrigin:"0 136"},0);''')
dash(5,'''<div id="P-t1" class="t" style="top:230px;font-size:250px">Still there?</div><div id="P-t2" class="t" style="top:170px;font-size:190px;color:#ff6a7a">Probably<br>no accident</div>''',0,0,idle.replace('%s','s5')+f'''
slam("t1",0);tl.to(q("t1"),{{opacity:0,y:-60,duration:.12,ease:"power2.in"}},{L(33,5)-.1});slam("t2",{L(34,5)});
tl.fromTo(q("vil"),{{x:330,y:850,scale:1.0}},{{x:330,y:900,scale:1.35,duration:D,ease:"power1.in"}},0);tl.fromTo(q("red"),{{opacity:0}},{{opacity:.16,duration:.28,repeat:{int((S[5]-S[4])/.28)-1},yoyo:true,ease:"sine.inOut"}},0);
tl.fromTo(q("pup"),{{x:0,y:4}},{{x:-24,y:-12,duration:.14,ease:"power3.out"}},.12);tl.to(q("pup"),{{x:2,y:8,duration:.14,ease:"power3.out"}},{L(34,5)});
tl.fromTo(q("head"),{{rotation:3,x:6}},{{rotation:-5,x:-14,duration:.25,ease:"back.out(1.6)",svgOrigin:"0 200"}},.1);tl.to(q("head"),{{rotation:3,x:4,duration:.25,ease:"back.out(1.6)",svgOrigin:"0 200"}},{L(34,5)});
tl.fromTo(q("mouth"),{{scaleY:.5,scaleX:.8,svgOrigin:"0 136"}},{{scaleY:1.3,scaleX:1,duration:.2,ease:"back.out(2)",svgOrigin:"0 136"}},{L(34,5)});
tl.fromTo(q("brow"),{{y:10}},{{y:-10,duration:.15,ease:"back.out(2)"}},.12);''')
# ---------- 2: the choice ----------
scene(2,f'''<div id="P-cam"><svg class="full" viewBox="0 0 1080 1920">{DEFS}<rect width="1080" height="1920" fill="url(#P-sky)"/>
<g id="P-a"><path d="M-10 -10H1090V850L-10 1000Z" fill="#ff6a3a"/><path d="M-10 -10H1090V850L-10 1000Z" fill="url(#P-rg)" opacity=".35"/><path d="M-10 880Q400 820 1090 760V850L-10 1000Z" fill="#7a2a4a"/><g transform="translate(330,440) scale(.9)">{HOUSE}</g></g>
<g id="P-b"><path d="M-10 1012L1090 862V1930H-10Z" fill="#0f8a9a"/><path d="M-10 1390H1090V1930H-10Z" fill="#241a4a"/><path d="M-10 1800H1090" stroke="#ffe14d" stroke-width="16" stroke-dasharray="90 60" id="P-ln"/><g transform="translate(0,380)">{city(4,y=1012,hmax=130)}</g><g id="P-car" transform="translate(190,1455)"><g transform="scale(1.3)">{side("P-hero","he")}</g></g></g></svg>
<div id="P-t1" class="t" style="top:292px;font-size:190px">Drive home?</div><div id="P-t2" class="t" style="top:1000px;font-size:190px;color:#8affea">Keep going?</div><div id="P-or" class="t" style="top:838px;font-size:150px;color:#ffe14d">or</div></div>''',f'''
tl.fromTo(q("a"),{{x:-1100}},{{x:0,duration:.28,ease:"expo.out"}},0);tl.fromTo(q("b"),{{x:1100}},{{x:0,duration:.3,ease:"expo.out"}},.22);slam("t1",.02);slam("or",{L(6,2)});slam("t2",{L(7,2)});
tl.fromTo(q("ln"),{{strokeDashoffset:0}},{{strokeDashoffset:900,duration:D,ease:"none"}},0);tl.fromTo(q("hero"),{{y:0}},{{y:-5,duration:.09,repeat:{int((S[2]-S[1])/.09)-1},yoyo:true,ease:"none"}},0);tl.fromTo("."+"s2-wh",{{rotation:0,transformOrigin:"50% 50%"}},{{rotation:720,duration:D,ease:"none",transformOrigin:"50% 50%"}},0);''')
# ---------- 3: never home ----------
scene(3,f'''<div id="P-cam"><svg class="full" viewBox="0 0 1080 1920">{DEFS}<rect width="1080" height="1920" x="0" fill="url(#P-sky)"/><rect x="-400" y="-10" width="1900" height="1300" fill="url(#P-sky)"/><circle cx="880" cy="640" r="70" fill="#fff3c8"/><g id="P-far">{city(7,y=1100,hmax=260,op=.75)}</g>
<rect x="-400" y="1090" width="1900" height="230" fill="#2a7a5a"/><g transform="translate(560,640) scale(1.02)">{HOUSE}</g><rect x="-400" y="1230" width="1900" height="700" fill="#2a2050"/><path d="M-400 1240H1500" stroke="#8a7ac0" stroke-width="18"/><path d="M-400 1760H1500" stroke="#ffe14d" stroke-width="16" stroke-dasharray="90 60"/>
<g id="P-hc"><g transform="translate(470,1095) scale(.98)">{side("P-hero","he")}</g></g><g id="P-vc"><g transform="translate(-110,1470) scale(1.2)">{side("P-vill","vi",True)}</g></g>
<g id="P-pin"><path d="M770 1010Q640 860 640 770A130 130 0 0 1 900 770Q900 860 770 1010Z" fill="#ff2a4a" stroke="#fff" stroke-width="12"/><circle cx="770" cy="770" r="52" fill="#fff"/></g>
<g id="P-x" stroke-linecap="round" fill="none"><path class="P-xs" d="M560 620L1000 1060" stroke="#fff" stroke-width="86" pathLength="100"/><path class="P-xs" d="M1000 620L560 1060" stroke="#fff" stroke-width="86" pathLength="100"/><path class="P-xs" d="M560 620L1000 1060" stroke="#ff1a3a" stroke-width="58" pathLength="100"/><path class="P-xs" d="M1000 620L560 1060" stroke="#ff1a3a" stroke-width="58" pathLength="100"/></g></svg></div>
<div id="P-t1" class="t" style="top:230px;font-size:290px;color:#ff4a5a">Never!</div><div id="P-t2" class="t" style="top:210px;font-size:170px">Now they know<br>your address</div>''',f'''whip(1);
slam("t1",.03);tl.to(q("t1"),{{opacity:0,y:-60,duration:.12,ease:"power2.in"}},{L(12,3)-.05});slam("t2",{L(12,3)+.05});
tl.fromTo(q("hc"),{{x:-900}},{{x:0,duration:.75,ease:"power3.out"}},0);tl.fromTo(q("vc"),{{x:-900}},{{x:0,duration:1.0,ease:"power2.out"}},{L(12,3)-.15});
tl.fromTo(".s3-wh",{{rotation:0,transformOrigin:"50% 50%"}},{{rotation:900,duration:1,ease:"power2.out",transformOrigin:"50% 50%"}},0);
tl.set(".s3-xs",{{strokeDasharray:"100 120"}},0);tl.fromTo(".s3-xs",{{strokeDashoffset:110}},{{strokeDashoffset:0,duration:.16,stagger:.05,ease:"power3.out"}},{L(11,3)-.05});tl.to(q("x"),{{opacity:0,duration:.12}},{L(15,3)-.12});
tl.fromTo(q("pin"),{{y:-900,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"bounce.out"}},{L(15,3)});
tl.fromTo(q("cam"),{{scale:1}},{{scale:1.12,duration:D-.35,ease:"power2.inOut",transformOrigin:"70% 55%"}},.3);''')
# ---------- 4: four right turns ----------
blocks=''
import random;R=random.Random(5)
for bx in range(-3,4):
    for by in range(-3,4):
        x=bx*620+230;y=by*620+670
        blocks+=f'<div class="bk" style="left:{x}px;top:{y}px"></div>'
        if (bx,by)!=(0,0):
            for (a,b) in((30,30),(250,30),(30,250),(250,250)):
                c=R.choice(['#6a4af0','#ff5aa8','#1ab8d8','#ff9a3a','#5ad08a']);blocks+=f'<div class="bd" style="left:{x+a}px;top:{y+b}px;background:{c};box-shadow:18px 26px 0 rgba(8,4,30,.55),inset 0 0 0 10px rgba(255,255,255,.18)"></div>'
        else: blocks+=f'<div class="pk" style="left:{x+40}px;top:{y+40}px"></div>'+''.join(f'<div class="tr" style="left:{x+a}px;top:{y+b}px"></div>' for a,b in((70,80),(290,70),(80,300),(310,310),(190,200)))
# block 0,0 spans x230..690,y670..1130 ; lanes centre: left street x=150, top y=590, right x=770, bottom y=1210
route="M150 1900V650Q150 590 210 590H710Q770 590 770 650V1150Q770 1210 710 1210H210Q150 1210 150 1150V300"
turns=[L(22,4)+.02,L(23,4)+.18,L(24,4)+.2,L(25,4)+.3]
scene(4,f'''<div id="P-persp"><div id="P-cam"><div id="P-map">{blocks}<svg style="position:absolute;left:0;top:0;overflow:visible" width="1080" height="1920">{DEFS}<g stroke="#ffe14d" stroke-width="8" stroke-dasharray="40 34" opacity=".55"><path d="M150 -1900V3600M770 -1900V3600M-1900 590H3000M-1900 1210H3000"/></g><path id="P-tr" d="{route}" fill="none" stroke="#4af0e0" stroke-width="26" stroke-linecap="round" pathLength="100"/></svg><div id="P-v" class="cr">{top("vi")}</div><div id="P-h" class="cr">{top("he")}</div></div></div></div><div id="P-sh"></div>
<div id="P-t1" class="t" style="top:230px;font-size:190px">Not sure?</div><div id="P-t2" class="t" style="top:222px;font-size:180px;color:#ffe14d">4 right turns</div><div id="P-t3" class="t" style="top:222px;font-size:200px;color:#8affea">One full loop</div>
<div id="P-c">{''.join(f'<div class="n" id="P-n{i}">{i}</div>' for i in(1,2,3,4))}</div>''',f'''
slam("t1",0);tl.to(q("t1"),{{opacity:0,y:-60,duration:.1}},{L(22,4)-.1});slam("t2",{L(22,4)});tl.to(q("t2"),{{opacity:0,y:-60,duration:.1}},{L(26,4)-.05});slam("t3",{L(27,4)});
tl.set(q("persp"),{{perspective:1500}},0);tl.fromTo(q("cam"),{{rotationX:12,scale:1.5,x:330,y:-260,z:0}},{{rotationX:44,scale:1.02,x:80,y:30,duration:1.25,ease:"power2.inOut"}},.05);tl.to(q("cam"),{{rotationZ:-9,scale:1.1,duration:1.4,ease:"sine.inOut"}},1.35);
// keyframed drive round the block: distance along the route in %
const LEN=1250+94+500+94+500+94+500+94+850,P=v=>v/LEN*100;
const T=[0,{turns[0]:.2f},{turns[1]:.2f},{turns[2]:.2f},{turns[3]:.2f},D];const dist=[P(560),P(1290),P(1884),P(2478),P(3072),P(3560)];
const gap=P(300);
for(let i=0;i<5;i++){{const o={{duration:T[i+1]-T[i],ease:i==0?"power1.in":"none"}};tl.fromTo(q("h"),{{offsetDistance:dist[i]+"%"}},Object.assign({{offsetDistance:dist[i+1]+"%",immediateRender:i==0}},o),T[i]);tl.fromTo(q("v"),{{offsetDistance:(dist[i]-gap)+"%"}},Object.assign({{offsetDistance:(dist[i+1]-gap)+"%",immediateRender:i==0}},o),T[i]);tl.fromTo(q("tr"),{{strokeDashoffset:110-dist[i]}},Object.assign({{strokeDashoffset:110-dist[i+1],immediateRender:i==0}},o),T[i])}}
[1,2,3,4].forEach(i=>{{tl.fromTo(q("n"+i),{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2.2)"}},T[i]-.05)}});tl.fromTo(q("c"),{{opacity:0}},{{opacity:1,duration:.01}},T[1]-.06);''',
css=f'''#P-w{{background:#2c2456}}#P-persp{{position:absolute;inset:0;transform-origin:50% 50%}}#P-cam{{transform-style:preserve-3d;transform-origin:460px 900px}}#P-map{{position:absolute;left:0;top:0;width:1080px;height:1920px}}.bk{{position:absolute;width:460px;height:460px;border-radius:34px;background:#453a86}}.bd{{position:absolute;width:180px;height:180px;border-radius:20px}}.pk{{position:absolute;width:380px;height:380px;border-radius:30px;background:#2aa86a}}.tr{{position:absolute;width:86px;height:86px;border-radius:50%;background:#5af09a;box-shadow:12px 18px 0 rgba(8,40,30,.5)}}
.cr{{position:absolute;left:0;top:0;width:240px;height:440px;offset-path:path("{route}");offset-rotate:auto 90deg;offset-anchor:120px 330px}}#P-tr{{stroke-dasharray:100 120;stroke-dashoffset:110;opacity:.8}}#P-sh{{position:absolute;inset:0;background:linear-gradient(#12083a 0,#12083acc 16%,transparent 34%,transparent 74%,#12083a 100%)}}
#P-c{{position:absolute;left:0;top:430px;width:1080px;display:flex;justify-content:center;gap:26px}}.n{{width:124px;height:124px;border-radius:50%;background:#ff2a6a;border:10px solid #fff;color:#fff;font:104px/112px "League Gothic";text-align:center}}'''.replace('P-','s4-'))
# ---------- 6: lock + 911 ----------
keys=''.join(f'<g transform="translate({110+(i%3)*170},{350+(i//3)*150})"><circle id="P-k{n}" r="62" fill="#3a3270"/><text y="24" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="66" fill="#fff">{n}</text></g>' for i,n in enumerate('123456789'))
scene(6,f'''<div id="P-cam"><svg class="full" viewBox="0 0 1080 1920">{DEFS}<rect width="1080" height="1920" fill="url(#P-sky)"/><circle cx="540" cy="900" r="800" fill="url(#P-bg)" opacity=".5"/>
<g id="P-lk"><g transform="translate(540,860)"><path id="P-sk2" d="M-120 -40V-170A120 120 0 0 1 120 -170V-40" fill="none" stroke="#dfe6ff" stroke-width="56"/><rect x="-210" y="-50" width="420" height="330" rx="60" fill="#ffc02a"/><rect x="-210" y="-50" width="420" height="120" rx="60" fill="#ffe07a" opacity=".6"/><circle cy="90" r="46" fill="#4a2a10"/><path d="M-20 90H20L32 190H-32Z" fill="#4a2a10"/></g></g>
<g id="P-ph"><g transform="translate(294,500) scale(.88)"><rect x="-16" y="-16" width="592" height="1052" rx="86" fill="#05030f"/><rect width="560" height="1020" rx="72" fill="#1a1444"/><rect x="200" y="20" width="160" height="34" rx="17" fill="#05030f"/><g id="P-dg" font-family="Montserrat" font-weight="800" font-size="190" fill="#fff" text-anchor="middle"><text id="P-d1" x="150" y="238">9</text><text id="P-d2" x="290" y="238">1</text><text id="P-d3" x="410" y="238">1</text></g>{keys}<g id="P-callb"><circle cx="280" cy="850" r="86" fill="#22d06a"/><path d="M244 812q-16 14 0 48q24 42 62 52q16 2 24-14l-4-16l-28-12l-14 12q-20-10-26-30l14-12l-8-28z" fill="#fff"/></g></g></g>
<g id="P-wv" fill="none" stroke="#6affb0" stroke-width="16"><circle class="P-r" cx="540" cy="1248" r="110"/><circle class="P-r" cx="540" cy="1248" r="110"/></g></svg></div>
<div id="P-t1" class="t" style="top:226px;font-size:220px">Lock doors</div><div id="P-t2" class="t" style="top:222px;font-size:220px;color:#8affb8">Call 911</div>''',f'''
slam("t1",0);tl.to(q("t1"),{{opacity:0,y:-60,duration:.1}},{L(40,6)-.05});slam("t2",{L(41,6)});
tl.fromTo(q("lk"),{{scale:.4,opacity:0,svgOrigin:"540 860"}},{{scale:1,opacity:1,duration:.3,ease:"back.out(1.8)",svgOrigin:"540 860"}},0);tl.fromTo(q("sk2"),{{y:-90}},{{y:0,duration:.12,ease:"power4.in"}},{L(39,6)-.02});tl.fromTo(q("lk"),{{rotation:0}},{{rotation:5,duration:.04,repeat:5,yoyo:true,immediateRender:false,svgOrigin:"540 860"}},{L(39,6)+.1});tl.to(q("lk"),{{x:-1200,duration:.25,ease:"power3.in"}},{L(40,6)-.1});
tl.fromTo(q("ph"),{{x:1200}},{{x:0,duration:.4,ease:"expo.out"}},{L(40,6)});
[[ "d1","k9",{L(42,6)}],["d2","k1",{L(42,6)+.3:.3f}],["d3","k1",{L(42,6)+.5:.3f}]].forEach(([a,b,t])=>{{tl.fromTo(q(a),{{opacity:0}},{{opacity:1,duration:.02}},t);tl.fromTo(q(b),{{fill:"#3a3270"}},{{fill:"#ff3a8a",duration:.05,yoyo:true,repeat:1,immediateRender:false}},t)}});
tl.fromTo(q("callb"),{{scale:1,transformOrigin:"50% 50%"}},{{scale:1.16,duration:.1,yoyo:true,repeat:1,immediateRender:false,transformOrigin:"50% 50%"}},{L(42,6)+.68:.3f});
tl.fromTo(".s6-r",{{scale:.6,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:.9,duration:.01,transformOrigin:"50% 50%"}},{L(42,6)+.68:.3f});tl.to(".s6-r",{{scale:2.6,opacity:0,duration:.4,stagger:.1,ease:"power2.out"}},{L(42,6)+.69:.3f});''')
# ---------- 7: police station, then a busy bright place ----------
ppl=''.join(f'<g class="P-pp" transform="translate({x},1080)"><circle cy="-120" r="30" fill="{s}"/><rect x="-36" y="-88" width="72" height="110" rx="30" fill="{c}"/><rect x="-26" y="10" width="20" height="70" rx="9" fill="#1a1444"/><rect x="6" y="10" width="20" height="70" rx="9" fill="#1a1444"/></g>' for x,c,s in((1260,'#ff5aa8','#ffcba0'),(1380,'#ffe14d','#a06a40'),(1950,'#4af0e0','#ffcba0'),(2060,'#8a6aff','#6a4028')))
scene(7,f'''<div id="P-cam"><svg class="full" viewBox="0 0 1080 1920">{DEFS}<rect x="-400" width="3400" height="1920" fill="url(#P-sky)"/><g transform="translate(-200,0)">{city(11,y=1120,hmax=520,op=.7)}</g><rect x="-400" y="1110" width="3400" height="140" fill="#6a5aa8"/>
<g id="P-st"><rect x="210" y="640" width="720" height="500" rx="14" fill="#dfe8ff"/><rect x="180" y="610" width="780" height="60" rx="14" fill="#2a5ae8"/><rect x="330" y="690" width="480" height="110" rx="16" fill="#1a3ab8"/><text x="570" y="780" text-anchor="middle" style="font-family:'League Gothic'" letter-spacing="6" font-size="120" fill="#fff">POLICE</text><rect x="470" y="880" width="200" height="260" rx="10" fill="#1a2a6a"/><path d="M570 880V1140" stroke="#8ad4ff" stroke-width="8"/><g fill="#fff3a0"><rect x="260" y="860" width="150" height="120" rx="10"/><rect x="730" y="860" width="150" height="120" rx="10"/></g><rect x="520" y="570" width="100" height="44" rx="18" fill="#6ab0ff"/><circle id="P-bl" cx="570" cy="590" r="300" fill="url(#P-bg)"/></g>
<g id="P-store"><rect x="1290" y="660" width="700" height="480" rx="14" fill="#ff8a3a"/><rect x="1260" y="620" width="760" height="120" rx="16" fill="#e8186a"/><text x="1640" y="712" text-anchor="middle" style="font-family:'League Gothic'" letter-spacing="5" font-size="108" fill="#fff">OPEN 24H</text><rect x="1330" y="800" width="270" height="250" rx="10" fill="#fff6c0"/><rect x="1680" y="800" width="270" height="340" rx="10" fill="#fff6c0"/><circle cx="1640" cy="860" r="420" fill="url(#P-gl)" opacity=".5"/>{ppl}</g>
<rect x="-400" y="1230" width="3400" height="800" fill="#2a2050"/><path d="M-400 1240H3000" stroke="#a89ae0" stroke-width="18"/><path d="M-400 1770H3000" stroke="#ffe14d" stroke-width="16" stroke-dasharray="90 60"/>
<g id="P-vc"><g transform="translate(-60,1480) scale(1.15)">{side("P-vill","vi",True)}</g></g><g id="P-hc"><g transform="translate(330,1095) scale(1.02)">{side("P-hero","he")}</g></g></svg></div>
<div id="P-t1" class="t" style="top:222px;font-size:200px;color:#8ad4ff">Police station</div><div id="P-t2" class="t" style="top:222px;font-size:200px;color:#ffe14d">Bright + busy</div>''',f'''whip(1);
slam("t1",{L(47,7)-.1});tl.to(q("t1"),{{opacity:0,y:-60,duration:.1}},{L(49,7)-.05});slam("t2",{L(51,7)-.1});
tl.fromTo(q("hc"),{{x:-1000}},{{x:0,duration:.9,ease:"power3.out"}},0);tl.fromTo(q("vc"),{{x:-900}},{{x:-120,duration:.8,ease:"power2.out"}},.15);tl.to(q("vc"),{{scaleX:-1,duration:.16,ease:"power2.in",svgOrigin:"240 1600"}},1.0);tl.to(q("vc"),{{x:-1500,duration:.6,ease:"power3.in"}},1.14);
tl.fromTo(".s7-wh",{{rotation:0,transformOrigin:"50% 50%"}},{{rotation:1080,duration:1.1,ease:"power2.out",transformOrigin:"50% 50%"}},0);
tl.fromTo(q("bl"),{{opacity:.25}},{{opacity:1,duration:.14,repeat:{int((S[7]-S[6])/.14)-1},yoyo:true,ease:"none"}},0);
tl.to(q("cam"),{{x:-1090,duration:.5,ease:"power3.inOut"}},{L(49,7)-.08});tl.to(q("hc"),{{x:1120,duration:.75,ease:"power2.inOut"}},{L(49,7)-.1});
tl.fromTo(".s7-pp",{{scaleY:1,transformOrigin:"50% 100%"}},{{scaleY:1.07,duration:.16,repeat:7,yoyo:true,stagger:.05,ease:"sine.inOut",transformOrigin:"50% 100%"}},{L(49,7)});''')
# ---------- 8: subscribe + next ----------
scene(8,f'''<div id="P-cam"><svg class="full" viewBox="0 0 1080 1920">{DEFS}<rect x="-60" y="-60" width="1200" height="2040" fill="url(#P-sky)"/><g id="P-cty"><g transform="translate(-300,60)">{city(21,y=1140,hmax=300)}</g></g><rect x="-60" y="1190" width="1200" height="800" fill="#2a2050"/><path d="M-60 1560H1140" stroke="#ffe14d" stroke-width="16" stroke-dasharray="90 60"/>
<path id="P-ck" d="M-40 1290L150 1370L260 1320L420 1450L560 1380L720 1520L860 1440L1120 1580" fill="none" stroke="#05030f" stroke-width="44" stroke-linejoin="bevel" pathLength="100"/><g id="P-hc"><g transform="translate(290,1060) scale(1)">{side("P-hero","he")}</g></g></svg></div>
<div id="P-t1" class="t" style="top:296px;font-size:150px">New car secret daily</div><div id="P-btn">SUBSCRIBE</div><svg id="P-cur" viewBox="0 0 60 80" width="110" height="146"><path d="M4 4L4 62L20 48L30 74L42 69L31 44L54 44Z" fill="#fff" stroke="#111" stroke-width="5" stroke-linejoin="round"/></svg><div id="P-t2" class="t" style="top:690px;font-size:128px;color:#ffe14d">Next: earthquake<br>while driving!</div>''',f'''
tl.set(q("t1"),{{opacity:1}},0);slam("t1",0);tl.fromTo(q("btn"),{{scale:0}},{{scale:1,duration:.3,ease:"back.out(1.8)"}},.05);
tl.fromTo(q("cur"),{{x:520,y:700}},{{x:0,y:0,duration:.45,ease:"power3.out"}},.15);tl.to([q("btn"),q("cur")],{{scale:.9,duration:.07,ease:"power2.in"}},.68);tl.to([q("btn"),q("cur")],{{scale:1,duration:.2,ease:"back.out(2.5)"}},.75);tl.fromTo(q("btn"),{{backgroundColor:"#ff0a32"}},{{backgroundColor:"#5a5a78",duration:.05,immediateRender:false}},.75);tl.to(q("cur"),{{opacity:0,duration:.15}},1.0);
slam("t2",.85);tl.set(q("ck"),{{strokeDasharray:"100 120"}},0);tl.fromTo(q("ck"),{{strokeDashoffset:110}},{{strokeDashoffset:0,duration:.5,ease:"power2.in"}},.85);
tl.fromTo(q("hc"),{{x:-900}},{{x:0,duration:.7,ease:"power3.out"}},0);tl.fromTo(q("hc"),{{y:0,rotation:0,svgOrigin:"550 1220"}},{{y:-16,rotation:2,duration:.05,repeat:23,yoyo:true,ease:"none",immediateRender:false,svgOrigin:"550 1220"}},.95);
for(let i=0;i<24;i++){{const a=Math.sin(i*12.9898)*9,b=Math.cos(i*7.233)*9;tl.to(q("cam"),{{x:a,y:b,duration:.05,ease:"none"}},.95+i*.05)}}''',
css='#P-btn{position:absolute;left:240px;top:480px;width:600px;height:150px;border-radius:40px;background:#ff0a32;color:#fff;font:116px/158px "League Gothic";text-align:center;letter-spacing:.03em;box-shadow:0 0 60px #ff0a3299}#P-cur{position:absolute;left:740px;top:560px}'.replace('P-','s8-'))
# put the shake function in scenes 1 and 5
# ---------- captions (caption-highlight component, adapted to 9:16) ----------
c=open('compositions/components/caption-highlight.html').read()
words=[{"text":t,"start":round(s,2),"end":round(min(s+.6,(W[i+1][2] if i+1<len(W) else END-.45)),2)} for i,t,s in W]
c=re.sub(r'var WORDS = \[.*?\];','var WORDS = '+json.dumps(words)+';',c,flags=re.S)
style=re.search(r'<style>(.*?)</style>',c,re.S).group(1);script=re.search(r'<script>\s*(\(function.*?)</script>',c,re.S).group(1)
style=style.replace('1920px','1080px').replace('height: 1080px','height: 1920px').replace('bottom: 140px','top: 1316px').replace('padding: 0 100px','padding: 0 60px').replace('font-size: 80px','font-size: 104px').replace('flex-wrap: wrap','flex-wrap: nowrap').replace('0 6px 18px rgba(0, 0, 0, 0.45)','0 0 14px #000, 0 6px 18px rgba(0, 0, 0, 0.8)')
style=re.sub(r'html,\s*body \{.*?\}','',style,flags=re.S).replace('gap: 8px','gap: 0px')
script=script.replace('"Montserrat", 1620','"Montserrat", 850').replace("i - start >= 3","i - start >= 2").replace("chars >= 21","chars >= 17").replace(', 80, "800"',', 104, "800"').replace('window.__timelines["caption-highlight"]','window.__timelines["captions"]').replace('var nextStart','var nextStart')
open('compositions/captions.html','w').write(f'<template><style>{style}#root{{position:absolute;inset:0}}</style><div id="root" data-composition-id="captions" data-width="1080" data-height="1920"><div id="hl-container"></div></div><script>{script}</script></template>')
# ---------- root ----------
SF='assets/sfx/';sfx=[('impact-bass-1',0,.5,0),('whoosh',S[1]-.12,.4,0),('pop',w(7)-.05,.45,0),('whoosh-short',S[2]-.12,.5,0),('impact-bass-2',w(11)-.1,.6,0),('pop',w(15)+.1,.55,0),('whoosh',S[3]-.1,.35,0)]+[('pop',S[3]+t,.45,0) for t in turns]+[('sparkle',w(27),.25,0),('impact-bass-1',S[4],.55,0),('glitch-3',w(34),.3,0),('click',w(39)+.05,.9,0),('whoosh-short',w(40),.4,0),('key-press',w(42),.8,0),('key-press',w(42)+.3,.8,0),('key-press',w(42)+.5,.8,0),('ping',w(42)+.68,.3,0),('whoosh',S[6]-.12,.45,0),('whoosh-short',w(49)-.05,.4,0),('chime',w(51),.25,0),('click',S[7]+.72,.9,0),('impact-bass-2',S[7]+.85,.6,0)]
aud='';ends=[-1]*6
for i,(n,t,v,m) in enumerate(sfx):
    t=max(0,round(t,3));dur={'impact-bass-1':2.1,'impact-bass-2':2.5,'pop':.7,'whoosh':.57,'whoosh-short':.57,'sparkle':1.8,'glitch-3':.9,'click':.36,'key-press':.25,'ping':1.3,'chime':1.1}[n];dur=min(dur,END-t)
    lane=next(j for j in range(6) if ends[j]<=t);ends[lane]=t+dur
    aud+=f'<audio id="sfx{i}" class="clip" src="{SF}{n}.mp3" data-start="{t}" data-duration="{dur:.3f}" data-track-index="{10+lane}" data-volume="{v}"></audio>\n'
hosts=''.join(f'<div id="s{k}" data-composition-id="s{k}" data-composition-src="compositions/s{k}.html" data-start="{S[k-1]:.3f}" data-duration="{S[k]-S[k-1]:.3f}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>\n' for k in range(1,9))
open('index.html','w').write(f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><script>{shake.replace('</','<\\/') if False else ''}</script><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#12083a}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
{hosts}<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{END}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:5"></div>
<audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="17.768" data-track-index="8" data-volume="1"></audio>
<audio id="music" class="clip" src="assets/music.wav" data-start="0" data-duration="{END}" data-track-index="9" data-volume="0.5" data-fade-out="0.4"></audio>
{aud}</div><script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>''')
print([round(x,2) for x in S])
