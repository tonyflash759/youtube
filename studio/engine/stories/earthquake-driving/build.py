import re,json
g=open('/tmp/claude-0/s/954061900213/scratchpad/hfs/guy/index.html').read()
rig=g[g.index('const G=new T.Group();S.add(G);'):g.index('// limbs')]
limb=g[g.index('const UY='):g.index('const cam=')]
rig=rig.replace('S.add(G);','CAR.add(G);')
rig=rig[:rig.index('const tex=(f)')]+rig[rig.index("const col=add("):]
limb=re.sub(r'const leg=s=>.*?LR=leg\(1\);','',limb,flags=re.S)
mats=re.search(r"const skin=.*?;\n",g,re.S).group(0)
page=open('../scene.js').read().replace('/*MATS*/',mats).replace('/*RIG*/',rig+limb).replace('/*WORDS*/',json.dumps(json.load(open('timing.json'))['words']))
open('short.html','w').write('''<!doctype html><meta charset=utf-8><style>@font-face{font-family:An;src:url(a.woff2)}@font-face{font-family:Montserrat;font-weight:900;src:url(m.woff2)}body{margin:0;background:#000}</style><canvas id=cv width=1080 height=1920></canvas>
<script type="importmap">{"imports":{"three":"./lib/three.module.js"}}</script><script type=module>'''+page+'</script>')
