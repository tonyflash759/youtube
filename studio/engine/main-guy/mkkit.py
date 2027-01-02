import re
s=open('../v26/scene.js').read();g=open('../hfs/guy/index.html').read()
def R(a,b,n=1):
    global s
    assert a in s,a[:80];s=s.replace(a,b)
R(',END=788/30',',END=WD[WD.length-1][2]+.4');R('./lib/','/lib/')
R('M(0x6fb544,{roughness:1}),0,-.05','GRM=M(0x6fb544,{roughness:1}),0,-.05');R('const WR=grp()','let GRM;const WR=grp()');R('3.95','4.0')
for a in('.045,P,CAR','.055,P,CAR','.035,P,CAR'):R(a,a.replace('CAR','RF'))
R('box(1.56,.11,1.56,.05,P,0,2.18,.22,CAR);box(1.3,.05,1.2,.02,M(0xd9e6ea),0,2.11,.22,CAR)','box(1.56,.11,1.56,.05,P,0,2.18,.22,RF);box(1.3,.05,1.2,.02,M(0xd9e6ea),0,2.11,.22,RF)')
R('const CAR=grp(),P=','const CAR=grp(),RF=grp(CAR),P=')
i=s.index('/*RIG*/');j=s.index('// road sign that falls');cow=s[s.index('// cow'):s.index('// speaker truck')];ov=s[s.index('const txt=(str'):s.index('function over(')]
mid=s[i+7:j];mid=mid[:mid.index('function pose')]
rig=g[g.index('const G=new T.Group();S.add(G);'):g.index('// limbs')];limb=g[g.index('const UY='):g.index('const cam=')]
rig=rig.replace('S.add(G);','CAR.add(G);');rig=rig[:rig.index('const tex=(f)')]+rig[rig.index("const col=add("):]
limb=limb.replace('const leg=s=>','const g0=G.children.length;const leg=s=>').replace('LR=leg(1);','LR=leg(1);const LEGS=G.children.slice(g0);')
mats=re.search(r"const skin=.*?;\n",g,re.S).group(0)
head=s[:i].replace('/*MATS*/',mats)
ov=ov.replace('WD[91][2]','WD[WD.length-1][2]')
open('kit_a.js','w').write(head+"\nconst mkC=c=>{const k=CAR.clone(true),m=M(c,{roughness:.38,metalness:.1});k.traverse(o=>{if(o.material===P)o.material=m});S.add(k);return k};const CAR2=mkC(0xe23b3b);\n"+rig+limb+mid+cow+open('kit_b.js').read()+open('kit_d.js').read()+open('kit_e.js').read()+open('kit_f.js').read()+open('kit_g.js').read()+open('kit_h.js').read()+ov+open('kit_c.js').read())
