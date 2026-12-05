# Applied 2026-12-05 (hour run): bodies for smallbiz sb1a and sameness sm2a, defender replies that had none. Built
# only from facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/smallbiz.json'); t2,m2=load('data/threads/sameness.json')
a=m1['sb1a']; b=m2['sm2a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that when everyone has the same AI tools, work gets cheaper and more crowded, as a Management Science study found when demand for easily automated freelance writing and coding fell after ChatGPT arrived.",
 "It says the value moves rather than disappears. Upwork's own research on its platform found that high-value contracts did better while cheap, repetitive work shrank. Upwork runs the marketplace, so these are its own figures. On this view, what AI makes cheap is the routine part of the job; knowing what to build, and for whom, still matters.",
 "This shows that some work gains value as other work loses it. It doesn't show that the people who lost the cheap work are the ones who gained the high-value contracts, or that most small businesses can move up.",
]
b['body']=[
 "This reply answers the point that AI's gains don't reach speakers of smaller languages, since models perform much worse in many African and other less-documented languages.",
 "It says performance in these languages is improving. Researchers are building test sets and data for dozens of African languages, and AfroBench found newer models doing better on them. They are still well behind their performance in English. On this view, the problem is now being measured language by language, which is the first step to fixing it.",
 "This shows that performance in African languages is improving and that the tools to track it exist. It doesn't show that the gap will close; without deliberate investment in smaller languages, it may persist even as every language improves.",
]
open('data/threads/smallbiz.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/sameness.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: sm2a retitled from "That gap is closing" (models improve but stay well behind
# English) and sb1a from "judgment and taste" (taste isn't in the move); unsourced "wider effort" and "still earns"
# cut; parent bodies sm2 and sb1 updated to the new titles. None declined.
for fn,i,o,n,po,pn in [('sameness','sm2a',"That gap is closing","Performance in these languages is improving","The reply below says that gap is closing.","The reply below says performance in these languages is improving."),
                       ('smallbiz','sb1a',"The advantage moves to judgment and taste","The advantage moves to knowing what to build","The reply below says the advantage moves to judgment and taste.","The reply below says the advantage moves to knowing what to build.")]:
    t=json.load(open('data/threads/%s.json'%fn)); m={x['id']:x for x in t['nodes']}
    assert m[i]['t']==o; m[i]['t']=n
    p=[x for x in t['nodes'] if i in x.get('n',[])][0]
    assert sum(x.count(po) for x in p['body'])==1
    p['body']=[x.replace(po,pn) for x in p['body']]
    open('data/threads/%s.json'%fn,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
