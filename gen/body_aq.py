# Applied 2026-12-04 (hour run): bodies for agents aq1 and aq2, first replies that had none. Built only from
# facts already in their summaries and sources (Gravitee vendor survey via TechCrunch sponsored content, METR,
# CTV on Air Canada). Do not re-run.
import json
f='data/threads/agents.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('aq1','aq2'): assert not m[k].get('body')
m['aq1']['body']=[
 "This reply answers the question of whether AI agents should be allowed to act on their own. It says yes, because acting is what makes them useful: a tool that only suggests still leaves a person doing every step, while an agent can finish the task.",
 "It points to two trends. First, adoption: a survey of 750 executives and technical leaders in April 2026, sponsored by a company that sells software for managing agents, reported that the number of agents in organizations had roughly doubled in four months. The results are self-reported, and the published article gives no sampling method or question wording. Second, capability: METR, an AI evaluation group, found in March 2025 that the length of software tasks agents could complete at 50% reliability, measured by how long the tasks take humans, had doubled about every seven months since 2019. METR's page now says this reflects the data at the time and points to a newer task suite.",
 "This shows agents are being deployed and can take on harder tasks. It doesn't show they deliver value, or that they can be left alone: 50% reliability means failing half the time, and task length isn't how long an agent works unattended. The next reply describes what happened when an agent with real access got it wrong.",
]
m['aq2']['body']=[
 "This reply answers the question of whether AI agents should be allowed to act on their own. It says the problem is accountability: an agent involves a developer, a company deploying it and a user, and when it does harm it isn't clear which of them answers for it.",
 "It gives two pieces of evidence. In 2024 Air Canada argued before a British Columbia tribunal that its chatbot was a separate legal entity responsible for its own actions. The tribunal called this a remarkable submission and rejected it. And in a survey of 750 executives and technical leaders in April 2026, sponsored by a vendor of agent-management software, only 7.2% of organizations said they could name an individual responsible when an agent acts. That figure is self-reported, and the survey's method isn't described.",
 "This shows that companies have tried to deflect responsibility and that many haven't assigned it internally. It doesn't show the law leaves a gap: the Air Canada argument failed, and the next reply argues that existing law already puts responsibility on whoever deploys the agent. The tribunal case was about a chatbot giving wrong information, not an agent taking actions.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('aq1','aq2')])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: dropped an unsourced METR descriptor,
# "suggests" for "shows" on self-reported survey data, narrowed aq2's conclusion to one company and the survey.
