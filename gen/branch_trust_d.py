# Applied 2026-12-04 (branching run): second reply under trust tr2a ("links can be wrong too"), so the branch
# forks: tr2a1 (reward "I don't know") and tr2a2 (a 2026 audit of same-day news answers found most right, with
# errors traced to finding the wrong source). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['suzgun_news26']={'title':'Suzgun and Zou: Evaluating commercial AI chatbots as news intermediaries (arXiv preprint 2605.22785, May 2026)','url':'https://arxiv.org/abs/2605.22785'}
S['hai_news26']={'title':'Stanford HAI: Reading today’s headlines through AI, a real-time audit of six commercial chatbots (Nov 2026)','url':'https://hai.stanford.edu/news/reading-todays-headlines-through-ai-a-real-time-audit-of-six-commercial-chatbots'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/trust.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
tr2a2={'id':'tr2a2','w':'d','s':2,
 't':'A 2026 news test found most answers right',
 'x':"The 2025 test is a year and a model generation old. In a two-week 2026 audit of six chatbots on questions about that day's BBC news, the best ones with web search answered about nine in ten correctly. When they found the right article, they almost always got the answer right.",
 'src':['suzgun_news26','hai_news26'],'checked':'2026-12',
 'body':[
 "This reply answers the point that links can be wrong too, based on a 2025 test in which eight AI search tools got more than 60% of questions about news articles wrong. It says that test is now dated, and that a newer audit of current chatbots found them mostly right on news, with the remaining errors traced to a specific, fixable step.",
 "Its evidence is a preprint by Stanford researchers Mirac Suzgun and James Zou. Over 14 days in February 2026 they asked six chatbots, from Google, xAI, Anthropic and OpenAI, 2,100 questions about stories BBC News had published hours earlier, in six languages. With web search on, the best systems answered over 90% of the multiple-choice questions correctly; the authors call this a step change from earlier tests of this kind. Turning search off cut accuracy by 31 to 46 points. Most errors came from finding no relevant page or the wrong one; when a model found the right article, it almost always got the answer right.",
 "This shows answers about the news have improved on a test like this. It does not show the problem is solved. Without answer choices, accuracy fell by 11 to 22 points. Questions with a subtle false premise cut accuracy to between 19% and 70%. Hindi questions had about twice the errors of other languages. The task also differs from the 2025 one, which asked tools to name an article's source."],
 'cx':'Whether newer search-backed chatbots are reliable enough on everyday facts that a link mostly confirms, rather than disguises, the answer.',
 'tk':'The audit shows real gains on well-formed news questions and shows where errors come from. Its own caveats, on open-ended and misleading questions, leave the parent\'s warning standing for those cases.',
 'kind':'facts','n':[]}
by['tr2a']['n'].append('tr2a2')
i=[x['id'] for x in N].index('tr2a1a'); N.insert(i+1,tr2a2)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in tr2a2['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 11 of 13 in substance (title and summary
# limited to the best systems on multiple choice; "model generation" dropped; the 2025 task described; "fixable"
# dropped; "step change" scoped to real-time QA tests; BBC caveat added; free-response drop given as the one-day
# average; false-premise probe described as small and rough; Hindi wording; one paraphrase reworded; "not yet peer
# reviewed"; take notes errors come from the wrong source). Not applied: "%" instead of "points" for the search
# ablation (the paper says error rates rose "by 31–46% points", from about 57% to 89–97%); the long title (kept short).
