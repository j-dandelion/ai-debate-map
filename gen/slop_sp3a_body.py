# Applied 2026-12-02: body for slop sp3a with Graphite's 2026 study and its own limits (Axios, Search Engine
# Land). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['axios_graphite_2026']={'title':'Axios: AI hasn’t overtaken human writers online (May 15, 2026; on Graphite’s 2026 study, an SEO agency)','url':'https://axios.com/2026/05/15/human-vs-ai-written-articles'}
S['axios_graphite_2025']={'title':'Axios: AI writing hasn’t overwhelmed the web yet (Oct 14, 2025; Graphite’s search and chatbot findings)','url':'https://www.axios.com/2025/10/14/ai-generated-writing-humans'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slop.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['sp3a']
n['body']=[
"This reply answers the claim that junk content is nothing new, since content farms filled the web long before AI. It says the difference is cost: content farms had to pay writers, while AI can turn out articles for almost nothing, so the volume can grow far faster.",
"The clearest numbers come from Graphite, a search-marketing agency. Its 2026 study ran about 55,400 English-language articles from the Common Crawl web archive, published from January 2020 to March 2026, through three AI detectors. Within a year of ChatGPT's release, mostly AI-written pieces made up 35.9% of new articles, and 48% within two years; the share has stayed around half since early 2025, at an estimated 49.9% in early 2026.",
"The same company's findings also limit the point. The share has stopped climbing, and Graphite's 2025 follow-up found that 86% of the articles appearing in Google results and 82% of those cited by ChatGPT and Perplexity were human-written. AI detectors make mistakes, and researchers told Axios a definitive count isn't possible with current tools.",
"The reply shows AI made junk content cheap to produce at enormous scale. It doesn't show that most of it reaches readers.",
]
n['src']=['graphite_2026','axios_graphite_2026','axios_graphite_2025']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1, 3, 4, 5, 6 applied in substance; 2 kept (cheap production is the reply's own argument, stated as 'it says').
