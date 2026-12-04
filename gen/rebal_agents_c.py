# Applied 2026-12-04 (rebalance run): second reply under agents aq1 ("delegating is the point of an agent"),
# critic side: aq1b, three in four large companies in a 2026 vendor survey had pulled a live customer-facing
# agent. Forks a straight line and keeps the last-word balance. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['cxdive_sinch26']={'title':'CX Dive: Why three-quarters of enterprises have rolled back AI agents (May 2026; on Sinch\'s vendor survey)','url':'https://www.customerexperiencedive.com/news/why-three-quarters-of-enterprises-have-rolled-back-ai-agents/'}
S['uctoday_sinch26']={'title':'UC Today: New Sinch data reveals 74% of enterprises have rolled back AI agents (May 2026)','url':'https://www.uctoday.com/productivity-automation/new-sinch-data-reveals-74-of-enterprises-have-rolled-back-ai-agents/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/agents.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'aq1b','w':'c','s':1,
 't':'Most big companies have already pulled an agent back',
 'x':"Deploying agents fast isn't the same as keeping them. In a May 2026 vendor survey of over 2,500 senior decision-makers at large companies in 10 countries, about three in four said they had rolled back or shut down a live customer-facing AI agent, most often over governance failures such as exposed customer data.",
 'src':['cxdive_sinch26','uctoday_sinch26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that delegating is the point of an agent, backed by a survey showing companies rapidly adding agents. It says the same kind of survey also shows how often companies take agents back out once they act on real customers.",
 "Sinch, a cloud communications company, surveyed 2,527 senior decision-makers at large companies across 10 countries, including the US, UK, India and Brazil, and released the results in May 2026. About 62% had AI agents live in customer communications, and 74% said they had rolled back or shut down a live customer-facing agent after deploying it. According to CX Dive, most rollbacks were put down to governance failures: nearly a third named exposed customer data as the main cause, 22% named made-up answers or risk to the brand, and 16% said they couldn't work out what had gone wrong.",
 "This shows that letting agents act creates problems companies often can't live with yet. It is weak evidence: the survey is a vendor's, the articles give no method or question wording, and 'rolled back' isn't defined. Sinch and a Gartner analyst read the rollbacks as a sign of careful monitoring, not failure, and nearly nine in ten respondents expect agents to be live within a year."],
 'cx':'Whether agents that act will become reliable enough to keep, or stay a tool that needs a person checking each step.',
 'tk':'Companies are both adopting and pulling back agents at high rates. That fits a technology being tested in public; it doesn\'t yet say which way it settles.',
 'kind':'prediction','n':[]}
by['aq1']['n'].append('aq1b')
last=by['aq1']['n'][0]
ids=[x['id'] for x in N]
# insert after the last node of the aq1a branch
j=max(k for k,x in enumerate(ids) if x.startswith('aq1a')); N.insert(j+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 7 (title names the vendor survey;
# answers the adoption evidence, not the core claim; plain wording for governance; "suggests"; Sinch's and
# Gartner's readings attributed separately; UC Today's note on Sinch's interest; paragraph ends on the limits).
