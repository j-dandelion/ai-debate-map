# Applied 2026-12-05 (hour run): bodies for jobs j1a2a and skills s2a2, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/jobs.json'); t2,m2=load('data/threads/skills.json')
a=m1['j1a2a']; b=m2['s2a2']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that job loss is a policy problem, to be met with retraining, wage insurance and a safety net rather than by treating the technology as the villain.",
 "It says the policy isn't showing up. As law firm Ropes & Gray described in March 2026, there was no significant federal AI law, and federal effort had gone into overriding state AI rules instead; a Loyola University compliance blog covers the executive order behind that push. On this view, saying 'policy will handle it' while no such policy is coming amounts to an IOU.",
 "This shows a gap between the pro-AI side's answer and what governments are doing. It doesn't show that the policies wouldn't work if adopted, and transition policy for workers need not come from an AI law at all.",
]
b['body']=[
 "This reply answers the point that schools need to change how they test, with oral exams, in-class writing and projects that use AI openly.",
 "It points to a harm from relying on AI detectors in the meantime. A Stanford study, reported by Stanford's Institute for Human-Centered AI, found that seven AI detectors flagged 61% of essays by non-native English speakers as AI-written, while being nearly perfect on essays by US eighth-graders. On this view, a detector's score is not safe grounds for accusing a student.",
 "This shows that detectors are an unreliable stopgap that falls hardest on some students. It doesn't argue against changing how work is tested; if anything, it supports the point that testing itself should change.",
]
open('data/threads/jobs.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/skills.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer (verdict: reject as submitted, pending fixes and source checks) fixes applied 2026-12-05: the federal-law
# claim dated to its March 2026 source; j1a2a retitled to the federal law its evidence covers; an uncited claim
# that detectors are in use cut; "parent" jargon dropped. The Stanford figures (seven detectors, 61% of TOEFL
# essays, near-perfect on US eighth-grade essays) match the Liang et al. paper in Patterns (2023).
# Declined: reframing s2a2's opener.
t=json.load(open('data/threads/jobs.json')); m={x['id']:x for x in t['nodes']}
a=m['j1a2a']; assert a['t']=="The policy isn't showing up"; a['t']="Federal AI law isn't showing up"
open('data/threads/jobs.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
t=json.load(open('data/threads/jobs.json')); m={x['id']:x for x in t['nodes']}
p=m['j1a2']; o="The reply below says the policy isn't showing up. It says there's still no significant federal AI law"
assert sum(x.count(o) for x in p['body'])==1
p['body']=[x.replace(o,"The reply below says federal AI law isn't showing up. It says that, as of March 2026, there was no significant federal AI law") for x in p['body']]
open('data/threads/jobs.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
