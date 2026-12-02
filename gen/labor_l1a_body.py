# Applied 2026-12-02: body for labor l1a. Search excerpts plus one fetched page (AllAfrica). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['ap_sama_layoffs']={'title':'AP via WTOP: Former Meta contractor Sama to lay off more than 1,000 workers in Kenya (Apr 2026)','url':'https://wtop.com/social-media/2026/04/former-meta-contractor-sama-to-lay-off-more-than-1000-workers-in-kenya/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/labor.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['l1a']
n['body']=[
"This reply answers the point that these jobs pay well by local standards. It says pay isn't the main issue: the harm comes from the material workers must look at, thin mental-health support, sudden job losses and pushback when they organize.",
"The workers' own accounts center on that. In TIME's 2023 investigation, four Sama workers who labeled violent and sexual text for OpenAI said the work left them mentally scarred; Sama said it offered individual and group therapy with licensed therapists. A leader of Kenya's Data Labelers Association has described spending eight hours a day annotating pornography for an AI company. In April 2026, AP reported that Sama would lay off more than 1,000 workers in Kenya after Meta ended its contract, and that month a Kenyan court ruled in favor of 187 former Facebook moderators who say they were exposed to traumatic material and unfairly dismissed; Meta says Sama handled their employment.",
"Kenya has no legal framework specific to annotation work, and the association is pushing for a code of conduct that includes psychological support for workers exposed to harmful content.",
"The reply shows the strongest complaints are about protection, not wages. It doesn't show that better protection is out of reach within current pay, or how common the worst conditions are.",
]
n['src']=n['src']+['time_sama','ap_sama_layoffs','allafrica_meta26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']), n['src'])
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 2-7 applied; 1 softened ('abrupt job losses'), keeping the reply's own reviewed claim about pushback on organizing.
