# Applied 2026-12-05 (hour run): bodies for meta m2b1a and m4a1a, strong replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/meta.json')); m={x['id']:x for x in t['nodes']}
a=m['m2b1a']; b=m['m4a1a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that symbolic refusals are how norms form, by sending signals to schools, employers and clients, backed by steps like creative communities' bans on AI submissions.",
 "It says such norms can land hardest on some of the people who rely on AI, such as non-native English writers. It gives one concrete case. A peer-reviewed Stanford study, reported by Stanford's Institute for Human-Centered AI, found that AI detectors, the tools often used to enforce 'no AI' rules, flagged over half of essays by non-native English speakers as AI-written. On this view, a norm aimed at companies can end up policing individuals.",
 "This shows that enforcing an anti-AI norm has costs, and that they fall unevenly. It doesn't show that the norm itself is wrong; the detector finding is about one way of enforcing it.",
]
b['body']=[
 "This reply answers the point that users overrate AI too, since experienced developers in an early-2025 trial by the research group METR believed AI made them about 20% faster when it had made them 19% slower.",
 "It says a larger study does show real gains. In a National Bureau of Economic Research study of over 5,000 customer-support agents, AI help raised the number of issues resolved per hour by 14% on average and by 34% for newer, less-skilled workers. On this view, one small trial of experienced developers working on their own code can't settle whether AI speeds up work in general.",
 "This shows that AI can measurably raise output, especially for newer workers in customer support. It doesn't overturn the METR finding, which was about experts. The two results are consistent with AI helping newer workers more than experts, though two studies can't establish that pattern, and a user's own sense of speed remains a weak guide.",
]
open('data/threads/meta.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: m2b1a narrowed to the group its source covers (summary too); m4a1a retitled
# from "studies" to "a larger study", since it cites one; NBER, METR and Stanford HAI spelled out; the
# beginners-versus-experts pattern hedged; m4a1's body updated to the new title.
# Declined: lowering m2b1a and m4a1a from strong to solid (each rests on a peer-reviewed study that bears directly
# on the move; the Stanford detector paper appeared in Patterns in 2023), and reframing m4a1a's opener.
t=json.load(open('data/threads/meta.json')); m={x['id']:x for x in t['nodes']}
a=m['m2b1a']; o="Shaming AI use lands hardest on people who rely on it: non-native English writers, disabled users, people who can't pay for help."
assert a['x'].count(o)==1; a['x']=a['x'].replace(o,"Shaming AI use can land hardest on some people who rely on it, such as non-native English writers.")
b=m['m4a1a']; assert b['t']=="Larger studies do show real gains"; b['t']="A larger study does show real gains"
p=m['m4a1']; o="The reply below says larger studies do show real gains."
assert sum(x.count(o) for x in p['body'])==1
p['body']=[x.replace(o,"The reply below says a larger study does show real gains.") for x in p['body']]
open('data/threads/meta.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
