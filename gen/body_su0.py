# Applied 2026-12-04 (hour run): body for successor su0, the opening, which had none. Source read via fetch:
# OfficeChai (Mar 9 2025) on Richard Sutton's July 2023 talk; Vox (2026) is already cited by su2. Do not re-run.
import json
f='data/threads/successor.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['su0']
assert not m.get('body')
m['body']=[
 "This opening states a minority view held by some AI researchers: that if AI comes to surpass humans, being succeeded by it would not be a disaster but the next step in evolution, and something to welcome.",
 "Its best-known advocate is Richard Sutton, a pioneer of reinforcement learning who shared the 2024 Turing Award, computing's highest honor. In a talk in July 2023, reported by OfficeChai, he described a succession from ordinary humans to enhanced humans and then to AIs. He asked why humans would want greater intelligent beings kept subservient to them, said the biggest risk to a good succession is fear and trying to control everything, and argued that humanity should accept a more humble place. In his view a successful succession would bring economic abundance and scientific achievement.",
 "This shows that the view is held by a respected figure in the field, not only on its fringes. It doesn't show how many researchers share it, and it rests on assumptions the replies dispute: that an AI successor would have experiences or values worth handing the future to, that caring about one's own kind is a bias, and that a few technologists can make that choice for everyone else.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: dropped "minority", "best-known" and "computing's
# highest honor", explained reinforcement learning, named Barto, "scientific glory" as in the source, narrowed what
# one advocate shows. Declined: replacing "caring about one's own kind is a bias" (it is the assumption su1 disputes).
