# Applied 2026-12-05 (hour run): bodies for mathai mr1a1 and mr2a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/mathai.json')); m={x['id']:x for x in t['nodes']}
a=m['mr1a1']; b=m['mr2a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the worry that AI math claims arrive faster than people can check them, such as long AI-assisted papers no human has read and 'solutions' that turned out to be decades old.",
 "It points to a tool that checks proofs mechanically. Some AI systems now write their proofs in Lean, software that verifies every logical step, as a May 2026 paper from Google DeepMind on AI-driven formal proof search describes. A proof that Lean accepts has passed a mechanical check of every step, so no one has to trust the AI or wait for a human referee. The reply names two limits itself: researchers still have to confirm that the formal statement says what they meant, and Lean can't tell whether a result is new.",
 "This shows that correctness can be checked at machine speed. It doesn't solve the other half of the parent's problem, finding out whether a result was already known, and it says nothing about whether anyone learns from the proof.",
]
b['body']=[
 "This reply answers the point that a proof that teaches people little isn't progress yet, as mathematicians have said of OpenAI's long Navier-Stokes manuscript.",
 "It says early opacity can be temporary, and points to an earlier case. After OpenAI's result on the unit distance problem (how to place points in a plane so that as many pairs as possible sit the same distance apart), human mathematicians substantially improved on it within weeks, as Quanta Magazine reported, and within days related techniques were used to solve other problems. The construction had brought in ideas from a distant branch of mathematics. On this view, a proof that looks unreadable at first can become a source of new methods once people work through it.",
 "This shows that one AI proof did teach people something quickly. It doesn't show that the Navier-Stokes proof will, since that case is still being digested and depends on how much effort mathematicians put in.",
]
open('data/threads/mathai.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: Quanta (Aug 3, 2026) and the arXiv author list checked directly. Named the
# paper as Google DeepMind's; "is correct" softened to a mechanical check; unit distance problem glossed; mr1a1
# retitled to "part of" the checking problem, since the body says Lean can't tell whether a result is new.
# The "within weeks" and "within days" timings are confirmed by Quanta, so the mr2a title stands.
t=json.load(open('data/threads/mathai.json')); m={x['id']:x for x in t['nodes']}
a=m['mr1a1']; assert a['t']=="Computer-checked proofs fix the checking problem"
a['t']="Computer-checked proofs fix part of the checking problem"
open('data/threads/mathai.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
