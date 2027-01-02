cd /tmp/claude-0/s/954061900213/scratchpad/ig; python3 mkkit.py; for n in "$@"; do python3 - $n <<'P'
import sys,json
n=sys.argv[1];k=open('kit_a.js').read().replace('/*YT*/0','1' if n.endswith('_yt') else '0').replace('/*STORY*/',open(f's/{n}/story.js').read()).replace('/*WORDS*/',json.dumps(json.load(open(f's/{n}/web/timing.json'))['words']))
open(f's/{n}/web/short.html','w').write('''<!doctype html><meta charset=utf-8><style>@font-face{font-family:An;src:url(/a.woff2)}@font-face{font-family:Montserrat;font-weight:900;src:url(/m.woff2)}body{margin:0;background:#000}</style><canvas id=cv width=1080 height=1920></canvas>
<script type="importmap">{"imports":{"three":"/lib/three.module.js"}}</script><script type=module>'''+k+'</script>')
P
done
