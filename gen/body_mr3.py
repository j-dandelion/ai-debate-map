# Applied 2026-12-04 (hour run): body for mathai mr3, a first reply that had none. Built only from facts in its
# summary and sources (NPR and GPB, Sept 22 2026). Do not re-run.
import json
f='data/threads/mathai.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['mr3']
assert not m.get('body')
m['body']=[
 "This reply answers the question of whether AI is now doing real research. It doesn't say OpenAI's Navier-Stokes proof is wrong. It says that how the result came about is disputed, so it is not yet clear how much of it was independent discovery by an AI system.",
 "Tristan Buckmaster, a mathematician who had been working on the Navier-Stokes problem, told NPR he believes OpenAI was tipped off to his team's approach. OpenAI says its own investigation found that his prompts to its Codex coding tool could not have influenced the system that produced the proof. Separately, 25 winners of the Fields Medal, mathematics' top prize, issued a statement criticizing what they called misaligned goals between AI companies and mathematicians. OpenAI then announced an advisory group of outside experts. It will advise on how results are reviewed and shared, but not on how fast OpenAI pursues them.",
 "This shows that credit and process are contested, and that mathematicians want a say in how such results are released. It doesn't show the proof is wrong or that OpenAI used Buckmaster's work: that is his belief, and OpenAI's investigation, which is its own, found otherwise. Both sides of the dispute are interested parties, and no independent finding has been reported.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: kept to the summary's wording (no glosses on
# Buckmaster, Codex, the Fields Medal or the advisory group), narrowed the conclusion, dropped an uncited
# "no independent finding" claim.
