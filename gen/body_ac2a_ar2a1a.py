# Applied 2026-12-05 (hour run): bodies for accessibility ac2a and aiart ar2a1a, replies that had none. Built only
# from facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/accessibility.json'); t2,m2=load('data/threads/aiart.json')
c=m1['ac2a']; g=m2['ar2a1a']
for n in (c,g): assert not n.get('body')
assert g['t']=='Some deals share revenue for good'; g['t']='Some deals share revenue every year'
assert g['tk'].count("amounts that so far aren't public.")==1; g['tk']=g['tk'].replace("amounts that so far aren't public.",'amounts that neither Getty statement gives.')
c['body']=[
 "This reply answers the worry that cheap, on-demand AI help will be used as a reason to cut human support workers, interpreters and caregivers.",
 "It places the danger in budget decisions, not in the tool. A service that reads mail or describes a room doesn't cut anyone's support by itself; someone decides to fund less human help. On this view, the answer is to fight those cuts directly while keeping the technology, so that disabled people can choose either kind of help, or both.",
 "This is an argument about where to aim, and the reply gives no source of its own. It shows that opposing the tool and opposing the cuts are different fights. It doesn't show that keeping both options is politically achievable once a cheaper one exists, which is what the parent fears.",
]
g['body']=[
 "This reply answers the point that licensed AI image models pay artists only on the company's terms, as with Adobe's own description of a discretionary yearly bonus for Firefly, with no published amounts.",
 "It points to Getty Images as a different arrangement. Getty said in 2023, and again in 2025, that it shares a cut of its image generator's revenue every year with the contributors whose work trained it. Its CEO has described the payment as a percentage of revenue that continues indefinitely, not a one-time fee. On this view, payment for training can be ongoing and tied to how much the product earns.",
 "Getty's own statements show that at least one licensed model says it shares revenue on a continuing basis. It doesn't show how large that share is, since neither Getty statement gives the percentage, and the terms are still set by the company.",
]
open('data/threads/accessibility.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/aiart.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (c,g)])
# Reviewer fixes applied: 1-4, plus the suggested retitle of ar2a1a ('for good' read two ways).
