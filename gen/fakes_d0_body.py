# Applied 2026-12-02: opening body for fakes d0 (Surfshark's Nov 2026 update). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['surfshark_nov26']={'title':'Surfshark: Deepfakes cost billions as incidents hit 114 countries (Nov 10, 2026; VPN company compiling public incident databases)','url':'https://surfshark.com/research/chart/deepfake-fraud-countries'}
S['surfshark_nov26_origins']={'title':'Surfshark: Deepfake fraud origins (Nov 2026)','url':'https://surfshark.com/research/chart/deepfake-fraud-origins'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/fakes.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['d0']
n['body']=[
"This opening argues that AI floods the world with fakes: scams using cloned faces and voices, fabricated news, and sexual images of real people made without their consent. Making convincing fakes used to take skill and time; now it takes a few minutes.",
"The best running count comes from Surfshark, a VPN company that compiles publicly reported cases from the AI Incident Database, Resemble AI's deepfake tracker and the OECD's incident monitor. Its November 2026 update counted 2,430 deepfake incidents from January 2020 to September 2026, in 114 countries, with nearly 90% of them from 2024 onward. The first three quarters of 2026 had 809 incidents, 24% more than the same period of 2025. Fraud made up 768 of the incidents, with about $3.91 billion in recorded losses since 2020, $972 million of it in 2026 so far.",
"These counts only include cases that were reported publicly, and losses only where a figure was given, so they likely understate the problem; they also depend on how the trackers find and classify cases.",
"The opening shows fakes are spreading fast and costing real money. It doesn't show which harms matter most, which the replies below argue about, starting with elections.",
]
n['src']=['deepfake','surfshark_nov26','surfshark_nov26_origins']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1, 2, 4, 5 applied; 3 kept as the opening's own point, reworded.
