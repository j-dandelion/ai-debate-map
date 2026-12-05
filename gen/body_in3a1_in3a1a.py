# Applied 2026-12-05 (hour run): bodies for inevit in3a1 and in3a1a, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/inevit.json')); m={x['id']:x for x in t['nodes']}
a=m['in3a1']; b=m['in3a1a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that who benefits from a claim doesn't decide whether it is true, so the forecast that AI will keep spreading has to be checked against evidence.",
 "It takes up that challenge and says the evidence for that forecast is weak. In a 2025 paper, the researchers Fisher and Severini argue that the claim that AI will profoundly transform society carries a heavy burden of proof, partly because long-run predictions about technology have a poor record. The reply adds that today's use is a snapshot, not a trajectory. By Microsoft's own estimate, about one in six people used generative AI in the second half of 2025, up 1.2 percentage points on the first half. Microsoft, which sells AI products, calls that continued growth.",
 "This shows that current usage can't settle where AI is heading. It doesn't show that AI won't keep spreading; the reply below argues that uneven early spread is normal.",
]
b['body']=[
 "This reply answers the point that forecasts of AI's spread are unreliable and that today's use, about one in six people by Microsoft's estimate, is a snapshot rather than a trajectory.",
 "It compares AI with the internet. According to the ITU, the UN's telecommunications agency, about three-quarters of the world was online in 2025, yet 94% of people in high-income countries used the internet against 23% in low-income ones. Technologies can spread unevenly and still spread. On this view, one that is still in the middle of spreading doesn't show that its direction is open.",
 "This shows that uneven uptake is not evidence against eventual spread. It doesn't show that AI will follow the internet's path; an early, uneven curve fits both stories, and what would tell them apart is whether use keeps climbing outside the places it started.",
]
open('data/threads/inevit.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: uncited "for decades" cut (summary too); a long sentence split; in3a1
# retitled from "unreliable" to the paper's "poor record" claim. None declined.
t=json.load(open('data/threads/inevit.json')); m={x['id']:x for x in t['nodes']}
a=m['in3a1']; assert a['t']=="Then check it: forecasts like this are unreliable"
a['t']="Then check it: long-run forecasts have a poor record"
b=m['in3a1a']; o="Technologies spread unevenly for decades, and"; assert b['x'].count(o)==1
b['x']=b['x'].replace(o,"Technologies can spread unevenly, and")
open('data/threads/inevit.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
