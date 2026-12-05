# Applied 2026-12-05 (hour run): bodies for inevit in1b1 and successor su3a, replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/inevit.json'); t2,m2=load('data/threads/successor.json')
a=m1['in1b1']; b=m2['su3a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point, from David Collingridge's 1980 double bind, that a technology is easiest to steer when least is known about its harms.",
 "It says the double bind doesn't mean giving up. A 2025 position paper notes that Collingridge did not claim the dilemma is insurmountable; he advocated governance that adapts as evidence arrives. One practical reading, which the paper does not itself spell out, is rules written to be reviewed and revised rather than fixed once. The paper argues this matters for AI because deploying it in high-stakes areas can embed problems before anyone recognizes them.",
 "This shows that Collingridge's own answer points toward adaptive rules rather than resignation. It doesn't show that such rules can be written and enforced in practice; waiting risks harms becoming visible too late, and acting early risks locking in a wrong guess.",
]
b['body']=[
 "This reply answers the point that nobody can currently tell whether an AI has experiences or values at all, so handing it the future would bet everything on a question nobody can answer.",
 "It says that is exactly why the question needs work now. In IEEE Spectrum, Dan Faggella says the aim of his 'worthy successor' project is to widen the range of futures that AI builders and policymakers consider, including what a successor would need, before anyone builds one. On this view, an open question is a reason to study it early rather than a reason to set it aside.",
 "This shows that the uncertainty can be a research agenda rather than only a warning. It doesn't show that the question can be answered before someone builds such a system, or what should happen if it can't be.",
]
open('data/threads/inevit.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/successor.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: plainer wording and one term for Collingridge's double bind. The reviewer's
# "when we know least" was not taken, to keep the body out of the first person.
