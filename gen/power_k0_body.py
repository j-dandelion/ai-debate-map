# Applied 2026-12-02: opening body for power k0 (2026 capex and market concentration, with counterpoints).
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['statista_capex_q2']={'title':'Statista: Capital expenditure of Meta, Alphabet, Amazon and Microsoft (after Q2 2026 earnings)','url':'https://www.statista.com/chart/35046/'}
S['jefferies_share']={'title':'Tribune India: Investor concerns over AI capex returns may grow as Big Tech market leadership weakens, Jefferies (2026)','url':'https://www.tribuneindia.com/news/business/investor-concerns-over-ai-capex-returns-may-grow-as-big-tech-market-leadership-weakens-jefferies/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/power.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['k0']
n['body']=[
"This opening argues that AI concentrates power in a few companies. Building the most capable systems takes so much money, computing power and data that only a handful of firms can do it, and the rest of the economy comes to depend on them.",
"Spending in 2026 shows the scale. After their mid-year earnings, Microsoft, Alphabet, Amazon and Meta were expected to spend about $760 billion on capital investment in 2026, mostly on AI, up from $413 billion in 2025, Statista reported; part of the rise reflects higher chip prices. In February, Axios reported that the eight largest US companies, all tech firms with AI ambitions, made up nearly half of the S&P 500 stock index, and cited JPMorgan's estimate that AI stocks produced about 70% of the index's gains in 2025.",
"Markets have shifted somewhat since. Jefferies estimated that the four biggest cloud companies and Nvidia fell from a record 27.4% of the S&P 500's value in November 2025 to 24.7% in 2026.",
"The opening shows money and market value piling up in a few firms. It doesn't show that this turns into power over people's lives, which the replies below argue about.",
]
n['src']=['conc','statista_capex_q2','jefferies_share']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1, 2 (dropped 'US'), 3, 6 applied; 4 resolved by updating the summary to the newer $760 billion figure; 5 kept (the opening's own argument, framed as such).
