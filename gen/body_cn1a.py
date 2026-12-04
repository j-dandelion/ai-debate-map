# Applied 2026-12-04 (hour run): body for conscious cn1a, a reply that had none, and cn2a's summary without first person.
# Built only from facts in its summary and sources already in the map. Do not re-run.
import json
f='data/threads/conscious.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['cn1a'].get('body')
a="building them carelessly at enormous scale would be a moral disaster we'd struggle to notice."
assert m['cn2a']['x'].count(a)==1
m['cn2a']['x']=m['cn2a']['x'].replace(a,"building them carelessly at enormous scale would be a moral disaster that could go unnoticed.")
m['cn1a']['body']=[
 "This reply answers the claim that today's models almost certainly aren't conscious, a claim that rests on a 2026 analysis by the research group Rethink Priorities. It says 'almost certainly' isn't 'certainly', and points to the limits that the same analysis states.",
 "The analysis, initial results from what its authors call the Digital Consciousness Model, weighed many theories of consciousness and found the evidence points against language models from 2024 being conscious. It also said that evidence isn't decisive, and that the case against language models is much weaker than the case against simpler AI systems. The reply adds a wider point of its own: scientists have no agreed theory of consciousness.",
 "This shows that the skeptical conclusion is a judgment under real uncertainty, drawn from a source that says so itself. It doesn't show that any current model is conscious, or how much weight the remaining doubt should carry when people decide how to build and treat these systems.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['cn1a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): 'no agreed theory' framed as the reply's own point, dropped the gloss after it. Declined here: lowering cn1a from strong to solid (listed in leads); cn1 already has a body.
