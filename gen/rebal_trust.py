# Applied 2026-12-04 (rebalance run): defender reply under trust tr1b ("pushed back on, it defends its
# answer"): tr1b1, checking that goes outside the chat works far better than arguing inside it. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['stanford_factcheck_rag26']={'title':'Stanford Cyber Policy Center: AI Chatbots Struggle at Fact-Checking, but Curated Evidence Can Help (Feb 17, 2026)','url':'https://cyber.fsi.stanford.edu/news/ai-chatbots-struggle-fact-checking-curated-evidence-can-help'}
S['deverna_factcheck_arxiv']={'title':'DeVerna, Yang, Yan and Menczer: LLM fact-checking of PolitiFact claims with and without curated evidence (arXiv 2511.18749, preprint)','url':'https://doi.org/10.48550/arXiv.2511.18749'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/trust.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'tr1b1','w':'d','s':2,
 't':'Checks against outside sources work much better than arguing in the chat',
 'x':"The persuasion study tested arguing with the model, not checking it against trusted sources. A 2026 preprint found that giving 15 models vetted fact-checks raised the best score for labeling political claims from 0.27 to 0.90.",
 'src':['deverna_factcheck_arxiv','stanford_factcheck_rag26'],'checked':'2026-12',
 'body':[
 "This reply answers the finding that questioning a model inside the same conversation mostly made it argue harder for its answer. It says that study tested only one kind of checking. The smart-colleague advice works when the checking step brings in evidence from outside the chat, and the evidence on that route looks much better.",
 "A preprint by researchers at Indiana, Binghamton and Texas A&M, summarized by Stanford's Cyber Policy Center in February 2026, tested 15 models from OpenAI, Google, Meta and DeepSeek on more than 6,000 claims that PolitiFact had rated over 18 years. Each model had to pick one of PolitiFact's six labels. Working from their own knowledge, the models scored between about 0.1 and 0.3 on the study's measure (macro F1, where 1 is perfect). When each claim came with summaries of the most relevant PolitiFact articles, the best setup scored 0.90, up from 0.27. Extra reasoning added only about 0.06 on average.",
 "This shows that answers tied to vetted outside sources can be far more reliable than a model's unaided answers, which supports checking against sources over arguing in the chat. It doesn't show that people do this in practice, or that they resist a confident model when the sources disagree. The test used only PolitiFact claims, most of them older than the models, and the paper is a preprint."],
 'cx':by['tr1b'].get('cx'),
 'tk':"Both points can hold: arguing in the chat rarely moves the model, and outside evidence helps a lot. What is unknown is whether people under time pressure actually check against outside sources.",
 'kind':'facts','n':[]}
by['tr1b']['n'].append('tr1b1')
for k in ('cx','tk','kind'): by['tr1b'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('tr1b'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 7 of 7, adjusted: dropped "2026" and
# "vetted" from the summary (preprint is Nov 2025); title narrowed to what the study measured; paragraph 3 says
# the study didn't compare with arguing in the chat and notes summaries and labels share PolitiFact; "older than
# the test"; macro F1 explained; "smart colleague" spelled out; author list instead of an incomplete affiliation list.
