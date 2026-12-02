# Applied Dec 2, 2026 (bubble depth: bb0 question body, framing only, no new facts). Do not re-run.
import json
f='data/threads/bubble.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['bb0']['body']=[
 "This question splits into two that are easy to blur. One is whether the money going into AI will earn enough back. The other is who loses, and how much, if it doesn't.",
 "On the first, the map sets the gap between spending and customer revenue against the reply that the biggest spenders pay mostly from their own profits, and the claim that demand outruns supply against the worry that much of that demand comes from a few labs funded by their own suppliers.",
 "On the second, the map weighs harm to people who never bet on AI, through retirement funds, slower growth and power bills, against three replies: a bust would leave useful hardware behind, it would not spread through lenders the way 2008 did, and new utility tariffs make data centers carry more of their own costs.",
 "A bubble in prices doesn't settle whether the technology is useful. The dot-com crash wiped out many companies while the internet kept growing. The debates on productivity and on whether progress is slowing cover how useful AI is; this one covers the money.",
]
D['bb0']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in D['bb0']['body']))

# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): each defender reply now paired
# with its critic answer (bb1a1, bb3a1, bb3b1, bb3c1), "often paid for" as in bb2a, other debates named.
