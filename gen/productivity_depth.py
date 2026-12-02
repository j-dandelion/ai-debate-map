# Applied Dec 1, 2026 (productivity depth: pd0, pd1a1). Do not re-run.
import json
f='data/threads/productivity.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['pd0']['body']=[
 "The argument is that AI assistants let people get more done in the same time, especially in writing and routine knowledge work, and that the gains show up in careful studies, not just in sales pitches.",
 "The main evidence is a study by Erik Brynjolfsson, Danielle Li and Lindsey Raymond, published in the Quarterly Journal of Economics in 2025. A company gave 5,179 customer-support agents an AI assistant in stages, which let the researchers compare agents with and without it. Issues resolved per hour rose about 14% on average and 34% for novice and low-skilled agents, with little change for the most experienced. Customer sentiment improved and more agents stayed in the job.",
 "A randomized experiment points the same way. Shakked Noy and Whitney Zhang of MIT gave 453 college-educated professionals two short writing tasks, and half of them got ChatGPT for the second. Their time fell about 40% and the quality of their work, rated by professionals who didn't know who had used AI, rose 18%. Weaker writers gained the most. The tasks were short and needed no company knowledge or fact-checking, which the authors say could shrink the gains at work.",
 "The move claims that AI raises output in real jobs, by measurable amounts. Its evidence covers support work and short writing tasks, not every kind of work, and it doesn't show the gains adding up across a whole company. The replies take up both points.",
]
D['pd0']['src']=['genai_work','noy_zhang']
D['pd0']['checked']='2026-12'
D['pd1a1']['body']=[
 "The reply argues that writing code faster doesn't mean shipping software faster. If AI produces more code, the work shifts to the people who must review it and fix what it gets wrong.",
 "Its evidence is a 2025 report by Faros AI, built from work-tool data on more than 10,000 developers in 1,255 teams, through June 2025. Teams in their heaviest-AI quarters, compared with their lightest, completed 21% more tasks and merged 98% more pull requests, the batches of code changes that a colleague reviews before they're accepted. But those batches were 154% larger, review time rose 91%, and bugs per developer rose 9%. The report found no significant link between AI use and company-wide delivery, measured by the standard software-delivery metrics known as DORA.",
 "Faros sells engineering analytics and tools for managing AI coding spend, so it has a stake in how the results are read. The study tracks correlations; it doesn't test what causes them.",
 "The move claims that, so far, gains for individual developers stall at review and don't reach the company. It doesn't show that the bottleneck is permanent.",
]
D['pd1a1']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['noy_zhang']={'title':'MIT News: Study finds ChatGPT boosts worker productivity for some writing tasks (Noy and Zhang, Science, Jul 2023)','url':'https://news.mit.edu/2023/study-finds-chatgpt-boosts-worker-productivity-writing-0714'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message).
