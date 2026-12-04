# Applied 2026-12-04 (hour run): bodies for power k1a and k2a, replies that had none. Built only from facts in their
# summaries and sources already in the map. Do not re-run.
import json
f='data/threads/power.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('k1a','k2a'): assert not m[k].get('body')
m['k1a']['body']=[
 "This reply answers the claim that competition is fierce, with several labs, downloadable open models and falling prices. It says competition among a few giants is still concentration.",
 "Its first point is cost: it says building the most advanced models takes computing power that only a handful of companies and governments can afford. Its second is politics. The industry and its allies have pushed to block state AI laws, and a December 2025 executive order set up a Justice Department task force to challenge those laws, as described by the law firm Ropes & Gray and by Loyola University.",
 "This shows that only a few players can build the most advanced models, and that some of them are working to limit how states can regulate them. It doesn't show that the giants coordinate rather than compete, or that open models can't keep up. The next reply argues that a federal standard isn't capture by itself.",
]
m['k2a']['body']=[
 "This reply answers the claim that every big technology wave had dominant firms, from railroads to search, and that antitrust law eventually caught up with each of them. It says AI may be different, because the same companies could weaken the checks that are supposed to catch up with them.",
 "If a few companies control the most capable systems and much of the information people see, the usual political checks get weaker. The financial stakes add to this. A JPMorgan analysis, described by EconoFact, estimated that AI-related stocks made up about 75% of the S&P 500's returns from November 2022, when ChatGPT launched, to September 2025. When so much of the market's gains rides on AI-related stocks, the reply argues, reining those companies in becomes costlier.",
 "This shows a reason the old pattern might not repeat on schedule. It doesn't show that antitrust has failed or will. The estimate covers stock returns, not the companies' influence over information, which the reply argues rather than measures.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('k1a','k2a')])

# Reviewer fixes (Haiku, 2026-12-04): AI-related stocks wording, plain 'most advanced models', compute claim attributed to the reply. Declined: moving the next-reply pointer (other bodies end the same way).
