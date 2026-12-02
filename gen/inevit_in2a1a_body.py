# Applied 2026-12-02: body for inevit in2a1a with 2026 evidence (Call for Control without the US or China; US
# response to the pacing essay). No new sources. Do not re-run.
import json
f='data/threads/inevit.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['in2a1a']
n['body']=[
"This reply answers the claim that the costliest AI systems have chokepoints, since the computing they need is concentrated in a few places that governments can see and regulate. It grants the concentration and says that's the problem: the US and China host most of that capacity, and they are racing each other.",
"For rules on the biggest systems to work, both would have to accept limits at about the same time. A side that holds back alone falls behind, and limits do nothing about models already published.",
"Events in 2026 fit the reply. In September, 22 leaders from 20 countries and the European Union signed a call for control of the most advanced AI, asking for outside testing and possibly an international body to check compliance; neither the US nor China signed, and Al Jazeera reported that both had rejected calls to slow AI development. When Anthropic's chief executive urged the industry that month to slow its pace, President Trump answered that whoever wins AI wins, and said he wanted the US to keep leading China.",
"The reply shows the main obstacle is political rather than technical. It doesn't show agreement between the two is impossible: arms-control deals between rivals have happened before, though this one has not.",
]
n['src']=['control_call_aj','control_call_2026','pace_frontier_rits']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 2, 3 and 5 applied; 4 reworded as
# "the reply's point is"; 1 concerned the reviewer brief, not the body.
