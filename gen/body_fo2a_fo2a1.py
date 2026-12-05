# Applied 2026-12-05 (hour run): bodies for forced fo2a and fo2a1, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/forced.json')); m={x['id']:x for x in t['nodes']}
a=m['fo2a']; b=m['fo2a1']
for n in (a,b): assert not n.get('body')
assert a['t']=="Customers don't want them, and wrong answers cost money"; a['t']="Most customers don't want them, and wrong answers cost money"
a['body']=[
 "This reply answers the point that support bots answer easy questions quickly, citing Klarna's own figure that its AI assistant handled two-thirds of its customer service chats in its first month.",
 "It makes two points. The first is what customers say they want. In a 2024 Gartner survey, 64% of customers said they would prefer companies didn't use AI for customer service, and 53% said they would consider switching to a competitor if a company did. The second is cost. In 2024 a British Columbia tribunal held Air Canada liable after its chatbot gave a customer wrong information about bereavement fares.",
 "This shows that many customers dislike AI service and that a bot's mistakes can cost the company. It doesn't show how customers behave in practice, since saying they would consider switching isn't the same as switching.",
]
b['body']=[
 "This reply answers the point that customers don't want AI support and that wrong answers cost money.",
 "It says the fix is to keep a human within reach, and that some companies have already moved that way. In 2025 Klarna began hiring people again so customers could always reach a person, after its CEO said the AI-first approach had led to lower quality. A Gartner survey published in November 2026 found that some service leaders who had cut human agents because of AI had already rehired, or planned to.",
 "This shows that at least one early adopter, Klarna, has moved back toward human agents. It doesn't show how many companies offer an easy route to a person, or how well it works for the customers who need it.",
]
open('data/threads/forced.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])
# Reviewer fixes applied: 2, and the suggested 'Most customers' retitle of fo2a. Declined 1 (opening restates the parent's claim, as every body does), 3-5 (the tk, CEO statement, 'always' and the Gartner rehiring finding are in the move's reviewed summary and sources).
