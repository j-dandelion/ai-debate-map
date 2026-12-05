# Applied 2026-12-05 (hour run): bodies for bubble bb3c1 and energy e3a, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/bubble.json'); t2,m2=load('data/threads/energy.json')
b=m1['bb3c1']; e=m2['e3a']
for n in (b,e): assert not n.get('body')
b['body']=[
 "This reply answers the point that electricity customers are getting protections from data-center costs, such as Ohio's large-load tariff, which makes data centers pay for a minimum share of the power they reserve.",
 "It says those protections are uneven. Many of them are pledges by the industry, and others are rules that differ from state to state. A 2026 Brookings analysis argued that the industry's pledge to protect electricity customers still needs enforcement through utility commissions and state legislatures. On this view, a customer's protection depends on where they live and how strictly their state acts.",
 "This shows that the safeguards are not yet consistent or binding everywhere. It doesn't show that customers in states without them are already paying more, or how quickly other states will follow Ohio.",
]
e['body']=[
 "This reply answers the question of why AI's energy use should be singled out when streaming, gaming, crypto, air conditioning and holiday lights use energy too.",
 "It gives two reasons. The first is timing: new demand deserves extra scrutiny because there is still time to choose how it is built and powered. The second is speed. The International Energy Agency expects data-center use to grow more than four times faster than electricity use in every other sector.",
 "This shows a reason to pay attention to AI's energy use now, while choices about it are still open. It doesn't show that AI's energy use is worse than older uses, and the IEA figure is a forecast.",
]
open('data/threads/bubble.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/energy.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (b,e)])
# Reviewer fixes applied: 1-5, with 'ratepayers' spelled out as electricity customers.
