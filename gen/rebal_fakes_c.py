# Applied 2026-12-04 (rebalance run): third reply under fakes d1 ("the election fear hasn't materialized"),
# critic side: d1c, the liar's dividend (politicians gain by calling real scandals fake). Added to keep the
# last-word balance after this run's defender replies. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['schiff_liars25']={'title':'Schiff, Schiff and Bueno: The liar\'s dividend, can politicians claim misinformation to evade accountability? (American Political Science Review 119(1), 2025)','url':'https://www.cambridge.org/core/journals/american-political-science-review/article/liars-dividend-can-politicians-claim-misinformation-to-evade-accountability/687FEE54DBD7ED0C96D72B26606AA073'}
S['isps_liars25']={'title':'Yale ISPS: The liar\'s dividend (publication page with abstract)','url':'https://isps.yale.edu/research/publications/isps24-07'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/fakes.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'d1c','w':'c','s':2,
 't':'The bigger risk is real scandals waved away as fake',
 'x':"Counting fakes that changed votes misses the other side of the problem. In five experiments with over 15,000 Americans, politicians who falsely called a real written scandal 'fake news' kept more support than those who stayed silent or apologized. The tactic mostly failed against video evidence.",
 'src':['schiff_liars25','isps_liars25'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that the election fear hasn't materialized, because AI's measurable effect on votes has been small. It says that measure looks only at fakes that fool people, and misses what the existence of fakes lets politicians do with real evidence.",
 "Its evidence is a study by Kaylyn Jackson Schiff, Daniel Schiff and Natália Bueno, published in the American Political Science Review in 2025. In five pre-registered survey experiments run in 2021 and 2022, more than 15,000 US adults read or watched a report of a politician's scandal, followed by different responses. When the politician falsely claimed the story was fake news or a deepfake, support rose compared with no claim, by roughly a fifth of a standard deviation for text reports, and the claims beat both silence and an apology. It worked across partisan groups. Against video evidence, the claims were largely ineffective, and they did not lower general trust in the media.",
 "This shows a route by which fakes can matter for elections without anyone believing a fake. It doesn't show the effect in a real campaign, and the failure against video suggests clear footage still holds up, at least for now."],
 'cx':'Whether the main election harm of fakes is being believed, or giving cover to deny what is true.',
 'tk':'The experiments show denial pays against written reports, not against video. How much that matters depends on how much political evidence comes as text.',
 'kind':'facts','n':[]}
by['d1']['n'].append('d1c')
i=[x['id'] for x in N].index('d1b1'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 5 (title no longer claims "bigger
# risk"; "written report of a scandal", not "real"; plain wording for pre-registration and effect size; no
# forecast about video). Also: the comparison is with silence or apology, as the abstract states.
