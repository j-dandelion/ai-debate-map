# Applied 2026-12-05 (hour run): opening bodies for dctown dc0 and disclose ds0, from search excerpts of the
# primary pages (Change Research Apr 2026 poll; NBC on Data Center Watch Q1 2026; Schilke & Reimann 2025 in OBHDP;
# Oxford University Press researcher survey, Sep 2026). Do not re-run.
import json
S=json.load(open('data/sources.json'))
new={
 'changeres_dc26':{"title":"Change Research: Opposition to data centers has grown sharply since 2025 (Apr 2026)","url":"https://changeresearch.com/research/2026/2026-04-23-opposition-to-data-centers-has-grown-sharply-since-2025"},
 'nbc_dcwatch_q1':{"title":"NBC News: Data center opposition is sharply rising in 2026, study finds","url":"https://www.nbcnews.com/tech/tech-news/data-center-opposition-sharply-rising-2026-study-finds-rcna349728"},
 'schilke_disclosure':{"title":"Schilke & Reimann: The transparency dilemma: How AI disclosure erodes trust (2025)","url":"https://www.sciencedirect.com/science/article/pii/S0749597825000172"},
 'oup_disclosure26':{"title":"Oxford University Press: Supporting researchers to disclose AI use with confidence (Sep 2026)","url":"https://corp.oup.com/news/supporting-researchers-to-disclose-ai-use-with-confidence/"},
}
for k,v in new.items():
    assert k not in S and all(v['url']!=x['url'] for x in S.values()); S[k]=v
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/dctown.json'); t2,m2=load('data/threads/disclose.json')
d=m1['dc0']; s=m2['ds0']
for n in (d,s): assert not n.get('body')
d['src']=['changeres_dc26','nbc_dcwatch_q1']
d['body']=[
 "This opening asks whether a town should say yes when a company proposes a data center. The trade-off is tax revenue and some jobs against land, electricity, water and any tax breaks the project gets.",
 "Opinion has turned against them quickly. In Change Research polls of US registered voters, support for building a data center in the voter's own area fell from 51% in March 2025 to about 25% in April 2026, and opposition rose from 26% to about 65%. Local fights are also blocking or delaying projects: Data Center Watch, a project of the AI intelligence firm 10a Labs, counted at least 75 projects worth about $130 billion blocked or delayed by local opposition in the first three months of 2026, the most in any quarter it has tracked. Its count includes delays as well as cancellations.",
 "This shows that many residents now oppose data centers near them, and that their opposition has, in some cases, changed outcomes. It doesn't show whether a given town gains or loses by approving one, which is what the replies below argue over.",
]
s['src']=['schilke_disclosure','oup_disclosure26']
s['body']=[
 "This opening asks whether people should say when they've used AI for something they write or make. Disclosure seems plainly honest, but saying so has a cost.",
 "A 2025 paper by Oliver Schilke and Martin Reimann reported 13 experiments in which people who disclosed AI use were trusted less than people who didn't. The drop held however the disclosure was worded and whether it was voluntary or required, but people trusted the user even less when someone else exposed the AI use. The cost also shows up in attitudes: in an Oxford University Press survey of more than 2,600 researchers, 44% worried that disclosing AI use would hurt how others saw their work, and 74% were unclear what they were supposed to disclose.",
 "This shows that disclosure carries a real social cost, and that hiding AI use risks a bigger one if it comes out. It doesn't settle what should be disclosed, which is where the replies below divide.",
]
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
open('data/threads/dctown.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/disclose.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (d,s)])
# Reviewer fixes applied: 1-5 (tax-breaks gloss, 'stopping' -> blocking or delaying, firm wording, 'often' outcomes, 'shapes behavior'). Declined the optional rewording of the project count.
