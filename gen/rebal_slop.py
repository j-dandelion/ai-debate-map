# Applied 2026-12-04 (rebalance run): defender reply under slop sp2a2 ("a fast answer is only better if it holds
# up"): sp2a2a, a larger 2026 audit of real trending searches found most claims backed by more credible sources
# than the ordinary results. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['xu_aio26']={'title':'Xu, Iqbal and Montgomery (Washington University in St. Louis): Measuring Google AI Overviews: activation, source quality, claim fidelity, and publisher impact (arXiv 2605.14021, May 2026)','url':'https://arxiv.org/abs/2605.14021'}
S['washu_aio26']={'title':'Washington University in St. Louis: WashU research finds gaps in Google AI Overview citations, claims (Sept 2026)','url':'https://source.washu.edu/2026/09/washu-research-finds-gaps-in-google-ai-overview-citations-claims/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slop.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'sp2a2a','w':'d','s':2,
 't':'On everyday searches, most claims held up, with better sources',
 'x':"A test built from tricky trivia questions isn't what most people search for. A 2026 study of 55,000 trending Google searches found about 89% of the claims in AI summaries backed by the pages they cited, and the cited sites were more credible on average than the ordinary first-page results beside them.",
 'src':['xu_aio26','washu_aio26'],'checked':'2026-12',
 'body':[
 "This reply answers the point that a fast answer is only better if it holds up, based on a test for the New York Times in which, among Google's correct AI answers to hard factual questions, more than half were not fully backed by the pages they linked. It says a test built from tricky quiz questions overstates the problem for ordinary searches.",
 "Researchers at Washington University in St. Louis ran 55,393 trending searches over 40 days in March and April 2026 and broke the resulting AI Overviews into 98,020 individual claims. About 89% were clearly or broadly supported by the pages the overview cited. About 4% conflicted with them, and about 7% weren't addressed by them. The cited sites scored as more credible on average than the ordinary first-page results, relied much less on user-generated content, and about 30% of them didn't appear in the first page of results at all.",
 "This shows the summaries mostly rest on sources that back them for common searches. It doesn't settle the parent's point: only about 42% of overviews were fully grounded, so a reader who never clicks will still meet unsupported claims, and the authors frame their results as a warning, noting that good sources alone don't guarantee faithful summaries."],
 'cx':'Whether AI summaries become accurate and checkable enough that skipping the source costs readers little.',
 'tk':'Claim by claim, most summaries are backed; overview by overview, most contain something that isn\'t. Which unit matters depends on how readers use them.',
 'kind':'facts','n':[]}
by['sp2a2']['n'].append('sp2a2a')
for k in ('cx','tk','kind'): by['sp2a2'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('sp2a2'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 9 of 10 (title says trending searches
# and drops "better sources"; source wording "clearly or broadly supported"; Feb 2026 date; claim-level scope of
# "overstates"; AI Overviews explained; the 42% figure with the authors' caveat; take reworded). Fix 2 adjusted:
# no source shows Google made the "not what people search for" argument, so the summary just names the Times
# test's trivia questions. Parent sp2a2 is rated solid (2), so no rating change.
