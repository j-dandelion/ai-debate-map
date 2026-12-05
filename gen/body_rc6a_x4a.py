# Applied 2026-12-05 (hour run): bodies for race rc6a and xrisk x4a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/race.json'); t2,m2=load('data/threads/xrisk.json')
r=m1['rc6a']; x=m2['x4a']
for n in (r,x): assert not n.get('body')
assert x['s']==3; x['s']=2; x.pop('why')
r['body']=[
 "This reply answers the point that the AI race isn't just two countries, since many others use and buy AI, and the United Arab Emirates and Singapore lead in adoption. It says use is spread out, but the means of building the most capable systems is not.",
 "Its evidence is a November 2025 Microsoft report, which said the US and China together host 86% of the world's data-center capacity, and that the US remains at the frontier with China less than six months behind. These are Microsoft's own figures. On this view, many countries choose which models to use, but only two can build the most capable ones, so the terms are set in two places.",
 "This shows that capacity and frontier models are concentrated, even where use is not. It doesn't show that buyers have no influence: which models countries adopt can still shape which ones spread, as the parent argues.",
]
x['body']=[
 "This reply answers the view that the takeover scenario is speculative next to harms we can already see, such as bias, labor disruption and deepfakes. It says the choice is a false one: the same oversight helps with both, and serious misuse is already happening.",
 "Its first point is about tools. Testing, audits and legal liability can address both today's bias and tomorrow's more capable systems, so attention to one need not take from the other. Its second point is a case. Anthropic reported that a group it assessed as state-sponsored used an AI agent to carry out most of a cyber-espionage campaign against about 30 targets. That account comes from the company whose model was used.",
 "This shows that present harms and future risks can be addressed with one set of tools, and that AI agents are already being misused against real targets. It doesn't show that the takeover scenario itself is likely, which is what the parent doubts.",
]
open('data/threads/race.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/xrisk.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (r,x)])
# Reviewer fixes applied: dropped the unsourced 'largest owners' gloss and labelled the figures as Microsoft's own; softened 'the same measures'; 'at scale' -> 'against real targets'; x4a strong -> solid (one self-reported incident, and the parent's point about untested assumptions is left unanswered).
# Declined: reviewer read the race body as belonging to rc6 rather than rc6a, so its three rc6 rewrites don't apply.
