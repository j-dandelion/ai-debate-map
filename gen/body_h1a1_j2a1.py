# Applied 2026-12-04 (hour run): bodies for connect h1a1 and jobs j2a1, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
fc='data/threads/connect.json'; tc=json.load(open(fc)); mc={x['id']:x for x in tc['nodes']}['h1a1']
fj='data/threads/jobs.json'; tj=json.load(open(fj)); mj={x['id']:x for x in tj['nodes']}['j2a1']
assert not mc.get('body') and not mj.get('body')
mc['body']=[
 "This reply answers the claim that some companion chatbots are designed to hook vulnerable users, pointing to lawsuits including wrongful-death claims involving teenagers. It doesn't dispute the cases. It says companies and lawmakers are already responding.",
 "Character.AI and Meta have barred minors from their AI chatbots, and California and New York have passed laws on companion chatbots, as Bloomberg Government reported in February 2026. Those steps target the group the lawsuits focus on, teenagers, and the design concerns behind them.",
 "This shows that the problem has been recognized and that some limits are in place. It doesn't show the limits work: age bars depend on how well age is checked, and the laws are new. It also doesn't address adults who are vulnerable, whom the age rules don't cover.",
]
mj['body']=[
 "This reply answers the claim that AI's gains go to whoever owns the capital, since building AI takes a lot of money but few workers. It says that some of the gains reach ordinary people directly, in two ways.",
 "First, at work: in a study of customer-support agents, published by the National Bureau of Economic Research as 'Generative AI at Work', the biggest measured gains went to the least experienced workers. Second, outside work: a chatbot that explains a lease, a diagnosis or a bug gives people who can't afford a lawyer, a doctor's time or a programmer a kind of help they didn't have before.",
 "This shows that the benefits aren't limited to shareholders. It doesn't show that these gains add up to a fair share, or that they show up in wages: a productivity gain for a support agent can go to the employer. The study covers one kind of job, and the chatbot point is an argument rather than a measurement.",
]
open(fc,'w').write(json.dumps(tc,indent=1,ensure_ascii=False)+'\n')
open(fj,'w').write(json.dumps(tj,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m['body']) for m in (mc,mj)])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: dropped "design concerns", described the Bloomberg
# Government report by its own framing (more rules coming), "age limits", "workers" not "agents", j2a1's why narrowed
# to one study plus an argument. Not done (in leads): checking j2a1's strong rating against that narrower why.
