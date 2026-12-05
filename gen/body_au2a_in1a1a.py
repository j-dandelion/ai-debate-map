# Applied 2026-12-05 (hour run): bodies for auto au2a and inevit in1a1a, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/auto.json'); t2,m2=load('data/threads/inevit.json')
a=m1['au2a']; i=m2['in1a1a']
for n in (a,i): assert not n.get('body')
assert a['x'].count("Calling it 'intelligent' makes people defer to it.")==1; a['x']=a['x'].replace("Calling it 'intelligent' makes people defer to it.","Calling it 'intelligent' can lead people to defer to it.")
old='most people who refuse AI at work or school can\'t.'; assert i['x'].count(old)==1, i['x']; i['x']=i['x'].replace(old,'a single worker who refuses AI at work or school usually can\'t.')
a['body']=[
 "This reply answers the point that the label doesn't matter: if, by Anthropic's own account, AI writes working code and finds real security bugs, calling it 'autocomplete' doesn't change what it does.",
 "It says labels do matter, because they shape how much people trust what the system says. Calling it 'intelligent' can lead people to defer to it. The 2026 International AI Safety Report warns about automation bias, the habit of accepting AI output without checking it, as described in heise's summary of the report. On this view, the words used to describe AI affect how carefully people use it.",
 "This shows a reason to choose descriptions with care, since overrating AI has costs. It doesn't show that 'autocomplete' is the better label: underrating what AI can do can leave people unprepared, which is the concern on the other side.",
]
i['body']=[
 "This reply answers the point that collective action has shaped AI rules, as when Hollywood writers struck for 148 days in 2023 and won contract terms on AI, including that studios can't require writers to use AI software.",
 "It says few workers have that kind of leverage. According to the US Bureau of Labor Statistics, just 10.0% of wage and salary workers belonged to a union in 2025, and 5.9% in the private sector. A strike works when a group can stop production, and a single worker who refuses AI at work or school usually can't.",
 "This shows that the writers' route isn't open to most workers today. It doesn't show that other forms of collective pressure, such as laws or consumer campaigns, can't work, or that union membership won't change.",
]
open('data/threads/auto.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/inevit.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,i)])
# Reviewer fixes applied: 1-4, including the matching summary edits, and 'the parent's concern' reworded.
