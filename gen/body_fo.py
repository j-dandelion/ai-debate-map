# Applied 2026-12-04 (hour run): bodies for forced fo1 and fo2, first replies that had none. Built only from
# facts already in their summaries and sources (Google I/O 2026 figures; CX Dive on Klarna). Do not re-run.
import json
f='data/threads/forced.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('fo1','fo2'): assert not m[k].get('body')
m['fo1']['body']=[
 "This reply answers the claim that AI is being pushed on people who didn't ask for it. It says that whatever the rollout looked like, the scale of use points to demand: people keep using features that help them.",
 "Its evidence is Google's own figure, given by its CEO at the company's I/O conference in 2026: AI Overviews, the AI summaries at the top of Google search results, reach more than 2.5 billion people a month. Companies that build these features argue that use on this scale wouldn't last if people found them useless.",
 "This shows the features are seen by a very large number of people. It doesn't show they were wanted. The figure is self-reported, and a reach number doesn't separate people who chose the feature from people who saw it because it was switched on by default in a product they already used. The next reply makes that point, with a case from Australia.",
]
m['fo2']['body']=[
 "This reply answers the claim that AI is being pushed on people who didn't ask for it, using customer service as the example. It says support bots give customers something they do want: quick answers to routine questions at any hour, while human agents handle the harder cases.",
 "Its evidence is Klarna, the payments company. In 2024 Klarna said its AI assistant handled two-thirds of its customer service chats in its first month, about 2.3 million conversations. These are the company's own figures, and they say how much work the bot took on, not how satisfied customers were.",
 "This shows a bot can take on a large share of routine contacts. It doesn't show customers preferred it, or that the answers were right. The next reply cites a survey in which most customers said they'd rather companies didn't use AI for service, and a case where a chatbot's wrong answer cost an airline. Klarna itself later started hiring people again so customers could always reach a human, which a later reply covers.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('fo1','fo2')])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: dropped the unsourced "wouldn't last"
# argument for the summary's "shows demand", named Pichai, plainer reach sentence, dropped "the payments
# company", "left Air Canada liable" for "cost an airline". Kept "Google's CEO" (the source names Pichai).
