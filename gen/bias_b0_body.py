# Applied 2026-12-02: opening body for bias b0 (UW 2024; Stanford HAI May 2026 field study; 2026 audit of 14
# LLMs). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['hai_hiring_2026']={'title':'Stanford HAI: AI hiring tools can yield racial bias and systemic rejection (May 26, 2026; Bommasani, Bana, Creel, Jurafsky, Liang)','url':'https://hai.stanford.edu/news/ai-hiring-tools-can-yield-racial-bias-and-systemic-rejection'}
S['llm_hire_audit26']={'title':'Can LLMs hire fairly? Racial bias in resume screening (arXiv preprint, 2026; audit of 14 models)','url':'https://arxiv.org/pdf/2606.28978'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/bias.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['b0']
n['body']=[
"This opening argues that AI bakes in discrimination. Models learn from human records, so they repeat human bias in decisions about hiring, lending and policing, and they do it at scale and out of sight.",
"Hiring has the most evidence. A 2024 University of Washington study gave AI models the same resumes under different names and found they favored names associated with white people and with men. In May 2026, Stanford researchers reported what they called the first large-scale study of hiring algorithms in real use, based on one vendor's recommendations across many employers; they found substantial racial disparities, with significant adverse impact on Black and Asian applicants, and warned that when one vendor screens most applicants in an industry, the same people can be turned away everywhere.",
"The picture isn't fixed. A 2026 preprint auditing 14 language models found the direction of bias depended on the model's age, maker and size: in OpenAI's models, a small tilt toward white candidates in 2023 became a small tilt toward Black candidates in 2024 and none in 2026.",
"The opening shows biased outcomes from AI hiring tools are documented. It doesn't show they are worse than the human decisions they replace, which the replies below take up.",
]
n['src']=['uw_bias','hai_hiring_2026','llm_hire_audit26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1, 2, 3, 5, 7 applied; 4 and 6 kept (the opening's own claim and title).
