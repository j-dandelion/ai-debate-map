# Applied 2026-12-04 (hour run): body and first sources for smallbiz sb0, the opening, which had neither. Sources
# read via fetch: Carta's Solo Founders Report 2025 (Walker and Shad, Dec 9 2025) and Founder Ownership Report 2026.
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['carta_solo25']={"title":"Carta: Solo Founders Report 2025 (Dec 2025; Carta platform data)","url":"https://carta.com/data/solo-founders-report"}
S['carta_owner26']={"title":"Carta: Founder Ownership Report 2026 (Carta platform data)","url":"https://carta.com/data/founder-ownership-2026/"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/smallbiz.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['sb0']
assert not m.get('body') and not m.get('src')
m['src']=['carta_solo25','carta_owner26']
m['body']=[
 "This opening argues that AI lowers the cost of starting a business. One person can now handle design, copywriting, coding and bookkeeping that used to take a team, so people with an idea but little money or staff can get started.",
 "One sign is the rise of solo founders among startups. Carta, which runs equity-management software for startups, reported in December 2025 that the share of new US startups on its platform led by a single founder rose from 23.7% in 2019 to 36.3% in the first half of 2025. Its 2026 report puts the 2025 figure at about 36%, up from 31% in 2024. The 2025 report's authors say AI has expanded what one person can do in a limited time, and one of them credits technology for lowering the cost of creating a company.",
 "This shows that more founders are starting companies alone. It doesn't show that AI caused the shift, which the report suggests rather than measures, or that these companies do well: solo-led startups founded in 2024 got 14.7% of the money raised in priced funding rounds that year, against 30% of new startups. Carta's data covers startups using its software, not small businesses in general. The replies argue that what anyone can do is worth less, and that the gains go to the platforms.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: the opening's capability claim framed as its
# claim, the 2024 figures' disagreement shown, two close paraphrases reworded, the 30% vs 14.7% comparison made clear,
# priced rounds explained, Carta's reports labelled as its own, checked set to 2026-12. Declined for now: retitling
# the opening (it matches the debate name).
