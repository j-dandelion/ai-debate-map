# Applied 2026-12-04 (hour run): body for south gs0, the opening, which had none. Source read via fetch:
# TechRepublic (Aminu Abdullahi, Jun 23 2025) on the Oxford study. Do not re-run.
import json
f='data/threads/south.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['gs0']
assert not m.get('body')
m['body']=[
 "This opening argues that AI's costs and benefits are split unevenly between rich and poor countries. Poorer countries supply cheap labeling work and data, while the computing power, the profits and the decisions about how AI is built stay in a few rich ones.",
 "Its main evidence is about computing power. A 2025 study by Oxford researchers, reported by TechRepublic, found that only 32 countries, mostly in the Northern Hemisphere, host the specialized data centers used for AI, and that more than 150 have none. US and Chinese companies run over 90% of them. Africa and South America are nearly absent from the map, and start-ups and researchers there have to rent computing power overseas. Vili Lehdonvirta, an Oxford researcher involved in the study, compared the influence of countries that produce computing power to that of oil producers.",
 "This shows that the hardware behind AI is highly concentrated. It doesn't show that people in poorer countries gain nothing from AI, and the figures date from 2025, when projects in India, Brazil and Africa were already under way. The replies argue that AI tools reach anyone with a phone, and that countries can rent computing power rather than build it.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: reworded a sentence that followed the source,
# "face a real obstacle" not "have to rent", Lehdonvirta's hedge and the NYT attribution kept, the 2025 projects
# described as subsidy, pledge and plan. Declined: dropping labeling work and data from the opening line, which
# restates the opening's own summary (the labor debate sources that part).
