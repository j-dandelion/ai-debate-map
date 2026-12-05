# Applied 2026-12-05 (hour run): bodies for agents aq2a1a and art a1a1a. a1a1a moves from strong to solid: its only
# source is the Stanford payroll study of young workers in AI-exposed jobs, which doesn't look at artists. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/agents.json'); t2,m2=load('data/threads/art.json')
e=m1['aq2a1a']; r=m2['a1a1a']
for n in (e,r): assert not n.get('body')
assert r['s']==3; r['s']=2; r.pop('why')
assert r['tk'].startswith('This is one of the strongest critiques on the map. '); r['tk']=r['tk'].replace('This is one of the strongest critiques on the map. ','')
e['body']=[
 "This reply answers the point that a ruling about a chatbot's false statement doesn't settle who pays when an agent deletes data, moves money or sends messages.",
 "It borrows a familiar model, taking as its premise that employers already answer for what their employees do at work. An agent can be treated the same way, it says, with the company that deploys it liable first and free to recover the cost from the vendor under their contract. It names the weak spot itself. In late 2025 the insurers AIG, Great American and WR Berkley asked US regulators to approve exclusions for AI-related claims, according to TechCrunch, citing the Financial Times. AIG said at the time it had no plans to use them.",
 "This shows a workable way to assign the cost of an agent's mistakes using rules that already exist. It doesn't show that courts will apply employer liability to software, or that insurance will be available to back it.",
]
r['body']=[
 "This reply answers the point that high-end work is doing fine. Upwork's own research found that earnings for high-value writing contracts on its platform rose after generative AI arrived, while cheap, repetitive work fell.",
 "It says the cheap work is how people get started. Small gigs are where beginners practice, so if those gigs disappear, fewer people ever reach the high end. Its evidence comes from outside art: Stanford researchers found employment of 22- to 25-year-olds in highly AI-exposed jobs about 19% below where it would be had it kept pace with less-exposed peers, mainly through less hiring of young workers.",
 "This shows a pattern in entry-level work that could also apply to artists. It doesn't show that it does: the study isn't about creative work, and no source here tracks how many new artists are entering the field.",
]
open('data/threads/agents.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/art.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (e,r)])
# Reviewer fixes applied: 1-4; 5 by dropping the 'one of the strongest critiques' sentence from a1a1a's tk; aq2a1a's employer-liability rule marked as the reply's premise.
