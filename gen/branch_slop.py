# Applied 2026-12-04 (branching run): second reply under slop sp2a ("people get answers faster"), so the branch
# forks: sp2a1 (if the sources wither, answers get worse) and sp2a2 (fast answers are often unbacked). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['sel_aio_acc26']={'title':'Search Engine Land: Google AI Overviews 90% accurate, yet millions of errors remain (Apr 2026; on a New York Times analysis with Oumi)','url':'https://searchengineland.com/google-ai-overviews-accuracy-wrong-answers-analysis-473837'}
S['decoder_aio_acc26']={'title':'The Decoder: Google’s AI Overviews are correct nine out of ten times, study finds (Apr 2026)','url':'https://the-decoder.com/googles-ai-overviews-are-correct-nine-out-of-ten-times-study-finds/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slop.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
sp2a2={'id':'sp2a2','w':'c','s':2,
 't':'A fast answer is only better if it holds up',
 'x':"In tests for the New York Times in early 2026, Google's AI summaries got about 9 in 10 hard factual questions right, and for more than half of the right answers the linked pages didn't fully back them up. Google disputes the test.",
 'src':['sel_aio_acc26','decoder_aio_acc26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that a summary which answers a question in seconds leaves the reader better off, even if a website loses the visit. It says that holds only when the answer is right and can be checked, and that summaries fall short on both often enough to matter at search scale.",
 "Its evidence is a test the AI startup Oumi ran for the New York Times on 4,326 Google searches, using SimpleQA, a set of tricky factual questions. Google's AI summaries were right 85% of the time in October 2025 and 91% in February 2026, after an upgrade to Gemini 3. Checking became harder over the same period: among the right answers, the share whose linked sources did not fully support them rose from 37% to 56%. Facebook and Reddit were among the most-cited sources. A reader who skips the click has less chance to notice the one answer in ten that is wrong.",
 "Google called the study flawed, saying SimpleQA contains errors and doesn't reflect what people search for; the questions were chosen because at least one AI model had failed them, so ordinary searches may fare better. The study also shows accuracy rising quickly. It does not show that readers end up worse off overall, only that 'faster' and 'better' are not the same claim."],
 'cx':'Whether AI summaries become accurate and checkable enough that skipping the source costs readers little.',
 'tk':'Ninety percent on hard questions is impressive and improving. The sourcing gap matters more, because it removes the easy way for a reader to catch the misses.',
 'kind':'facts','n':[]}
by['sp2a']['n'].append('sp2a2')
i=[x['id'] for x in N].index('sp2a1a'); N.insert(i+1,sp2a2)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in sp2a2['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 3 (the hard-questions point
# credited to The Decoder, not Google; the February 2026 round named in the summary; "at search scale" cut).
