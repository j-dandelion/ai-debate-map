# Applied 2026-12-04 (hour run): okay ok3a title matched to its summary ("some", not "many"), as its reviewer suggested.
import json
f='data/threads/okay.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert m['ok3a']['t']=='Many artists use it as one tool among many'
m['ok3a']['t']='Some artists use it as one tool among many'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
