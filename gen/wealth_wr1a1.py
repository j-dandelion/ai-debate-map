# Applied Dec 1, 2026 (wealth: wr1a1 source check and body; retirement-plan caveat on the 87% figure). Do not re-run.
import json
f='data/threads/wealth.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
w=D['wr1']
a="The richest 10% of households own about 87% of stocks,"
assert a in w['x']; w['x']=w['x'].replace(a,"The richest 10% of households own about 87% of stocks held outside workplace retirement plans,")
a="Federal Reserve data show the top 10% of households hold about 87% of stocks."
assert a in w['body'][1]; w['body'][1]=w['body'][1].replace(a,"Federal Reserve data show the top 10% of households hold about 87% of stocks and stock funds, a measure that leaves out workplace retirement plans such as 401(k)s.")
m=D['wr1a1']
m['x']="Ownership is broad but shallow. The bottom half of households hold under 1% of the stocks the Federal Reserve counts outside workplace retirement plans, and about 5% of the money in plans like 401(k)s. Just 28% of people in households earning under $50,000 own any stock. A rally lifts most accounts and still widens the gap."
m['body']=[
 "The reply grants that most Americans own some stock and says the question is how much. A rally that adds a few hundred dollars to a small retirement account and millions to a large portfolio raises both, and still widens the gap between them.",
 "Federal Reserve data for mid-2026 split households by wealth. The bottom half hold 0.6% of the stocks and stock funds the Fed counts outside workplace retirement plans, the next 40% hold about 11%, and the top 10% hold about 87%. Workplace plans such as 401(k)s are counted separately, and they are where many ordinary savers hold their stocks; even there, the bottom half hold about 5% of the money.",
 "Gallup's survey, the source of the 62% ownership figure, shows the same split by income: 87% of people in households earning $100,000 or more own stock, against 28% of those earning under $50,000.",
 "The move claims that gains from rising stock prices go mostly to people who already hold the most. It doesn't measure how much of any rally comes from AI.",
]
m['src']=['fred_b50_eq','fred_b50_dc','fed_dfa_mid','fed_top10','gallup_stock']
m['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['fred_b50_eq']={'title':'Federal Reserve DFA via FRED: Share of corporate equities and mutual fund shares held by the bottom 50%','url':'https://fred.stlouisfed.org/series/WFRBSB50203'}
S['fred_b50_dc']={'title':'Federal Reserve DFA via FRED: Share of defined contribution pension entitlements held by the bottom 50%','url':'https://fred.stlouisfed.org/series/WFRBSDCPB50'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message).
