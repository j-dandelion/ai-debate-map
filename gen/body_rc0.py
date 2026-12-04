# Applied 2026-12-04 (hour run): body for race rc0, the opening, which had none. Sources read via fetch: Epoch AI
# data insight (Luke Emberson, Jan 2 2026) and The Next Web on the Stanford AI Index 2026 (Apr 19 2026). The
# existing CSIS source could not be fetched. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['epoch_uschina_eci']={"title":"Epoch AI: Chinese AI models have lagged the US frontier by 7 months on average since 2023 (Jan 2026)","url":"https://epoch.ai/data-insights/us-vs-china-eci"}
S['tnw_aiindex26']={"title":"The Next Web: Stanford's AI Index finds China has nearly closed the performance gap with the US (Apr 2026)","url":"https://thenextweb.com/news/stanford-ai-index-2026-china-us-performance-gap"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/race.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['rc0']
assert not m.get('body')
m['src']=m['src']+['epoch_uschina_eci','tnw_aiindex26']
m['body']=[
 "This opening states the case for racing: powerful AI is coming either way, and if democracies slow down, an authoritarian rival will build it first and set the terms for how it is used. On this view, the safest course is for democratic countries to stay ahead.",
 "The case rests on how close China is. Epoch AI, which tracks AI progress, reported in January 2026 that every model at the frontier since 2023 was developed in the US, but that Chinese models trailed by only about seven months on average, and as little as four. Stanford's 2026 AI Index, as reported by The Next Web, found that on a leaderboard based on people's preferences, the gap between the best American and Chinese models had shrunk to 2.7% by March 2026, down from far larger gaps across benchmarks in 2023. It also found US private AI investment was about 23 times China's, though China's state-directed spending is likely undercounted.",
 "This shows that the US lead is real but narrow, and on some measures shrinking. It doesn't show that a few months' lead decides who sets the terms, or that racing is the best way to keep it. The two measures also track different things. The replies argue that racing pushes safety aside, that winning has no clear finish line, and that racing and slowing down aren't the only choices.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: Epoch's full 4-14 month range and index named,
# the 2.7% Arena figure and the 2023 benchmark gap given separately as different measures, the premise attributed to
# the view, ends on what it doesn't show, source title narrowed. Not done: dropping csis_china (could not be fetched;
# left in leads to re-read).
