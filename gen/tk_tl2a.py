# Applied 2026-12-04 (hour run): tool tl2a take line without first person ("we let"), per the no-first-person rule.
import json
f='data/threads/tool.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
a="the more we let these systems act on their own."
assert m['tl2a']['tk'].count(a)==1
m['tl2a']['tk']=m['tl2a']['tk'].replace(a,"the more these systems are allowed to act on their own.")
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
