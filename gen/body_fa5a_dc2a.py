# Applied 2026-12-05 (hour run): bodies for faith fa5a and dctown dc2a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/faith.json'); t2,m2=load('data/threads/dctown.json')
f=m1['fa5a']; d=m2['dc2a']
for n in (f,d): assert not n.get('body')
assert d['t']=='Related tech jobs grow over time'; d['t']='Related jobs grew over a decade'
f['body']=[
 "This reply answers the finding that experienced doctors at four Polish clinics found fewer precancerous growths in exams done without AI, about 22% instead of 28%, after an AI polyp detector came into use.",
 "It questions how much one study can show. The research, published in Lancet Gastroenterology & Hepatology in 2025, looked back at records from four clinics; it wasn't a trial, so other changes during the same period could explain the drop. It also points to a remedy: fields that depend on automation can keep skills alive by requiring regular practice without it.",
 "This shows that the evidence for skill loss is still thin. It doesn't show that skill loss isn't happening, and it leaves open whether institutions will keep making room for practice once AI makes that practice look inefficient.",
]
d['body']=[
 "This reply answers the finding that a county's first large data center adds roughly 100 to 200 jobs in a typical case, with no rise in local wages.",
 "It points to a longer-term trend in the same Brookings study of about 1,500 US data centers. Over a decade, data-processing jobs in those counties rose 56%, and telecom jobs 43%. On this view, a data center can draw related work to a county over time, beyond the jobs inside the building.",
 "This shows some growth in related jobs over a decade. It doesn't show how many jobs that is in absolute terms, or that the data center caused it. By the study's own numbers, the jobs case remains modest.",
]
open('data/threads/faith.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/dctown.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (f,d)])
# Reviewer fixes applied: 1-2, plus the suggested retitle of dc2a (telecom isn't clearly tech, and the data cover one decade).
