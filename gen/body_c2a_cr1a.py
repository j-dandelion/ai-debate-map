# Applied 2026-12-05 (hour run): bodies for copy c2a and career cr1a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/copy.json'); t2,m2=load('data/threads/career.json')
c=m1['c2a']; r=m2['cr1a']
for n in (c,r): assert not n.get('body')
c['body']=[
 "This reply answers the defense that humans learn from other people's work too: every artist studied other artists, and models learn patterns rather than copies. It accepts the comparison up to a point and says the difference is scale.",
 "An artist influenced by 50 others doesn't compete with all 50 at once. A model trained on their work can be prompted to imitate any one of them, for free and on demand. That matters legally as well as morally. US fair-use law weighs, among other factors, the harm a new use does to the market for the original, and the reply cites a January 2026 review by the law firm Cleary Gottlieb of the open questions in US generative AI copyright litigation.",
 "This shows a real way that a model differs from a human learner, and why the difference could matter in court. It doesn't show how courts will weigh it, or how much any given artist's market has actually shrunk.",
]
r['body']=[
 "This reply answers the claim that the ways into many careers are shrinking, with young workers in the jobs most exposed to AI and recent computer science graduates facing some of the highest unemployment of any major. It doesn't deny those numbers. It says skilled people who use AI are still in demand, and that the bar has moved rather than the skill becoming worthless.",
 "Its first point comes from the same Federal Reserve Bank of New York data that shows high unemployment for recent computer science graduates: they still earn some of the highest starting salaries of any major, and rarely end up in jobs that don't need their degree. Its second point comes from Upwork, the freelancing platform, whose research reports that freelancers with AI skills earn more. That figure is Upwork's own research about the market it runs and earns fees from.",
 "This shows that the skills still pay for the people who get hired. It doesn't show that the entry points are as open as before, which is what the parent is about.",
]
open('data/threads/copy.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/career.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (c,r)])

# Reviewer fixes (Haiku, 2026-12-05): parent's wording on CS unemployment, Upwork labelled as reporting on its own market, plain 'most exposed', US litigation, narrower imitation claim. Declined: retitling cr1a. Lead: a reply to c2a on the 2025 transformative-use rulings.
