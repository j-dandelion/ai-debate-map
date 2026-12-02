# Applied Dec 2, 2026 (ethical depth: et0, et1a). Do not re-run.
import json
f='data/threads/ethical.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['et0']['body']=[
 "This question moves the debate from whether to use AI to what would make a particular product acceptable. Many objections on the map are about how products are built and run, not about AI as such, so they can be read as conditions a product could meet or fail.",
 "The conditions fall into two groups. One is about where the training data came from: whether creators consented, whether they were paid, and whether pirated copies were used. The other is about how a product behaves and who answers for it: labeling what is machine-made, what happens to users' data, outside safety testing, protecting children, and liability when foreseeable harm happens.",
 "The replies test the checklist from two directions. One asks whether strict conditions would hand the field to the few companies that can afford them. The other says many of the items are becoming legal requirements, which turns a question about one product into a question about rules for all of them. For people who object to AI on grounds no product change could meet, the map's debate on never using AI is the place to look.",
]
D['et0']['checked']='2026-12'
a=D['et1a']
a['body']=[
 "The reply warns that a strict consent-and-payment rule could backfire. If every work used in training had to be licensed, only companies with large budgets and legal teams could comply, and smaller labs, universities and open-model projects could be pushed out, leaving the field to the firms the rule was meant to restrain.",
 "Deal prices show the scale. OpenAI's five-year deal with News Corp was reported at more than $250 million, Google pays Reddit about $60 million a year, and Amazon pays The New York Times $20 million to $25 million a year. The economist Christian Peukert of the University of Lausanne argues that such deals carry fixed costs and near-exclusivity that favor large firms and concentrate both the AI market and the content market.",
 "Peukert's own answer is a blanket license with a regulated fee, collected for rightsholders and paid more heavily by larger firms. On that view the problem is how consent and payment are arranged, not paying at all.",
 "The move claims that licensing everything would raise the cost of entry. It doesn't show that smaller developers couldn't train useful models on openly licensed data, which the stolen-work debate says researchers have done.",
]
a['src']=['qz_licensing','peukert_promarket']
a['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['qz_licensing']={'title':'Quartz: The new economics of AI training data (licensing deal values)','url':'https://qz.com/ai-training-data-pricing-licensing-deals-market-052126'}
S['peukert_promarket']={'title':'ProMarket (Christian Peukert): Content licensing agreements will concentrate markets without standardized access (Nov 2025)','url':'https://www.promarket.org/2025/11/20/content-licensing-agreements-will-concentrate-markets-without-standardized-access/'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026):
# et0 p1 split objections fairly; et0 p3 "baseline" wording from et2a; et1a x drops "only";
# et1a p2 dated deal reports and reworded Peukert; et1a p3 statutory/collective license stated fairly;
# et1a p4 names the copy debate and its 7B result.
