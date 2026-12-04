# Applied 2026-12-04 (hour run): body for conscious cn2a, a reply that had none. Built only from facts in its summary,
# its neighbours' summaries and sources already in the map. Do not re-run.
import json
f='data/threads/conscious.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['cn2a'].get('body')
m['cn2a']['body']=[
 "This reply answers the point that treating AI as conscious has its own risks: people crediting AI with feelings can deepen emotional dependence on it, and companies can exploit that. It accepts that risk and says the opposite mistake carries one too.",
 "Its argument is about scale and uncertainty. If some future systems can suffer, creating them in huge numbers without care would be a moral disaster, and it might pass unseen. It leans on the 2026 Rethink Priorities analysis cited elsewhere in this debate. That analysis found the evidence points against language models from 2024 being conscious, but said the evidence isn't decisive.",
 "This shows that dismissing the question outright is a choice with its own possible cost, not a neutral default. It doesn't show that any current or planned system can suffer, or how to weigh an uncertain harm to AI against the harms to people that the point describes.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['cn2a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): dropped an unsupported 'since' link and close paraphrase, split a long sentence, 'harms to people' without 'clearer'. Not moved: cn2a is the end point. Title softening ('may carry') listed in leads.
