import json,sys,re
txt=open(sys.argv[1]).read().strip().split('\n')
json.dump({"words":[[w,0,0,i] for i,l in enumerate(txt) for w in l.split()],"dur":0},open(sys.argv[2],'w'))
