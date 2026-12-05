# Applied 2026-12-05 (hour run): bodies for psychosis ps3a and ps3a1, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/psychosis.json')); m={x['id']:x for x in t['nodes']}
a=m['ps3a']; b=m['ps3a1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that most people use chatbots without harm, since OpenAI's own estimate that 0.07% of weekly users show possible signs of psychosis or mania means more than 99.9% show no such signs.",
 "It says a rare problem in a product this large still adds up. A small share of hundreds of millions of weekly users is hundreds of thousands of people a week. More than a million people worldwide develop schizophrenia or a related disorder each year, and a 2026 study reported by PsyPost suggests that people in a first episode may be the most vulnerable. On this view, products with this reach need safeguards sized to it.",
 "This shows that a low rate can still mean many people. It doesn't show how many of them were harmed by a chatbot rather than simply using one, and OpenAI's estimate is the company's own.",
]
b['body']=[
 "This reply answers the point that a rare problem across hundreds of millions of users still means hundreds of thousands of people a week, so safeguards should match that reach.",
 "It says safeguards can be aimed at the people at risk without restricting everyone. Since January 2026, California's SB 243 has required companion chatbots to have protocols for users who express suicidal thoughts or self-harm, including referrals to crisis services, with extra protections for minors. New York passed a similar law. Neither targets delusions directly, but on this view they show that rules can be aimed at a specific risk.",
 "This shows that targeted rules exist and can be written. It doesn't show that they work, or that rules like them would reach delusions, which these laws don't address.",
]
open('data/threads/psychosis.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: "show none" narrowed to "no such signs".
# Declined: widening to "mental health emergencies" (OpenAI's October 2025 figure of 0.07% was for possible signs
# of emergencies related to psychosis or mania) and naming Columbia Magazine for the schizophrenia figure (not
# checked which of the move's sources carries it; it goes to leads instead).
