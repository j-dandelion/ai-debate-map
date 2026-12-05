# Applied 2026-12-05 (hour run): bodies for copy c4b and faith fa4a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/copy.json'); t2,m2=load('data/threads/faith.json')
c=m1['c4b']; f=m2['fa4a']
for n in (c,f): assert not n.get('body')
assert f['t']=='Used well, machines give carers more time for people'; f['t']='Used well, machines can give carers more time for people'
c['body']=[
 "This reply answers the finding that models trained only on public-domain and openly licensed text were competitive with older models trained on unlicensed text.",
 "It turns that finding around. If openly licensed text is enough to build decent models, it says, then taking disputed works was a choice, not a necessity. Its example is Anthropic, which downloaded millions of books from pirate sites and agreed to pay $1.5 billion to settle claims over roughly 482,000 of them; a judge approved the settlement in July 2026. The court's ruling also notes that the company later bought and scanned print books, so lawful sources were available to it.",
 "This shows that at least one major developer used pirated copies when lawful options existed. It doesn't show that the openly licensed models match today's leading ones, since the study compared them with older models.",
]
f['body']=[
 "This reply answers a field study (an ethnography) of one Japanese care home, which found that robots added work for staff and cut into the hands-on contact that made the job meaningful.",
 "It cites two larger studies. A Stanford study of about 860 Japanese nursing homes found that adopting robots came with more care workers and nurses rather than fewer, according to Stanford's account of the research. In the US, a study in JAMA Network Open found that the share of clinicians reporting burnout fell from about 52% to 39% within a month of adopting AI note-taking tools. On this view, tools that take paperwork and heavy lifting off carers can leave them more time for people.",
 "This shows that care technology doesn't have to replace or burden staff, across many more settings than one home. It doesn't show that every home will use it that way; the risk remains where cost-cutting treats the tool as a substitute for the person.",
]
open('data/threads/copy.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/faith.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (c,f)])
# Reviewer fixes applied: 1 (title 'can give'), 2, 4; 3 attributed to Stanford's account rather than dropped; 'court record' -> 'the court's ruling'. The reviewer thought c4 and fa4 lacked bodies; both have them.
