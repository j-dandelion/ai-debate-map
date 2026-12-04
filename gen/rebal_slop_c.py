# Applied 2026-12-04 (rebalance run): critic reply under slop sp2a2a ("on trending searches, most AI claims were
# backed by their cited pages"): sp2a2a1, a claim backed by its source can still mislead. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['tc_aio_health26']={'title':'TechCrunch: Google removes AI Overviews for certain medical queries (Jan 11, 2026; reporting a Guardian investigation)','url':'https://techcrunch.com/2026/01/11/google-removes-ai-overviews-for-certain-medical-queries'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slop.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'sp2a2a1','w':'c','s':2,
 't':'A claim backed by its source can still mislead',
 'x':"Support from a cited page doesn't catch missing context. In January 2026 Google pulled AI summaries for liver blood test ranges after a Guardian investigation found they ignored age, sex and ethnicity. Google said much of the information was supported by high-quality websites.",
 'src':['tc_aio_health26'],'checked':'2026-12',
 'body':[
 "This reply answers the finding that about 89% of claims in Google's AI summaries on trending searches were backed by the pages they cited. It says that measure checks whether each sentence matches a source, not whether the answer as a whole is safe to act on. A summary can pass the first test and still leave a reader with the wrong idea.",
 "Its example comes from an investigation by The Guardian, reported by TechCrunch in January 2026. Asked for the normal range of liver blood tests, AI Overviews gave figures that did not account for nationality, sex, ethnicity or age, so some people could wrongly take their results as healthy. Google removed the summaries for those searches. A Google spokesperson said its clinicians had reviewed the flagged searches and found that in many cases the information was not inaccurate and was supported by high-quality websites. The British Liver Trust welcomed the removal but said the wider issue was AI summaries for health in general, and close variants of the searches could still produce summaries, according to The Guardian.",
 "This shows a case where source support and safe answers came apart, in a field where mistakes are costly. It is one investigation of a few searches, not a measure of how often this happens, and Google fixed these searches once they were flagged. It doesn't show that most summaries mislead."],
 'cx':by['sp2a2a'].get('cx'),
 'tk':"Claim-level support is a useful check but not a complete one. How often missing context changes what readers do has not been measured.",
 'kind':'facts','n':[]}
by['sp2a2a']['n'].append('sp2a2a1')
for k in ('cx','tk','kind'): by['sp2a2a'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('sp2a2a'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 7 of 8 (TechCrunch's own check added;
# "removed" for "fixed"; "claim" for "sentence"; Google's statement paraphrased and kept attributed; two searches;
# tk scoped to the sources). Declined: the new crux, since end points in this branch keep the thread's crux.
