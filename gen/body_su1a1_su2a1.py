# Applied 2026-12-05 (hour run): bodies for successor su1a1 and su2a1, critic replies that had none. Built only
# from facts in their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/successor.json')); m={x['id']:x for x in t['nodes']}
a=m['su1a1']; b=m['su2a1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point, made by the computer scientist Richard Sutton, that AIs would be our descendants, and that every generation is replaced by the next without anyone calling it a tragedy.",
 "It says the comparison hides the difference that matters. Generations change gradually, and each one raises the next. The writer Nina Panickssery argues that aligned AI should not replace humanity: critics like her say they could accept slow change that every generation endorses, but not humanity being swapped out. On this view, calling AIs 'descendants' assumes the answer, since children carry on human bodies, cultures and relationships, and a replacement might carry on none of them.",
 "This shows that the descendants analogy does real work in Sutton's argument. It doesn't show what a successor would or wouldn't carry on; that depends on systems that don't exist yet.",
]
b['body']=[
 "This reply answers the point that asking what a good future without humans would look like isn't the same as causing one, and that some advocates of AI succession think it is coming anyway and should go well.",
 "It says the belief that succession is inevitable has consequences of its own. Richard Sutton, as reported by OfficeChai, has said that the biggest risk to succession is fear and trying to control everything. Sutton's remark shows the stance rather than proving the link. On this view, a belief that replacement can't be stopped becomes a reason to oppose safety controls, and that could matter most among the people building AI.",
 "This shows how a philosophical view can shape choices about safety. It doesn't show that most people who hold it act against safety measures, or how common it is among researchers.",
]
open('data/threads/successor.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: the uncited "where the view is concentrated" dropped (body and su2a1's take
# line); "most advocates" narrowed; Sutton's remark framed as an illustration.
# Declined: dropping "computer scientist" for Sutton (he is one; Turing Award 2024).
t=json.load(open('data/threads/successor.json')); m={x['id']:x for x in t['nodes']}
b=m['su2a1']; o="Beliefs about inevitability matter most among the people building AI, which is exactly where this view is concentrated."
assert b['tk'].count(o)==1; b['tk']=b['tk'].replace(o,"Beliefs about inevitability may matter most among the people building AI.")
open('data/threads/successor.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
