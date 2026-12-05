# Applied 2026-12-05 (hour run): bodies for abundance ab2a and auto au3a, argument replies with no sources of their
# own. Built only from their summaries and their parents; no new facts. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/abundance.json'); t2,m2=load('data/threads/auto.json')
a=m1['ab2a']; u=m2['au3a']
for n in (a,u): assert not n.get('body')
p=m1['ab2']; assert p['s']==3; p['s']=2; p.pop('why',None)
v=m2['au3']; old=v['body'][1]; assert old.count('which is about 100 times larger')==1; v['body'][1]=old.replace('which is about 100 times larger','which is more than 100 times larger')
a['body']=[
 "This reply answers the worry that AI's gains could pool with the people who own it, unless policy spreads them as it eventually did after industrialization.",
 "It separates two things: who earns the profits, and who gets the benefit. Even if owners capture most of the profits, it says, services that become cheap become cheap for everyone who buys them. It points to computing and phones as examples of things that became cheap enough for most people to own. On this view, falling prices can raise living standards before policy catches up.",
 "This is an argument from analogy, and the reply gives no figures for it. It shows a way gains could spread without new policy. It doesn't show how much of AI's value will reach buyers as lower prices rather than staying with owners, or answer the parent's point about the fights over wages and hours along the way.",
]
u['body']=[
 "This reply answers the point that 'autocomplete' describes only how AI chatbots start out, since developers train them further with human feedback and reinforcement learning.",
 "It accepts that the extra training happens and that it changes what the systems produce. Its claim is about what that change means. Fine-tuning and reinforcement learning shape which outputs a text predictor gives, it says, but shaping outputs isn't the same as understanding. On this view, a system can get much better at answering without becoming a different kind of thing, so 'autocomplete' can still describe its core fairly.",
 "This is a claim about meaning rather than a new finding, and the reply gives no source of its own. It shows that better results alone don't settle whether these systems understand anything. It doesn't say what evidence would count as understanding, which leaves the disagreement partly about the word.",
]
open('data/threads/abundance.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/auto.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (a,u)])
# Reviewer fixes applied: 1-3 reworded; ab2 strong -> solid since ab2a and ab2b each answer part of it; au3 body 'about 100 times' -> 'more than 100 times' (175B / 1.3B is about 135).
