# Applied 2026-12-05: skills s2a2's body fell to 119 words after review fixes; one sentence from its own summary's
# finding added so it meets the 120-word floor. Do not re-run.
import json
t=json.load(open('data/threads/skills.json')); m={x['id']:x for x in t['nodes']}
b=m['s2a2']['body']; o="On this view, a detector's score is not safe grounds for accusing a student."
assert b[1].count(o)==1
b[1]=b[1].replace(o,"The same tools that rarely misjudged one group of students wrongly flagged most of the other group's work. On this view, a detector's score is not safe grounds for accusing a student.")
open('data/threads/skills.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(x.split()) for x in b))
