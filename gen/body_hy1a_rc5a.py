# Applied 2026-12-05 (hour run): bodies for hypocrisy hy1a and race rc5a, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/hypocrisy.json'); t2,m2=load('data/threads/race.json')
h=m1['hy1a']; r=m2['rc5a']
for n in (h,r): assert not n.get('body')
h['body']=[
 "This reply answers the defense that, if the technology will be built anyway, it's better for safety-focused labs to lead and set the norms, which is the stated reason several labs exist. It says that logic justifies anything, because any lab can use it.",
 "Its first point is about belief. Every lab sees itself as the careful one, so the argument doesn't pick out a careful lab; it gives each of them a reason to build faster, and the sum of those reasons is a race. Its second point is about checking. Safety claims are hard to verify from outside, and the Foundation Model Transparency Index, a 2025 assessment by Stanford researchers and partners, rates how much the major developers disclose about their models. Without that disclosure, outsiders can't tell which lab is careful.",
 "This shows that 'better us than them' can't settle which lab should lead, since every lab can say it. It doesn't show that no lab is more careful than another, only that the claim needs evidence from outside the lab.",
]
r['body']=[
 "This reply answers the point that racing and slowing down aren't the only choices, since the US and China agreed in September 2026 to set up a channel for AI incidents and a dialogue on AI risks. It says those talks don't change what either side builds.",
 "Its argument is about scope. The September channel covers reporting incidents and discussing risks; it sets no limits on development. China's account of the summit ran to a single page with few details, and no method for verification has been published. Brookings commentators who favor the talks would keep them to technical exchanges rather than arms control.",
 "This shows that the channel, as agreed, leaves the race itself in place. It doesn't show that such channels are useless: the 1963 hotline and the 1987 risk-reduction centers that the parent cites were set up while the rivals kept competing.",
]
open('data/threads/hypocrisy.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/race.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (h,r)])

# Reviewer fixes (Haiku, 2026-12-05): 'few can show it' dropped, readout and Brookings lines reworded away from the source's phrasing and without the inference, Cold War point limited to what rc5 says. Declined: dropping what the Transparency Index measures (rating developer disclosure is what the index is), retitling hy1a.
