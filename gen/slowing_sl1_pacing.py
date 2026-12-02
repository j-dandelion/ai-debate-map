# Applied 2026-12-02 (2025-source sweep, top lead): sl1 gains July 2026's "Pacing the Frontier" staff statement
# and Sept 2026's Amodei essay, with critics. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['pacing_letter_fortune']={'title':'Fortune: Staff at Anthropic, DeepMind, OpenAI and Meta ask Washington to help build tools to slow AI (Jul 29, 2026)','url':'https://fortune.com/2026/07/29/anthropic-deepmind-openai-meta-washington-ai-slowdown-plan'}
S['pacing_letter_eweek']={'title':'eWeek: Nearly 1,300 AI workers urge US to prepare tools to slow frontier AI (Jul 30, 2026)','url':'https://www.eweek.com/news/ai-workers-us-frontier-ai-slowdown-tools/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slowing.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['sl1']
n['body'].insert(2,"The 2026 calls fit that description. In July, more than 1,200 employees of frontier AI companies, among them Anthropic's chief executive and OpenAI's chief scientist, signed 'Pacing the Frontier', asking the US government to back an international effort to build the means to slow the most advanced, increasingly automated AI work if that becomes necessary. It asked for no slowdown yet, and OpenAI and Anthropic both voiced support. Critics questioned it: economist Christian Catalini asked why US labs would hold back if China won't, and former Microsoft executive Steven Sinofsky noted the companies could simply stop on their own.")
n['src']=n['src']+['pacing_letter_fortune','pacing_letter_eweek']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Later in place: added pacing_letter_cnn (CNN via ABC7) for the two labs' statements of support.
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1 was already done; 2 ("fits that
# description, loosely", since it asks for no slowdown now) and 3 (Google and Meta staff named) applied; kept
# "more than 1,200" (true of every count reported).
