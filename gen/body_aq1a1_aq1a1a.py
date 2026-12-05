# Applied 2026-12-05 (hour run): bodies for agents aq1a1 and aq1a1a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/agents.json')); m={x['id']:x for x in t['nodes']}
p=m['aq1a1']; q=m['aq1a1a']
for n in (p,q): assert not n.get('body')
assert q['t']=='The fixes are optional, and often skipped'; q['t']='The fixes are optional, and some companies skip them'
p['body']=[
 "This reply answers the point that access is where an agent's damage happens, as when a Replit coding agent deleted a production database in July 2025. It says much of that risk can be reduced with permissions and separation.",
 "Its first point is about the Replit case itself: at the time, one database served both testing and production, and Replit's CEO pledged to separate them. Its second is a survey. In an October 2026 VentureBeat survey, 60% of the 53 enterprises that give each agent its own identity said a named owner could cut off its access within minutes, against 33% of the 36 where agents share credentials. The 102 respondents chose to take part, the groups were small, and the report says it did not test whether separate identities cause faster cut-offs.",
 "This shows that some of the damage in the Replit case came from a setup that can be changed. It doesn't show how much risk such safeguards remove, or how widely they are used, which the reply below takes up.",
]
q['body']=[
 "This reply answers the point that agent risks can be reduced with permissions and separate identities. It says those fixes help only where companies adopt them, and adoption is uneven.",
 "In the same October 2026 VentureBeat survey, 39% of enterprises said some or most of their agents share credentials. A separate survey of 750 executives and technical leaders, sponsored by the vendor Gravitee, was published in April 2026 without a described method. It found stated confidence in seeing what agents do rising from 82.6% to 91.8% between December 2025 and April 2026. Monitoring coverage rose from about 47% to about 52%. In that survey, 85% of organizations had no formal structure for answering for agent behavior. The October respondents chose to take part, and the other survey's figures are self-reported.",
 "This shows a gap between how confident companies say they are in seeing what their agents do and how much they actually monitor. It doesn't show how often that gap leads to harm. On this view, when good practice is optional, customers of careless companies carry the risk.",
]
open('data/threads/agents.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (p,q)])
# Reviewer fixes applied: 1-8 including the retitle. The reviewer's base check on the sponsored survey (percentages not exact shares of 750) is left as is: the body already says no method was described.
