# Applied 2026-12-05 (hour run): bodies for forced fo3a and fo3a1, the moderation branch added earlier this run.
# Built only from facts in their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/forced.json')); m={x['id']:x for x in t['nodes']}
a=m['fo3a']; b=m['fo3a1']
for n in (a,b): assert not n.get('body')
assert b['tk'].count('appeals that never reach a person')==1; b['tk']=b['tk'].replace('appeals that never reach a person',"appeals that don't reach a person")
a['body']=[
 "This reply answers the complaint that Meta's AI bans accounts and that users often find it hard to reach anyone at the company.",
 "Its evidence is Meta's own. The company says its tests show its newer AI systems make 13% fewer mistakes than human reviewers did and catch 10% more violations, and that users can appeal. It also points to the law in one region: in the EU, the Digital Services Act requires that an appeal against a ban be decided with qualified staff involved, not by automated tools alone. On this view, automation at Meta's scale can be more accurate than people, with a human check where it matters.",
 "This shows what Meta claims and what EU law requires. It doesn't show that the claim holds, since the figures are Meta's own, or that users outside the EU get the same human review.",
]
b['body']=[
 "This reply answers Meta's claim that its newer AI systems make 13% fewer mistakes than human reviewers.",
 "It says a company's own test isn't an audit. None of the reports give Meta's method or error rates for the 13% figure. When The New York Times raised five banned accounts with Meta, the company said two were banned by mistake, two had been hacked and one was banned for a legitimate reason, and that all five bans came from its older tools. Insiders quoted by The Guardian, as reported by bdnews24, said some moderation teams had been cut by half or two-thirds. And the EU's appeal rule protects users there, not everywhere.",
 "This shows that Meta's accuracy claim can't yet be checked from outside. It doesn't show that the newer systems are worse than people; published error rates and a human appeal in every region would settle much of the dispute.",
]
open('data/threads/forced.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])
# Reviewer fixes applied: 1-3, and the matching 'never' in fo3a1's take softened.
