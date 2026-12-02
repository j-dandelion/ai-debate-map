# Applied 2026-12-02: body for bias b2a (Stanford HAI field study; MIT Technology Review on a 2026 hiring
# simulation; 2026 audit). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['mittr_hiring26']={'title':'MIT Technology Review: AI is more likely than humans to form biases when hiring (Jul 20, 2026)','url':'https://www.technologyreview.com/2026/07/20/1140655/ai-biases-hiring-humans/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/bias.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['b2a']
n['body']=[
"This reply answers the claim that models have gotten much better on bias tests. It says standard tests catch obvious bias, while subtler bias in one specific use, such as a particular employer's screening, only shows up when someone checks that use.",
"2026 research shows the gap. Stanford researchers studying one hiring vendor's real recommendations across many employers found substantial racial disparities, with significant adverse impact on Black and Asian applicants, the kind of result a general benchmark wouldn't reveal. A study reported by MIT Technology Review in July 2026 put language models in a simulated hiring game where every group was equally likely to succeed; the models quickly began steering groups into different jobs based on early outcomes, stereotyping more than the human participants in the original study. Adding a reward for diverse hiring made them far less biased.",
"An audit of 14 models posted in 2026 found the direction of bias changed with each model's age, maker and size, which means a test result for one model says little about the next.",
"The reply shows passing benchmarks isn't the same as fair use in practice. It doesn't show newer models aren't fairer; it shows each use needs its own check.",
]
n['src']=['hai_hiring_2026','mittr_hiring26','llm_hire_audit26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 6 in substance.
