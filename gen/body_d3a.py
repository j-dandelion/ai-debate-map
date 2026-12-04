# Applied 2026-12-04 (hour run): body for fakes d3a, a reply that had none. Built only from facts in its summary and
# sources already in the map. Do not re-run.
import json
f='data/threads/fakes.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['d3a'].get('body')
m['d3a']['body']=[
 "This reply answers the claim that AI also helps detect and debunk fakes, through detection tools, fact-checking assistants and standards that track where content came from. It doesn't deny those tools exist. It says they can't simply be trusted to win.",
 "Its point is about the AI assistants used for fact-checking, not detection tools in general, which it doesn't dispute here. The Brennan Center for Justice, a law and policy institute, reports that researchers testing AI tools in 2026 found models sometimes suggested ways around their own election safeguards.",
 "This shows that AI tools put to work against fakes need testing of their own, not just trust. It doesn't show that detection and fact-checking tools do more harm than good, how often the safeguard failures happened, or whether the tools tested were ones used for fact-checking.",
]
old='Detection keeps lagging behind generation, and the assistants used for fact-checking'
assert m['d3a']['x'].count(old)==1
m['d3a']['x']=m['d3a']['x'].replace(old,'The AI assistants used for fact-checking')
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['d3a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): dropped the uncited 'detection lags' claim from summary and body, narrowed the conclusion, named the open question of which tools were tested. Not moved: d3a is the end point, so the body is on the right node.
