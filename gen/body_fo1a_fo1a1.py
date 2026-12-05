# Applied 2026-12-05 (hour run): bodies for forced fo1a and fo1a1, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/forced.json')); m={x['id']:x for x in t['nodes']}
a=m['fo1a']; b=m['fo1a1']
for n in (a,b): assert not n.get('body')
assert b['t']=='Off switches are spreading'; b['t']='Some products now have off switches'
a['body']=[
 "This reply answers the claim that huge use shows demand, such as Google's own figure that AI Overviews in its search reach more than 2.5 billion people a month.",
 "It says counting users doesn't show that people wanted a feature that came switched on. Its example is a lawsuit. In 2025 Australia's competition regulator, the ACCC, sued Microsoft, alleging that it told about 2.7 million subscribers they had to accept its Copilot AI along with a price rise of up to 45%, or cancel. According to the regulator, a cheaper plan without Copilot was shown only once people started to cancel.",
 "This shows a case where staying with an AI feature may have reflected a hidden choice rather than a wish for it. The claims are the regulator's allegations, and it doesn't show how common such tactics are.",
]
b['body']=[
 "This reply answers the point that use isn't consent when there's no way out, as alleged in the Australian case against Microsoft.",
 "It says some ways out now exist. In 2026 Firefox added a single setting that blocks its current and future AI features, and DuckDuckGo offers a version of its search without AI answers. After the Australian lawsuit, Microsoft apologized and offered refunds to subscribers who switched to the plan without Copilot. On this view, where people can turn AI off, continued use says more about what they want.",
 "This shows that some off switches exist. It doesn't show that most people have one: the clearest examples come from smaller rivals, and many people stay with the defaults of the biggest products.",
]
open('data/threads/forced.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])
# Reviewer fixes applied: 2 (retitle, worded as 'Some products now have off switches'), 3, 6. Declined 1, 4, 5: the 2.7 million, 45%, noai search and refund details are in the move's reviewed summary and its sources.
