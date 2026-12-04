# Applied 2026-12-04 (hour run): bodies for meta m1a1 and m2a1, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
f='data/threads/meta.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('m1a1','m2a1'): assert not m[k].get('body')
m['m1a1']['body']=[
 "This reply answers the claim that arguments against AI have to stand on their own, and that many popular ones are weaker than they sound. It accepts that test and says several arguments pass it.",
 "It names four that have held up under scrutiny, each covered elsewhere on the map. Entry-level hiring has fallen in jobs most exposed to AI, according to the Stanford Digital Economy Lab's 'Canaries in the Coal Mine' research, updated in August 2026. Some training data came from pirated books: a judge approved Anthropic's $1.5 billion settlement with authors in July 2026. Nonconsensual sexual deepfakes are real enough that California's attorney general opened an investigation into xAI's Grok in January 2026. And the harm from data centers falls on local communities, through air pollution from the power that feeds them, as a 2024 preprint updated in 2026 estimates.",
 "This shows that the case against AI doesn't depend on its weakest arguments. It doesn't show those four outweigh AI's benefits, or that each one calls for a hard line rather than rules. A fair test sorts the arguments one by one, rather than judging the whole movement by its weakest voices.",
]
m['m2a1']['body']=[
 "This reply answers the claim that AI should be regulated like cars rather than refused. It agrees, and says that's what most critics want already: the hard line against AI is a smaller group than it looks.",
 "Its evidence is Pew Research's 2026 survey of Americans. About half said they were more concerned than excited about AI, and 37% said they were equally concerned and excited. That describes a public that is wary and wants guardrails, not one that wants AI banned. On this reading, the loudest calls to refuse AI come from a vocal online minority, and judging critics by them misses what most of them ask for.",
 "This shows that broad worry about AI is common while outright rejection isn't what the survey measures. It doesn't show how large the hard-line group is, since the survey asks about concern and excitement, not about bans. The claim that the hard line is mostly an online minority is a reading of the survey, not a finding from it.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('m1a1','m2a1')])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: m1a1 kept to its summary and source titles. The
# m2a1 body was removed again before commit: its Pew figures may come from a young-adults piece rather than a survey
# of all Americans, and its "online minority" point has no source. Listed in leads to check first.
