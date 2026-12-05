# Applied 2026-12-05 (hour run): bodies for bubble bb2a and agents aq2a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/bubble.json'); t2,m2=load('data/threads/agents.json')
b=m1['bb2a']; a=m2['aq2a']
for n in (b,a): assert not n.get('body')
assert a['t']=='Existing law already puts it on the deployer'; a['t']='Existing law points toward the deployer'
b['body']=[
 "This reply answers the claim that demand for AI keeps outrunning supply, since cloud providers say they are limited by power and chips rather than by customers. It says the demand is real but concentrated, and partly circular.",
 "Its first point is concentration: a small number of AI labs account for much of the demand. Its second is where the money comes from. Those labs often pay with funding from the same suppliers they buy from, as a piece on Nvidia's financing deals on the IEEE Communications Society's tech blog describes. When a supplier invests in a customer that then spends the money on the supplier's products, sales can look stronger than outside demand alone would make them.",
 "This shows a way demand could fall quickly if a few large buyers stumble. It doesn't show that they will, or how much of today's demand depends on such deals.",
]
a['body']=[
 "This reply answers the worry that no one is clearly responsible when an AI agent acts, since a developer, a deploying company and a user are all involved. It says existing law already puts responsibility on the company that deploys it.",
 "Its main case is Air Canada. In 2024 a British Columbia small-claims tribunal held that the airline's chatbot was part of its website, that the company was responsible for what the chatbot said, and that it hadn't taken reasonable care. A Canadian law firm's 2026 commentary adds that those who design, deploy or control an agent may be liable for its wrongful acts. Defenders argue that new tools usually get handled by stretching old duties to cover them.",
 "This shows that courts and tribunals are willing to hold deployers responsible. It doesn't settle the question for agents that act on their own: tribunal rulings don't bind courts, and the commentary is mostly about what AI says, such as defamation, rather than what it does.",
]
open('data/threads/bubble.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/agents.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (b,a)])
# Reviewer fixes applied: 'often' per summary; dropped unsourced 'for chips and computing'; aq2a retitled so it doesn't claim settled law.
