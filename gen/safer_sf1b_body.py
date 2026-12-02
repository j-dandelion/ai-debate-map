# Applied 2026-12-02: body for safer sf1b (results from a few cities). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['gcn_iihs_waymo']={'title':'GCN: Waymo robotaxis recorded 68 percent fewer crashes per mile than human drivers in IIHS study (Sep 2026)','url':'https://gcn.com/waymo-robotaxis-recorded-percent-fewer-crashes/21340/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/safer.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['sf1b']
n['body']=[
"This reply answers the claim that outside checks confirm driverless cars are safer. It grants the results and questions how far they reach: they come from a handful of cities, under conditions the company chose.",
"Waymo's own comparison covers surface streets, leaving out freeways, and it reweights the human benchmark to match where Waymo drives. The insurer-funded IIHS study covered crashes from 2021 through 2024 in four cities, a period before Waymo's latest expansion, and said its findings apply to an operation of limited scale. Results also varied by city; in Austin the crash rate came out 4% higher than for human drivers, on a small sample.",
"Scale brings new kinds of problems as well. In July 2026 the head of the US road-safety regulator, NHTSA, wrote to driverless-car companies about a clear pattern of their vehicles interfering with police and other first responders, a kind of failure that crash rates don't capture.",
"The reply shows the evidence is narrower than the headline numbers suggest. It doesn't show the cars are less safe elsewhere; it shows that hasn't yet been measured.",
]
n['src']=['waymo','waymo_iihs','gcn_iihs_waymo']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 8 in substance.
