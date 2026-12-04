# Applied 2026-12-04 (hour run): body for kids kd2a, a reply that had none. Built only from facts in its summary and
# sources already in the map. Do not re-run.
import json
f='data/threads/kids.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['kd2a'].get('body')
m['kd2a']['body']=[
 "This reply answers the claim that kids will need AI skills, since AI will be part of most jobs, and that teaching them to use it critically beats banning it. It says the order matters: basics come first.",
 "Its argument is that kids need to learn to write, reason and do math themselves before they can judge what an AI tells them, and that leaning on it too early can stunt those skills. Its evidence is an MIT Media Lab study, released in June 2025 as a preprint, before peer review, in which people who wrote essays with ChatGPT showed the weakest brain engagement and the worst recall of what they had written. The study was small (54 participants), and was run with adults rather than children.",
 "This shows a reason to time AI use rather than to start it as early as possible. It doesn't show at what age, or after which skills, AI use stops doing harm, and it doesn't settle what the study's adult results mean for children.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['kd2a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): 'brain engagement', June 2025 preprint before peer review in one place, dropped an inferred concession.
