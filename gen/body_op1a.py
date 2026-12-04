# Applied 2026-12-04 (hour run): body for open op1a, a reply that had none. Built only from facts in its summary and
# sources already in the map. Do not re-run.
import json
f='data/threads/open.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['op1a'].get('body')
m['op1a']['body']=[
 "This reply answers the worry that once a model's weights (its learned settings) are released, its safeguards can be stripped out and the release can't be taken back. It doesn't deny that. It says openness is also what lets outsiders test and check these systems.",
 "It makes two points about checking. Stripped-down models are the ones defenders most need to study, and they can only study them if the weights are public. More broadly, independent researchers can verify only the safety claims they can examine. Its third point is about power. A World Economic Forum piece on open-weight AI and tech sovereignty says three providers handle about 88% of US business use of AI through their APIs. It also says open models reduce that dependence.",
 "This shows that closing models has costs too, both for outside scrutiny and for who controls access. It doesn't show that those benefits outweigh the misuse the parent describes, which depends on how capable a given model is.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['op1a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): glossed weights, split the WEF sentence. Declined here: strong to solid and the why rewrite (listed in leads); moving the market point to its own reply (it is in the move's summary).
