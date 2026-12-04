# Applied 2026-12-04 (hour run): body for okay ok1a, a reply that had none. Built only from facts in its summary and
# sources already in the map. Do not re-run.
import json
f='data/threads/okay.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['ok1a'].get('body')
m['ok1a']['body']=[
 "This reply answers the point that using AI defeats the purpose when an assignment exists to build a skill. It doesn't dispute that. It says the problem is when AI comes in, not whether it does: use it as a tutor instead of a ghostwriter.",
 "Its evidence is the same MIT Media Lab study the point cites, released in June 2025 as a preprint before peer review. Participants who wrote their essays with ChatGPT showed the weakest engagement and the worst recall of what they had written. But in the same study, participants who wrote on their own first and then used AI to revise showed strong engagement. The reply reads that as a lesson about order: write first, then bring in the tool.",
 "This shows that one way of using AI for essays kept participants engaged in that study. It doesn't show that the effect holds outside a small study of adults writing essays, or that students given the choice will actually write first.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['ok1a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): ChatGPT group wording per the study, 'showed strong engagement', participants and essays rather than students and schoolwork.
