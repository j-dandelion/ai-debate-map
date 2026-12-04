# Applied 2026-12-04 (rebalance run): second reply under race rc4a ("the frontier is where a lasting lead would
# come from"), critic side: rc4a2, Chinese open-weight models now lead downloads and routed usage. Forks a
# straight line and keeps the last-word balance. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['tc_openrace26']={'title':'TechCrunch: The real AI race may no longer be at the frontier (Jul 2026)','url':'https://techcrunch.com/2026/07/14/the-real-ai-race-may-no-longer-be-at-the-frontier-open-models-hugging-face/'}
S['eo_hf41_26']={'title':'EqualOcean: Chinese models account for 41% of Hugging Face downloads, overtaking US (Jul 2026; on Hugging Face\'s spring 2026 report)','url':'https://equalocean.com/news/2026073122070-chinese-models-account-41-hugging-face-downloads-overtaking-us'}
S['wing_openweight26']={'title':'Wing VC: China\'s open-weight takeover (Jun 2026; investor analysis of OpenRouter data)','url':'https://www.wing.vc/content/chinas-open-weight-takeover'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/race.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'rc4a2','w':'c','s':2,
 't':'Developers are choosing Chinese open models',
 'x':"A frontier lead may not decide what gets used. Chinese open-weight models made up 41% of Hugging Face downloads in spring 2026, ahead of US models, and an investor's analysis of OpenRouter data put them at about 61% of the tokens routed there by May 2026, up from about 2% in late 2024.",
 'src':['tc_openrace26','eo_hf41_26','wing_openweight26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that a lasting lead would come from the frontier, where the US is ahead in top models and compute. It says that while the US leads at the top, developers building on models they can download and run are increasingly picking Chinese ones, so the frontier lead isn't turning into a lead in what is used.",
 "According to TechCrunch and EqualOcean, Hugging Face's spring 2026 report found that Chinese open-weight models accounted for 41% of downloads on the site, overtaking US models, with Alibaba's Qwen family alone spawning more than 113,000 derived models. TechCrunch reported that the six most popular models on OpenRouter, a service that routes requests to many models, were all Chinese open models, from firms including Tencent, Xiaomi and DeepSeek, with Anthropic's Claude Opus 4.7 seventh. Wing, a venture capital firm, estimated Chinese models' share of OpenRouter tokens at about 61% by May 2026.",
 "This shows China gaining ground in the open, low-cost layer developers build on. It doesn't show the frontier lead is irrelevant: Wing itself says the US still sets the quality ceiling and takes most industry revenue, downloads don't prove production use, and routers miss the much larger direct traffic to products like ChatGPT and Gemini."],
 'cx':'Whether a lasting advantage comes from having the best models or from having the most widely built-on ones.',
 'tk':'The data shows two different leads: the US at the top, China in open models developers adopt. Which one lasts is the open question.',
 'kind':'prediction','n':[]}
by['rc4a']['n'].append('rc4a2')
i=[x['id'] for x in N].index('rc4a1'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 8 of 8 in substance (Alibaba, not
# Qwen; "low-cost" cut; Wing's 56% alongside 61%; EqualOcean's caveats on inflated downloads and US firms;
# "Hugging Face's own" report; title "gaining ground"; one paraphrase reworded; "tokens" explained). kind kept
# as "prediction" because the crux asks which lead will last.
