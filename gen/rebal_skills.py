# Applied 2026-12-04 (rebalance run): defender reply under skills s1b ("GPS use went with a weaker skill"):
# s1b1, larger later studies find the link narrower and a mobility benefit for weak navigators. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['plos_gps25']={'title':'Morrissey et al.: GPS navigation assistance is associated with driving mobility in older drivers (PLOS Digital Health, Apr 2025)','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC11967921/'}
S['topete_gps24']={'title':'Topete et al.: How is GPS used? Understanding navigation system use and its relation to spatial ability (Cognitive Research: Principles and Implications, Mar 2024)','url':'https://link.springer.com/10.1186/s41235-024-00545-x'}
S['cosit_gps26']={'title':'Ying, Hilton and Fabrikant: Habitual use of navigation systems impairs spatial learning depending on navigation strategy (COSIT 2026)','url':'https://drops.dagstuhl.de/storage/00lipics/lipics-vol393-cosit2026/LIPIcs.COSIT.2026.22/LIPIcs.COSIT.2026.22.pdf'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/skills.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'s1b1','w':'d','s':2,
 't':'The GPS effect is narrower than it looks, and GPS keeps some people moving',
 'x':"Later studies paint a narrower picture. Among 895 older drivers, heavier GPS use went with a weaker sense of direction but not worse scores on objective tests, and with more driving, including among poor navigators. A 2026 walking study found the link to weaker learning only for people who navigate by maps.",
 'src':['plos_gps25','topete_gps24','cosit_gps26'],'checked':'2026-12',
 'body':[
 "This reply answers the point that GPS use went with a weaker skill, based on a 2020 Montreal study of 50 drivers, 13 of them retested. It accepts that a link exists, and says larger and later studies show it is narrower, partly self-reported, and comes with a real gain for the people who need help most.",
 "A 2025 study in PLOS Digital Health followed 895 drivers with an average age of 71. Those who used GPS more rated their own orientation ability lower, but did no worse on objective cognitive tests, and they drove more: about 6,900 miles a year against about 5,500 for non-users. Among people with poor wayfinding ability, GPS users also drove more. A 2024 study of 249 participants found that people who depended more on GPS did score worse on an objective navigation test, but most described using it to add to their knowledge of a place, not replace it, and used it less where they knew their way. A small 2026 outdoor study of 45 people found the link between habitual use and weaker route and layout learning only among those who navigate by map, not those who navigate by scenes.",
 "This shows the effect depends on the person and the measure. It doesn't overturn the parent: these are correlations, and the 2024 study's objective result points the same way as the 2020 one."],
 'cx':'Whether a skill lost to a tool is a real loss, or a fair trade for attention spent elsewhere.',
 'tk':'Both studies find some link; the newer ones show it is uneven and that GPS also keeps weak navigators on the road. Whether that trade is worth it is a judgment, not a finding.',
 'kind':'values','n':[]}
by['s1b']['n'].append('s1b1')
for k in ('cx','tk','kind'): by['s1b'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('s1b'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 10 (associations not causes in
# title, body and take; "mixed"; "more GPS use"; "two of them larger"; mileage given as the source gives it, no
# unit; two 2024 studies, "often"; the 2026 study's single-item measure and null results; "the 2020 finding";
# "navigation skills" for "wayfinding").
