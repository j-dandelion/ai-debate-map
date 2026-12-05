# Applied 2026-12-05 (hour run): bodies for race rc4a and water w3a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/race.json'); t2,m2=load('data/threads/water.json')
r=m1['rc4a']; w=m2['w3a']
for n in (r,w): assert not n.get('body')
r['body']=[
 "This reply answers the objection that the AI race has no clear finish line, since nobody says whether winning means the best model, the widest use or military advantage. It says the finish line, if there is one, is at the frontier: the most capable models and the computing power to build them.",
 "Its evidence is a May 2026 analysis by JPMorgan Chase's Center for Geopolitics, which found the US still ahead in frontier models and advanced compute. The analysis describes the two countries as making different bets: the US on turning its frontier lead into a lasting advantage, China on adoption, getting AI into wide everyday use. Some supporters of racing add a further step. If AI starts to speed up AI research itself, as a 2026 preprint on automated research considers, an early lead could widen rather than shrink.",
 "This shows one coherent answer to what winning would mean. It doesn't show that a frontier lead will last, or that it matters more than China's bet on adoption; the self-improvement debate covers whether AI is speeding up its own research.",
]
w['body']=[
 "This reply answers the claim that, counted on site, all US data centers use far less water than golf courses or lawns. It says the comparison leaves out three things: water used at power plants, where the water comes from, and how fast data-center use is growing.",
 "On the first, the Lawrence Berkeley National Laboratory put on-site use at about 17 billion gallons in 2023, but the water used at power plants to supply data centers at about 211 billion, roughly twelve times as much. On the second, a 2026 analysis found golf courses got only about 7 to 9% of their irrigation water from municipal supplies between 2005 and 2024. Data centers mostly draw on local public systems. Lawns are often watered from those systems too, so this point bears more on golf than on lawns. On the third, the lab projects on-site use could double or quadruple by 2028 while golf use is falling, and one analysis that counts power-plant water has data centers passing golf courses by about 2028.",
 "This shows that the on-site comparison understates data centers' pull on public supplies and its possible growth. It doesn't show how much of the power-plant water comes from stressed local sources, which varies by grid and region.",
]
open('data/threads/race.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/water.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (r,w)])

# Reviewer fixes (Haiku, 2026-12-05): golf-vs-lawn caveat kept, 'irrigation water', 'possible growth'. Declined: retitling rc4a (its title states the reply's claim).
