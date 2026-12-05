# Applied 2026-12-05 (hour run): opening bodies for career cr0 and responsible rs0, from search excerpts of the
# pages (Stanford AI Economic Indicators, Nov 2026; Vanguard, Nov 16 2026; EU Commission PLD page; A&O Shearman on
# the UKJT statement, Jul 2026; Greenberg Traurig on China's SPC opinions). Do not re-run.
import json
S=json.load(open('data/sources.json'))
new={
 'stanford_aiei_nov26':{"title":"Stanford Digital Economy Lab: The AI Economic Indicators (Nov 2026)","url":"https://digitaleconomy.stanford.edu/app/uploads/2026/11/AIEI_MU_Nov26.pdf"},
 'vanguard_young26':{"title":"Vanguard: What's behind young workers' job struggles (Nov 2026)","url":"https://workplace.vanguard.com/insights-and-research/perspective/whats-behind-young-workers-job-struggles.html"},
 'ec_pld':{"title":"European Commission: Liability for defective products","url":"https://single-market-economy.ec.europa.eu/single-market/goods/free-movement-sectors/liability-defective-products_en"},
 'aos_ukjt26':{"title":"A&O Shearman: AI liability under English law, the UKJT legal statement (Jul 2026)","url":"https://www.aoshearman.com/en/insights/ao-shearman-on-tech/ai-liability-no-regulation-no-caselaw-no-problem-for-english-law-says-the-ukjt"},
 'gt_china_spc26':{"title":"Greenberg Traurig: China Newsletter 2026 Q3, Supreme People's Court opinions on AI disputes","url":"https://www.gtlaw.com/en/insights/2026/12/china-newsletter-q3-2026"},
}
for k,v in new.items():
    assert k not in S and all(v['url']!=x['url'] for x in S.values()); S[k]=v
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/career.json'); t2,m2=load('data/threads/responsible.json')
c=m1['cr0']; r=m2['rs0']
for n in (c,r): assert not n.get('body') and not n.get('src')
c['src']=['stanford_aiei_nov26','vanguard_young26']
c['body']=[
 "This opening asks a practical question: will AI take my job, and is it still worth learning skills such as coding? It matters most to students and people early in their careers.",
 "AI is already part of many jobs. A survey tracked by Stanford's Digital Economy Lab found that 45% of employed US adults used generative AI for their work in May 2026, up from 35% a year earlier. The same lab's payroll data show employment of 22- to 25-year-olds in the most AI-exposed jobs falling nearly 4% from a year earlier, though the lab says the pattern alone doesn't show AI caused it. A November 2026 analysis by Vanguard looks at a narrower group, college graduates aged 22 to 26, and finds their employment in highly exposed jobs only modestly below its benchmark trend, and points to a slow-hiring job market instead.",
 "This shows that AI is widely used at work and that young workers are having a harder time getting started. Researchers disagree on how much of that is caused by AI, which is what the replies below take up.",
]
r['src']=['ec_pld','aos_ukjt26','gt_china_spc26']
r['body']=[
 "This opening asks who is responsible when AI causes harm: the person who used it, the company that built it, the company that deployed it, or nobody.",
 "Places are answering differently. The EU's revised Product Liability Directive covers software, including AI systems, so their makers can be held liable for defects. It applies to products placed on the market after December 8, 2026. In England, a July 2026 statement by the UK Jurisdiction Taskforce, an initiative backed by the Ministry of Justice, concluded that English common law is flexible enough to handle AI harms, and that the UK's product-liability law generally doesn't apply to AI supplied only as software or as a service. In China, opinions issued by the Supreme People's Court on September 7, 2026, which are guidance rather than legislation, keep fault-based liability as the default.",
 "This shows there is no agreed answer yet, even among major legal systems. The replies below argue for the builders and sellers on one side and the users on the other.",
]
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
open('data/threads/career.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/responsible.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (c,r)])
# Reviewer fixes applied: 1-7 (responsibility wording, PLD scope and date, England, Consumer Protection Act scope, SPC opinions not legislation, Vanguard's narrower group, 'nearly 4%'). Declined 8: the 'students and early career' line restates the opening's own summary.
