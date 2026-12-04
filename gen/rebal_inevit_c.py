# Applied 2026-12-04 (rebalance run): second reply under inevit in1a ("then the effort belongs in rules instead
# of refusal"), critic side: in1a2, the rules route runs into heavy AI-industry political spending. Forks a
# straight line and keeps the last-word balance. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['tc_aipacs26']={'title':'TechCrunch: AI PACs spent millions trying to shape Congress; here\'s how they fared (Nov 2026)','url':'https://techcrunch.com/2026/11/04/ai-pacs-spent-millions-trying-to-shape-congress-heres-how-they-fared/'}
S['tnw_aipacs26']={'title':'The Next Web: AI super PACs lost their biggest general election bet of the midterms (Nov 2026)','url':'https://thenextweb.com/news/ai-super-pacs-midterms-results-leading-the-future'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/inevit.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'in1a2','w':'c','s':2,
 't':'The rules route runs into industry money',
 'x':"Working on rules means facing well-funded opposition. In 2026 AI super PACs spent about $79 million on 68 congressional races, and the largest industry network spent more than $8 million to defeat a co-author of New York's AI safety law in his primary. Results elsewhere were mixed.",
 'src':['tc_aipacs26','tnw_aipacs26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that effort belongs in shaping AI rules rather than refusing AI, since someone engaged has more say. It says the rules route is not a level field: the companies with the most at stake are spending heavily to decide who writes the rules.",
 "Leading the Future, an industry political network backed by OpenAI president Greg Brockman and the venture firm Andreessen Horowitz, launched in August 2025 with about $100 million and wants a single national AI rulebook that overrides state laws. In New York's 12th district Democratic primary it spent more than $8 million against Alex Bores, a co-author of the state's RAISE Act on frontier AI safety, who lost. According to The Next Web, citing the tracker Tech Influence Watch, AI super PACs spent about $79 million across 68 House and Senate races in 2026. Spending came from both sides: Public First, backed by Anthropic, spent about $15 million supporting Bores, and a tech-worker group targeted industry-backed candidates.",
 "This shows that people working on rules face organized, well-funded opponents. It doesn't show the rules route fails: TechCrunch called the results mixed, several heavily backed candidates lost, and most Republicans the AI PACs backed in close races lost, according to The Next Web, citing Fortune."],
 'cx':'Whether ordinary people can shape AI rules against heavy industry spending, or the rules route mainly rewards those with money.',
 'tk':'Industry money is large and won at least one high-profile primary, but it also lost many races. The rules route is contested, not closed.',
 'kind':'facts','n':[]}
by['in1a']['n'].append('in1a2')
ids=[x['id'] for x in N]
j=max(k for k,x in enumerate(ids) if x.startswith('in1a1')); N.insert(j+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 8 (no "largest" or "to defeat";
# "industry groups" in elections; Guardrails Alliance's spending stated without claiming its targets were
# industry-backed; WIRED credited for $100M; super PAC explained, "seats"; Public First's success with Democrats;
# "some" and the hard-to-isolate caveat; take reworded).
