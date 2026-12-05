# Applied 2026-12-05 (hour run): opening body for capture cp0, the last opening without one. From search excerpts of
# Bruegel's policy brief 12/2026 (Jun 2026) and POGO Investigates (Oct 21 2026). Do not re-run.
import json
S=json.load(open('data/sources.json'))
new={
 'bruegel_aiact26':{"title":"Bruegel: The right balance, how to fix EU artificial intelligence regulation (Jun 2026)","url":"https://www.bruegel.org/policy-brief/right-balance-how-fix-european-union-artificial-intelligence-regulation"},
 'pogo_ai_lobby26':{"title":"POGO Investigates: Boom in major AI company spending on lobbyists (Oct 2026)","url":"https://www.pogo.org/investigates/boom-in-major-ai-company-spending-on-lobbyists"},
}
for k,v in new.items():
    assert k not in S and all(v['url']!=x['url'] for x in S.values()); S[k]=v
t=json.load(open('data/threads/capture.json')); m={x['id']:x for x in t['nodes']}
c=m['cp0']; assert not c.get('body')
c['src']=c['src']+['bruegel_aiact26','pogo_ai_lobby26']
c['body']=[
 "This opening argues that AI rules written now would protect the biggest companies. Large firms can pay to comply; startups often can't, and established companies can shape the rules to keep competitors out.",
 "Its first point is cost. A June 2026 brief from Bruegel, a European economic think tank, cites a 2021 estimate that compliance under the EU's AI Act would cost a developer about €14,600 to €29,300 for an average AI system costing €170,000 to build, roughly 9% to 17% of that cost. It adds that total compliance costs across the economy may be low. Because the requirements don't shrink for small developers, the brief says, the Act risks favoring large firms. Its second point is influence. Federal lobbying filings compiled by POGO show Anthropic's spending rising from $1.04 million in 2024 to $8.11 million so far in 2026, Nvidia's from $0.64 million to $6.04 million, and OpenAI's from $2.45 million to $4.77 million. Those totals cover every issue the companies lobby on, and their stances on regulation differ.",
 "This suggests that compliance costs weigh most on small firms, and shows that AI companies' federal lobbying has grown fast, though those totals include issues other than AI. It doesn't show that any rule has actually been written to shut out competitors, which the replies below dispute.",
]
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
open('data/threads/capture.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in c['body']))
# Reviewer fixes applied: 1-3, plus 'incumbents' -> 'established companies'.
