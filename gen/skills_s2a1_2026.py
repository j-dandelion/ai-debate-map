# Applied Dec 2, 2026 (2025-source sweep: skills s2a1 updated with 2026 Gallup teacher and student surveys, including the evidence that cuts against it). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['k12dive_gallup26']={'title':'K-12 Dive: Educators who use AI say it frees up time to interact with students (Walton Family Foundation-Gallup, Oct 2026)','url':'https://www.k12dive.com/news/educators-who-use-ai-say-it-frees-up-time-to-interact-with-students/833264/'}
S['edweek_genz26']={'title':'Education Week: Survey reveals shifting Gen Z attitudes toward AI (Gallup Voices of Gen Z, Apr 2026)','url':'https://www.edweek.org/technology/frustration-anger-survey-reveals-shifting-gen-z-attitudes-toward-ai/2026/04'}
S['gallup_guidance26']={'title':'Gallup: Teachers receive no formal guidance on AI (May 2026)','url':'https://news.gallup.com/poll/710534/teachers-receive-no-formal-guidance.aspx'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/skills.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['s2a1']
n['x']="Most teachers now use AI for their work: 59% of K-12 educators did in the 2025-26 school year, Gallup found, and in 2025 weekly users said it saved about six hours a week. A Northeastern student who found ChatGPT output in a professor's course notes asked for over $8,000 in tuition back; the university said no."
n['body']=[
 "This reply answers the call for schools to change how they test, with oral exams, in-class writing and projects that use AI openly. It points to a double standard: teachers lean on AI while students are often told not to.",
 "Teacher use is now the norm. In Walton Family Foundation and Gallup surveys, six in ten public school teachers used AI for their work in 2024-25, and weekly users estimated saving 5.9 hours a week; in the 2025-26 school year, 59% of K-12 educators said they used AI tools. Yet in spring 2026 only 18% of teachers said administrators had given them formal guidance on how to use it. At Northeastern in 2025, a student who found ChatGPT output in a professor's notes asked for over $8,000 of tuition back and was refused.",
 "The student side has shifted, though. In Gallup's spring 2026 survey of Gen Z, nearly three-quarters of K-12 students said their schools had rules on AI for schoolwork, up from 51% a year earlier, and about two-thirds said they were allowed to use AI in class.",
 "The move claims that teachers using AI while restricting students looks like a double standard. It doesn't show the restriction is wrong, and the reply below argues that teachers already know the material while students are there to learn it.",
]
n['src']=['gallup_teachers','k12dive_gallup26','gallup_guidance26','edweek_genz26','northeastern_refund']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 6 of 8 (K-12 educators base,
# "widespread", 18% with its survey base, Gen Z survey base and reworded, Northeastern reworded, title now
# "...still face limits on it"). The JSON note was a diff-display artifact; the June 2025 survey is also a
# Walton Family Foundation-Gallup study, so that attribution stays.
