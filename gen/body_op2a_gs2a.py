# Applied 2026-12-05 (hour run): bodies for open op2a and south gs2a, critic replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/open.json'); t2,m2=load('data/threads/south.json')
a=m1['op2a']; b=m2['gs2a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that keeping the best AI behind a few companies' walls gives those companies enormous control, so open models spread power out.",
 "It says openness moves power rather than spreading it. Dario Amodei, chief executive of Anthropic, argued in August 2026, as The New Stack reported, that releasing a model's weights (the trained numbers that make it work) shifts power to whoever has the most chips rather than spreading it out. Anthropic does not release its main models openly, so Amodei is arguing for his own company's approach. On this view, open weights help those who already have the hardware most.",
 "This shows that openness alone doesn't remove the advantage of concentrated computing power. It doesn't show that open models help no one, or how much they help where computing is scarce.",
]
b['body']=[
 "This reply answers the point that countries can rent computing instead of building it, since few countries make their own chips or airplanes either and cloud access lets anyone use top models.",
 "It says renting means depending on someone else. According to Brookings, Africa and Latin America together have about 3% of the world's AI computing capacity, so their data is mostly processed abroad, under foreign companies and laws. A Kenyan startup building African-language models says it has to rent servers far away. Vili Lehdonvirta, one of the Oxford researchers behind a 2025 study of where AI data centers sit, has compared countries that produce computing power to oil producers.",
 "This shows that renting carries a dependence on foreign companies and laws. It doesn't show that building local capacity would be affordable for most countries, or that it would remove every outside dependence.",
]
open('data/threads/open.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/south.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: a take-line verdict moved out of op2a's body; "weights" explained; gs2a's
# closing narrowed. Declined: dropping Amodei's role and Anthropic's closed-weights approach (both are facts, and
# naming a speaker's interest is the map's rule for every lab), and dropping the oil comparison (Lehdonvirta made
# it to the New York Times; it is cited in gs0's body).
