# Applied 2026-12-05 (hour run): bodies for career cr1a1 and cr1a1a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/career.json')); m={x['id']:x for x in t['nodes']}
a=m['cr1a1']; b=m['cr1a1a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that skilled people who use AI are still in demand, since computer science graduates still earn high starting salaries and freelancers with AI skills earn more.",
 "It accepts that experienced people are doing well and asks where the next experienced people will come from. Its evidence is Stanford's study of payroll data. It finds that employment of 22- to 25-year-olds in highly AI-exposed jobs is about 19% below where it would be had it kept pace with less-exposed peers, mainly because fewer young workers are being hired. If companies let AI do beginner work and stop hiring beginners, the reply argues, fewer people get the years of practice that make them experts.",
 "This shows that the entry point into exposed jobs is narrowing. It doesn't show that the pipeline of future experts will actually run short, since the study describes a pattern and doesn't establish that AI caused it.",
]
b['body']=[
 "This reply answers the worry that if companies stop hiring beginners, fewer people will ever become experts.",
 "It points to an industry leader making the same argument. In August 2025 Matt Garman, chief executive of Amazon Web Services, said replacing junior staff with AI was a bad idea. He argued that junior staff are the cheapest employees and the most engaged with AI tools, and asked who will have learned anything in ten years. On this view, companies have their own reasons to keep training beginners.",
 "This shows that one executive, at a company that sells AI tools, sees cutting junior hiring as a mistake. It doesn't show what companies are actually doing; hiring data will settle that, and the Stanford data in the parent point toward less hiring so far.",
]
open('data/threads/career.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])
# Reviewer fixes applied: 1-5.
