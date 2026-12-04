# Applied 2026-12-04 (hour run): body for okay ok3a, a reply that had none. Built only from facts in its summary and
# sources already in the map. Do not re-run.
import json
f='data/threads/okay.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['ok3a'].get('body')
m['ok3a']['body']=[
 "This reply answers the point that, for art, using AI depends on what you value: if your art matters as your own expression, handing the making to AI may take away the thing you care about.",
 "Some use AI for reference images, mockups or brainstorming, and then do the final work themselves. The reply adds a legal point. According to a Reed Smith summary of a Justice Department brief in the Thaler case (over copyright for an image an AI system made on its own), the US Copyright Office registers AI-assisted works when the human contribution is substantial. The reply reads this as a line between using a tool and letting it do the work.",
 "This suggests that using AI and keeping one's own expression can go together. It doesn't answer the other half of the point, that many artists object to how the models were trained, which stays the same however little of the final work AI does.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['ok3a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): dropped uncited 'many artists', glossed Thaler, labelled the reply's reading, 'suggests'. Title 'Many' to 'Some' listed in leads.
