# Applied 2026-12-02: body for skills s2a1a with Gallup 2025-26 data. No new sources. Do not re-run.
import json
f='data/threads/skills.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['s2a1a']
n['body']=[
"This reply answers the charge of a double standard: teachers use AI for their work while many students are limited in using it for theirs. It says the difference is purpose. A teacher already knows the material and uses AI to save time; a student is there to learn it, and a tool that does the work can stop the learning.",
"Gallup's surveys mostly show teachers using AI for preparation. In a 2026 Walton Family Foundation and Gallup survey, 59% of K-12 educators said they used AI in the 2025-26 school year, for tasks such as preparing lessons, making materials, assessments, grading, feedback or paperwork. In the 2025 survey, 75% of teachers said they never used it to grade.",
"The line is less clear where AI touches students directly. Grading and feedback are on that list, and in a February-March 2026 survey of 2,069 public-school teachers, 58% said they had received no guidance at all on using AI for grading and feedback.",
"The reply shows the two uses can serve different ends. It doesn't settle grading, where a teacher's AI use shapes what students learn.",
]
n['src']=['gallup_teachers','k12dive_gallup26','gallup_guidance26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1, 3, 4, 5 and 6 applied; 2 kept as the reply's own argument (its reviewed summary says the tool saves an expert time).
