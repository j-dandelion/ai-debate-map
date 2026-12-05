# Applied 2026-12-05 (hour run): bodies for inevit in1a1a1 and in1b, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/inevit.json')); m={x['id']:x for x in t['nodes']}
a=m['in1a1a1']; b=m['in1b']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that few workers have a union's leverage, since only about one in ten US wage and salary workers belonged to a union in 2025.",
 "It says unions aren't the only lever. Two examples came through other routes. In July 2026 a judge approved a $1.5 billion settlement over pirated books in Anthropic's training data, which came from a lawsuit. Since February 2025 the EU has banned a defined list of AI uses, which came from legislation. Neither needed a union. On this view, collective action also runs through lawsuits, professional bodies and votes.",
 "This shows that people without a union still have ways to shape AI. It doesn't show that most people can use them, since both routes run through courts and legislatures rather than through individual workers.",
]
b['body']=[
 "This reply answers the point that calling AI inevitable hides real choices about who owns it, who is liable and which uses are banned.",
 "It explains what 'inevitable' may be pointing at. In his 1980 book The Social Control of Technology, David Collingridge described a double bind. Early in a technology's life, its harms aren't known well enough to support effective control. By the time they are known, the technology is entrenched and change is costly. On this view, the time when change is easiest is also the time when the least is known about what to change.",
 "This shows why AI can feel inevitable even when choices remain. It doesn't show that nothing can be changed, and the reply says as much: the dilemma makes control harder, not impossible.",
]
open('data/threads/inevit.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: source wording "entrenched"; dropped the uncited "lawsuits are costly and laws
# take years"; in1b retitled, since the move is about steering a technology, not rules.
# Declined: moving in1a1a1 from strong to solid (it is already solid; the reviewer misread the rating).
t=json.load(open('data/threads/inevit.json')); m={x['id']:x for x in t['nodes']}
b=m['in1b']; assert b['t']=="Rules are easiest to change when we know least"
b['t']="A technology is easiest to steer when we know least"
open('data/threads/inevit.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
