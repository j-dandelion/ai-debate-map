# Applied 2026-12-02: opening body for connect h0 from sources already on the map (Common Sense 2025;
# Stanford Aug 2026; MIT and OpenAI 2025). No new sources. Do not re-run.
import json
f='data/threads/connect.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['h0']
n['body']=[
"This opening argues that AI is starting to replace human connection. Companion chatbots imitate friendship and romance, are always available and never tire, and some users come to depend on them instead of on people.",
"Use is widespread among the young. In a 2025 Common Sense Media survey, 72% of US teens had used AI companions, and about a third found talking to AI as satisfying as talking to friends, or more so. Research on adults points to who is most at risk: Stanford researchers surveying 1,131 Character.AI users in 2026 found that people with small offline social circles reported more loneliness after turning to the bots for emotional support, and a four-week MIT and OpenAI study of nearly 1,000 people linked heavier daily chatbot use to more loneliness and dependence.",
"States have started to respond with laws aimed at companion chatbots, and several lawsuits accuse companies of building them to foster attachment.",
"The opening shows real reliance among some users. It doesn't show most people are replacing friends, which the replies below dispute: in the same survey, 80% of teens said they put real friendships first.",
]
n['src']=['chatbot_laws','cs_companions','stanford_companions26','mit_affect']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 6.
