# Applied 2026-12-05 (hour run): bodies for xrisk x5a1 and rsi ri1a1, defender replies that had none. Built only
# from facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/xrisk.json'); t2,m2=load('data/threads/rsi.json')
a=m1['x5a1']; b=m2['ri1a1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point, made in a 2025 paper by Jan Kulveit and colleagues, that humans could lose control without any AI taking over, by handing it over one reasonable step at a time.",
 "It says each of those steps is a decision people make, and rules can require humans to stay in charge. It points to the EU AI Act: Article 14 requires high-risk AI systems to be built so that people can effectively oversee them while they are in use, with that duty starting in December 2027. On this view, gradual handover is something laws can limit, step by step.",
 "This shows that at least one major law already writes human oversight in. It doesn't show that such rules can hold against competitive pressure, which is what makes refusing each step hard.",
]
b['body']=[
 "This reply answers the point that AI labs' figures on their own research speed-ups measure activity, and that the labs chose, measured and reported them themselves.",
 "It points to an outside check. METR, an independent evaluator, had high access to Anthropic's internal data for about eleven weeks, with Anthropic holding the right to redact. In a November 2026 report, it estimated that capability progress at Anthropic was running at about twice its 2024 to 2025 pace on well-specified tasks, with a plausible range of 1.3 to 3 times. It judged that most of the acceleration likely comes from using AI in research and development.",
 "This shows that an outside evaluator found real acceleration at one lab. It doesn't settle how fast: the assessment covered one company, Anthropic redacted most of the evidence METR found most informative, and the range is wide.",
]
open('data/threads/xrisk.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/rsi.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: a claim found only in the take line cut; "most of the evidence" as METR put
# it; ri1a1 retitled to say it covers one lab; x5a1 retitled (it promised refusal and used a first-person "we").
# Declined: dropping Jan Kulveit's first name (he is the paper's first author).
for fn,i,o,n in [('xrisk','x5a1',"Each step is a choice we can refuse","Each step is a choice, and rules can keep humans in charge"),
                 ('rsi','ri1a1',"An outside team estimated progress runs about twice as fast","An outside team estimated progress at one lab runs about twice as fast")]:
    t=json.load(open('data/threads/%s.json'%fn)); m={x['id']:x for x in t['nodes']}
    assert m[i]['t']==o; m[i]['t']=n
    open('data/threads/%s.json'%fn,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
