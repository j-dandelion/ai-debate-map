# Applied 2026-12-05 (hour run): bodies for jobs j3a and labor l2a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/jobs.json'); t2,m2=load('data/threads/labor.json')
j=m1['j3a']; l=m2['l2a']
for n in (j,l): assert not n.get('body')
j['body']=[
 "This reply answers the point that AI helps workers more than it replaces them, since employment is flat or rising in jobs where AI is used alongside people.",
 "It says the same research shows the other half. Stanford's payroll study found employment flat or rising where AI mostly assists workers, and declines concentrated in jobs where AI mostly takes over tasks. So the answer depends on which jobs. The reply adds an argument of its own: whether AI assists or replaces is a choice made by the companies that design and deploy it, and pressure to cut costs pushes toward replacing.",
 "This shows that the helpful pattern holds only for some jobs. It doesn't show how firms will choose; the claim about cost pressure is the reply's reasoning, not a finding of the study.",
]
l['body']=[
 "This reply answers the point that low pay for hard work runs through many global supply chains, so the fix is pay floors and contract rules rather than anything specific to AI.",
 "It agrees, and draws a different conclusion. If the problem is everywhere, the consistent position is to demand standards in every supply chain, AI's included. It adds that paying the workers who train AI systems fairly would cost the companies that build them little. 404 Media has reported on those workers organizing.",
 "This shows that the consistency argument doesn't excuse AI companies. It doesn't show what fair pay would cost them, which the reply asserts without figures. Nor does it show that AI supply chains are worse than others; its case rests on consistency, not on AI being special.",
]
open('data/threads/jobs.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/labor.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (j,l)])

# Reviewer fixes applied 2026-12-05: j3a and l2a summaries now attribute the cost claims to the reply; dropped the
# uncited "richest in the world", "moderators" and "better terms".
# Declined: dropping "payroll" from the Stanford study (it is built on ADP payroll records).
t1=json.load(open('data/threads/jobs.json')); m1={x['id']:x for x in t1['nodes']}
t2=json.load(open('data/threads/labor.json')); m2={x['id']:x for x in t2['nodes']}
j=m1['j3a']; o="Whether AI assists or replaces is a design and business choice, and pressure to cut costs pushes toward replacing."
assert j['x'].count(o)==1; j['x']=j['x'].replace(o,"Whether AI assists or replaces is a design and business choice, and the reply argues that cost pressure pushes toward replacing.")
l=m2['l2a']; o="AI companies are among the richest in the world, and paying their moderators fairly would cost them little."
assert l['x'].count(o)==1; l['x']=l['x'].replace(o,"The reply argues that paying the workers who train AI systems fairly would cost AI companies little.")
open('data/threads/jobs.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/labor.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
p=m2['l2']; o="and that AI companies are among the richest in the world and paying their moderators fairly would cost them little."
assert sum(x.count(o) for x in p['body'])==1
p['body']=[x.replace(o,"and argues that paying the workers who train AI systems fairly would cost AI companies little.") for x in p['body']]
open('data/threads/labor.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
