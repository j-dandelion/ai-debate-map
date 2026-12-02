# Applied 2026-12-02: opening body for hypocrisy hy0 (OpenAI recapitalization; May 2026 Musk v. OpenAI verdict;
# Sept 2026 pacing pledges). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['musk_openai_verdict']={'title':'AP via PBS: Jury sides with OpenAI, saying Elon Musk’s lawsuit was not filed on time (May 18, 2026)','url':'https://www.pbs.org/newshour/nation/jury-sides-with-openai-saying-elon-musks-lawsuit-was-not-filed-on-time'}
S['law360_musk']={'title':'Law360: OpenAI beats Musk suit over for-profit restructuring (May 18, 2026)','url':'https://www.law360.com/privateequity/articles/2478555'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/hypocrisy.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['hy0']
n['body']=[
"This opening argues that AI companies are hypocrites about safety: they warn their technology could be catastrophic while racing to build it faster and earn from it.",
"Its main example is OpenAI, founded as a nonprofit to make AI benefit everyone, which completed its restructuring into a for-profit public benefit company in 2025. Elon Musk, a co-founder, sued, saying it had abandoned its mission. In May 2026 a federal jury in Oakland found, in an advisory verdict the judge then adopted, that he had waited too long to sue; the claims were dismissed on timing, not decided on their merits, and Musk said he would appeal. OpenAI pointed to its nonprofit's stake in the company, valued at about $200 billion, as one of the best-funded charities in the world.",
"The charge isn't limited to one lab. Anthropic, which presents itself as safety-focused, also competes at the frontier; in September 2026 its chief executive urged the industry to slow down, and OpenAI's chief executive agreed, while both companies kept building.",
"The opening shows a gap between labs' warnings and their behavior. It doesn't show the warnings are insincere, which the replies below dispute.",
]
n['src']=n['src']+['musk_openai_verdict','law360_musk','pace_frontier_rits']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 2-6 applied; 1 in part (kept 'founded as a nonprofit', a settled fact; dropped the purpose clause).
