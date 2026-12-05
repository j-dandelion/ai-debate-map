# Applied 2026-12-05 (hour run): bodies for jobs j1a1a1 and j4a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/jobs.json')); m={x['id']:x for x in t['nodes']}
a=m['j1a1a1']; b=m['j4a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that early-career employment in AI-exposed jobs is already falling, as Stanford's payroll study found for workers aged 22 to 25.",
 "It says the cause isn't settled, for two reasons. The first is Danish data, described in an October 2026 Brookings piece: early-career jobs fell in AI-exposed occupations, but not at the firms that were actually adopting AI. If AI were doing the cutting, the drop should show up most where it is used. The second is the Stanford authors' own caveat: they say their data can't show how much of the decline AI caused.",
 "This shows that the link between AI use and fewer entry-level jobs is not yet proven. It doesn't show that the decline isn't happening, or that AI plays no part in it; hiring of young workers in exposed jobs is still down.",
]
b['body']=[
 "This reply answers the point that many layoffs blamed on AI aren't really about AI, and that Forrester expects half of them to be quietly reversed.",
 "It says a cut made for the wrong reason still costs someone a job. In a 2026 Gartner survey, 21% of service and support leaders had cut human agents because of AI, by about 17% on average, but only 7% had rehired so far. Forrester itself expects the reversed jobs to come back offshore or at lower pay, not as the jobs that were lost.",
 "This shows that rehiring has been limited so far, and that returning jobs may be worse ones. It doesn't show how many AI-blamed cuts were driven by AI, which is the parent's point; both can be true at once.",
]
open('data/threads/jobs.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: Gartner wording; "small next to the cuts" compared shares with different bases,
# so body and tk now say rehiring is limited; j4a retitled from "on a hunch" (the move is about cuts made for the
# wrong reason), with the forced.json cross-link note updated; j1a1a1 tk now gives the 19% counterfactual figure.
# Declined: dropping "payroll" (the Stanford Canaries study is built on ADP payroll records).
t=json.load(open('data/threads/jobs.json')); m={x['id']:x for x in t['nodes']}
b=m['j4a']; assert b['t']=="A cut made on a hunch still costs a job"
b['t']="A cut made for the wrong reason still costs a job"
o="So far the rehiring is small next to the cuts."; assert b['tk'].count(o)==1
b['tk']=b['tk'].replace(o,"So far, little of it has been rehired.")
a=m['j1a1a1']; o="entry-level hiring in AI-exposed jobs is down sharply"; assert a['tk'].count(o)==1
a['tk']=a['tk'].replace(o,"entry-level employment in AI-exposed jobs is about 19% below where it would otherwise be")
open('data/threads/jobs.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
f=open('data/threads/forced.json').read(); o="A cut made on a hunch still costs a job"; assert f.count(o)==1
open('data/threads/forced.json','w').write(f.replace(o,"A cut made for the wrong reason still costs a job"))
