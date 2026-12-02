# Applied 2026-12-02: body for inevit in2a1 with 2026 compute-concentration data (Epoch AI via OfficeChai;
# Stanford AI Index via Al Jazeera). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['epoch_us_share_oc']={'title':'OfficeChai: The US share of new AI compute rose from 60% in 2024 to 78% in the first half of 2026 (on Epoch AI chip-import data, Oct 2026)','url':'https://officechai.com/ai/the-uss-share-of-new-compute-has-risen-from-60-in-2024-to-78-in-first-half-of-2026/'}
S['aj_ai_race_charts']={'title':'Al Jazeera: China vs US, who is winning the AI race, in four charts (Sept 2026)','url':'https://aljazeera.com/news/2026/9/24/china-vs-us-who-is-winning-the-ai-race-in-four-charts'}
S['epoch_chip_owners']={'title':'Epoch AI: Introducing the AI Chip Owners explorer (Apr 2026)','url':'https://epoch.ai/latest/introducing-the-ai-chip-owners-explorer'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/inevit.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['in2a1']
n['body']=[
"This reply answers the claim that AI can't be controlled because a model is just a file anyone can copy. It grants that for published models and points to what the most capable new systems need: vast amounts of computing power, which is concentrated and hard to hide.",
"Microsoft reported in November 2025 that the US and China host 86% of the world's data-center capacity, though it didn't say how that was measured. Estimates from 2026 point to even tighter concentration in AI chips. Epoch AI, working from customs and production data, estimates the US received 72% of the AI computing power added worldwide since 2022 and 78% in the first half of 2026, against about 10% for China since 2022, as reported by OfficeChai. Stanford's 2026 AI Index puts Nvidia at more than 60% of global AI computing capacity among major chip designers, according to Al Jazeera.",
"These are estimates, and Epoch notes that its figures for China leave out smuggled chips. Concentration also cuts both ways: it gives a few governments leverage, but only if they choose to use it, and it doesn't reach models already released.",
"The reply shows the frontier is a much narrower target than AI as a whole. It doesn't show that anyone will regulate it.",
]
n['src']=['ms_diffusion_nov2025','epoch_us_share_oc','aj_ai_race_charts','epoch_chip_owners']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 6 in substance (smuggling caveat
# tied to its own dataset; "growing US share of new AI computing"; H100-equivalent unit explained; Microsoft and
# Stanford lines reworded; data centers vs frontier noted; "suggests").
