# python3 mkdoc.py story.json  -> writes Scripts/<f>.md and <dir>/index.html, adds the topic to STYLE-GUIDE
import re,os,json,sys
os.chdir('/home/user/YouTube AI');x=json.load(open(sys.argv[1]))
CR='3D car: "Car Concept" by Eric Chadwick / Darmstadt Graphics Group (Khronos glTF Sample Assets), CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ (modified)'
ln={}
for a in json.load(open(x['timing']))['words']: ln.setdefault(a[3],[]).append(a[0])
num=lambda L:'\n'.join(f'{i+1}. {h}' for i,h in enumerate(L))
open(f"Scripts/{x['f']}.md",'w').write(f"# {x['T'].split(' #')[0]}\n\n**Hook options**\n{num(x['hooks'])}\n\n## Voiceover (about {x['sec']} seconds, voice: {x.get('voice','Blake')}, via Speko)\n{num([' '.join(l) for l in ln.values()])}\n\n## Upload text\n**Title:** {x['T']}\n\n**Description:**\n{x['d']}\n\n{CR}\n\n(Keep the credit line. The car model's free license requires it.)\n\n## Fact check (read as search excerpts, not full pages)\n"+'\n'.join('- '+f for f in x['facts'])+f"\n\n## Scene prompts for free AI video tools (9:16, 4-5 s each)\nAdd to every prompt: \"{x['style']}\".\n{num(x['prompts'])}\n")
s=open('download-page-hood/index.html').read()
for a,b in[('Hood flew open Short',x['page']),('hood-flew-open.mp4',x['f']+'.mp4'),('25 second',x['sec']+' second'),('what to do when your hood flies open',x['what'])]:
    assert a in s,a;s=s.replace(a,b)
s=re.sub(r'const title=".*?";',lambda _:f'const title="{x["T"]}";',s);s=re.sub(r'const desc=`.*?`;',lambda _:f"const desc=`{x['d']}\n\n{CR}`;",s,flags=re.S)
os.makedirs(x['dir'],exist_ok=True);open(x['dir']+'/index.html','w').write(s)
p='Scripts/STYLE-GUIDE.md';g=open(p).read().rstrip()
if x['topic'] not in g: open(p,'w').write(g[:-1]+', '+x['topic']+'.\n')
