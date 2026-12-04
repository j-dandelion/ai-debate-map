# Applied 2026-12-04 (hour run): bodies for jobs j2b and skills s1a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
fj='data/threads/jobs.json'; tj=json.load(open(fj)); mj={x['id']:x for x in tj['nodes']}['j2b']
fs='data/threads/skills.json'; ts=json.load(open(fs)); ms={x['id']:x for x in ts['nodes']}['s1a']
assert not mj.get('body') and not ms.get('body')
mj['body']=[
 "This reply answers the claim that productivity gains create demand for work elsewhere, through cheaper services, new products and more output. It says that demand only turns into jobs if the people who want things can pay for them.",
 "Its evidence is a 2024 paper by the economists Anton Korinek and Donghyun Suh that models scenarios for the transition to artificial general intelligence. In their model, if machines can do every task people can, wages collapse: there are still unmet wants, but people's labor no longer earns the money to meet them.",
 "This shows that the demand argument rests on people keeping an income from work. It doesn't show that wages will collapse. The result holds in a scenario where machines can do every task people can, and it comes from a model, not from data.",
]
ms['body']=[
 "This reply answers the claim that people hand skills to tools like calculators and GPS all the time without getting dumber. It says writing and reasoning are different from arithmetic, because writing is how people work out what they think.",
 "It cites two sources. In a small MIT Media Lab study that measured brain activity, with 54 participants, ChatGPT users showed the weakest engagement and the worst recall of what they had written. The study was released as a preprint in June 2025, before peer review. The 2026 International AI Safety Report, as covered by heise, also notes early evidence that relying on AI weakens critical thinking and encourages automation bias, the habit of trusting AI output without checking it.",
 "This shows a reason for concern that offloading writing may cost more than offloading arithmetic. It doesn't show lasting harm: the MIT study is small and was not peer-reviewed when released, and the safety report calls the evidence early. The next reply points out that, in the same study, people who wrote on their own first and then used AI to revise showed strong engagement.",
]
open(fj,'w').write(json.dumps(tj,indent=1,ensure_ascii=False)+'\n')
open(fs,'w').write(json.dumps(ts,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m['body']) for m in (mj,ms)])

# Reviewer fixes (Haiku, 2026-12-04): unmet wants wording, dropped uncited 'hasn't happened', 'all the time' per parent, heise attribution, s1a1 engagement wording. Declined: none.
