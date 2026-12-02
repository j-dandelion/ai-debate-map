# Applied 2026-12-02: opening body for skills s0 (Oregon State 2026; a 120-student randomized trial; Bocconi and
# OpenAI 2026 experiment as counterpoint). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['osu_johnny']={'title':'Choudhuri et al.: Why Johnny can’t think, GenAI’s impacts on cognitive engagement (Oregon State University, arXiv preprint, Jan 2026)','url':'https://arxiv.org/abs/2601.22430'}
S['crutch_rct']={'title':'ChatGPT as a cognitive crutch: randomized trial of knowledge retention in undergraduates (journal article, hosted by CSU East Bay)','url':'https://www.csueastbay.edu/writing/files/docs/chat-gpt-as-cognitive-crutch.pdf'}
S['bocconi_openai26']={'title':'OpenAI: What students gain from ChatGPT and critical-thinking training (Aug 2026; Bocconi University with OpenAI Economic Research)','url':'https://openai.com/index/what-students-gain-from-chatgpt-critical-thinking-training/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/skills.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['s0']
n['body']=[
"This opening argues that relying on AI weakens people's thinking. When a tool does the writing and problem-solving, people practice those skills less, and skills that aren't used fade.",
"Some studies point that way. In a randomized trial with 120 undergraduates, half studied with ChatGPT and half with traditional methods, and knowledge was tested by surprise 45 days later; the authors concluded that AI help may make first learning easier while undermining the effortful work that makes learning last. A January 2026 survey study by Oregon State University researchers found that students who trusted and routinely used generative AI reported significantly lower engagement in reflection and critical thinking in their STEM courses.",
"Other evidence is more mixed. In a 2026 randomized experiment with more than 1,000 students, run by Bocconi University researchers with OpenAI's economic research team, ChatGPT access made students' work more polished and coherent, and separate training in causal reasoning led them to produce more original ideas; the two helped in different ways. OpenAI took part in that study.",
"The opening shows heavy, uncritical use can come at a cost to learning. It doesn't show all use does, which the replies below argue about.",
]
n['src']=['mit_brain','iasr_sum','crutch_rct','osu_johnny','bocconi_openai26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1, 2, 3, 5, 6 applied; 4 kept (the opening's own argument, framed as such).
