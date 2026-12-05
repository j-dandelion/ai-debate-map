# Applied 2026-12-05 (hour run): bodies for auto au1a1 and bubble bb3b1a, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/auto.json'); t2,m2=load('data/threads/bubble.json')
a=m1['au1a1']; b=m2['bb3b1a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that AI models make mistakes nobody who understood a topic would make, invent facts with confidence, and fail on small variations of problems they otherwise solve.",
 "It says odd failures don't settle the question, because people fail in predictable ways too, and no one concludes from that that people understand nothing. It draws on a 2023 paper in the journal PNAS by Melanie Mitchell and David Krakauer that sets out the debate over whether large language models understand. The paper lays out the competing positions; the reply takes the view that the useful question is what a system reliably does, not whether its insides work the way human minds do.",
 "This shows that error patterns alone can't decide whether a system understands. It doesn't show that the models do understand, and it leaves the disagreement partly about what the word means.",
]
b['body']=[
 "This reply answers the worry that AI borrowing is growing fast, with bond sales by the largest cloud and AI companies jumping from about $20 billion in 2024 to $109 billion in 2025.",
 "It says the borrowers are among the safest there are. According to IESE Insight, the big spenders mostly carry A to AA credit ratings, so the bonds they sell are mostly investment-grade, meaning rated as relatively safe. That differs from the shaky lending that brought down banks in 2008. The reply also names the limit itself: the off-balance-sheet deals with private credit funds are not covered by those ratings.",
 "This shows that most of the bond borrowing rests on strong balance sheets. It doesn't show that the rest is safe; the debt share is rising, and the part outside the ratings is where the skeptical concern lies.",
]
open('data/threads/auto.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/bubble.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: the reply's view is attributed to the reply, not the Mitchell and Krakauer
# paper; PNAS, hyperscaler and investment-grade explained. None declined.
