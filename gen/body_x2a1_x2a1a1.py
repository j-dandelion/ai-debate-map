# Applied 2026-12-05 (hour run): bodies for xrisk x2a1 and x2a1a1, defender replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/xrisk.json')); m={x['id']:x for x in t['nodes']}
a=m['x2a1']; b=m['x2a1a1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that a 5% chance of extinction is enormous, since nobody would board a plane with a 5% chance of crashing, and that critics of the survey behind the figure, in which Katja Grace and colleagues polled thousands of AI researchers, offer no number of their own.",
 "It says the number isn't the kind of probability the plane comparison needs. A crash rate comes from many past flights; a guess about an event that has never happened has no such record behind it. It also points to criticism reported by Scientific American: critics say the survey's funding ties and the wording of its questions pushed answers toward alarm.",
 "This shows that the 5% figure is weaker evidence than it looks. It doesn't show that the risk is low; not being able to estimate a risk well is not the same as knowing it is small, which is the point the reply below makes.",
]
b['body']=[
 "This reply answers the point that deep uncertainty about AI's risks is itself a reason for caution.",
 "It says uncertainty cuts both ways, because caution has costs too. Delaying useful AI delays things like AI-supported cancer screening. In a large Swedish mammography trial called MASAI, screening supported by AI found more cancers without more false alarms. If people are unsure about both the risks and the benefits, on this view, the case for slowing down can't rest on uncertainty alone.",
 "This suggests that a blanket slowdown would carry real costs. It doesn't show that the risks of the most powerful systems are small, and it leaves room for targeted oversight of those systems rather than slowing every use of AI.",
]
open('data/threads/xrisk.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: x2a1a1 retitled from "body count" (the move shows delayed benefits, not
# deaths) and its summary's first-person "we're" removed; the survey named; MASAI introduced; "shows" softened.
# Declined: lowering x2a1a (a separate rating question, not part of this unit).
t=json.load(open('data/threads/xrisk.json')); m={x['id']:x for x in t['nodes']}
b=m['x2a1a1']; assert b['t']=="Caution has a body count too"; b['t']="Caution has costs too"
o="we're unsure about the risks and the benefits alike."; assert b['x'].count(o)==1
b['x']=b['x'].replace(o,"people are unsure about the risks and the benefits alike.")
open('data/threads/xrisk.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
p='data/threads/slowing.json'; s=open(p).read(); o="“Caution has a body count too”"; assert s.count(o)==1
open(p,'w').write(s.replace(o,"“Caution has costs too”"))
