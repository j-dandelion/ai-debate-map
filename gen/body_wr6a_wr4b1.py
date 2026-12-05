# Applied 2026-12-05 (hour run): bodies for wealth wr6a and wr4b1, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/wealth.json')); m={x['id']:x for x in t['nodes']}
a=m['wr6a']; b=m['wr4b1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that, instead of taxing AI afterward, people could be given ownership, as with the US Trump Accounts, which give eligible children born from 2025 through 2028 a one-time $1,000 government deposit if a parent elects it.",
 "It says $1,000 isn't a stake that can replace a wage. The growth figures it cites are White House projections, reported by GOBankingRates: a $1,000 deposit might reach about $2,577 to $21,229 by age 18, assuming steady returns and no other deposits or withdrawals. That is useful savings for a young adult, but it is nowhere near an income.",
 "This shows that the accounts, at their current size, are a savings nudge rather than a share of AI's gains. It doesn't show that ownership is the wrong approach; how large such stakes could become, and who would pay for them, is the open question.",
]
b['body']=[
 "This reply answers the point that taxing AI is harder than it sounds. Nobody agrees on what counts as one robot or one token, and replacing workers can shrink payroll taxes faster than AI profits refill them.",
 "It says the definition problem can be sidestepped. Some economists, including authors at Brookings, as Thomson Reuters reported in 2026, suggest changing how capital is taxed in general, such as corporate profits and capital gains, instead of trying to define 'AI' in the tax code. A broad tax on capital would reach AI's gains without needing to say which machines or software count as AI.",
 "This shows a way around the definition problem. It doesn't show that such a tax is politically possible, and it doesn't answer the objection from free-market critics that taxes aimed at AI's gains would slow the gains they are meant to share.",
]
open('data/threads/wealth.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: the parent's election condition kept; the free-market objection stated as the
# critics make it; a long opener split.
# Declined: retitling wr6 (its title states the general proposal, and the accounts are its example). The reviewer's
# notes on wr4b (two points in one move, payroll and corporate figures without a year) go to leads.
