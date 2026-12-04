# Applied 2026-12-04 (rebalance run): defender reply under fakes d1b ("a fake can hurt a candidate even when
# people see through it"): d1b1, in the 2026 midterms heavy AI ad use didn't show up in results. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['npr_aiads_nov26']={'title':'NPR (via KPBS): AI-generated political ads didn\'t sway voters but they\'re probably not going anywhere (Nov 2026)','url':'https://www.kpbs.org/news/politics/2026/11/27/ai-generated-political-ads-didnt-sway-voters-but-theyre-probably-not-going-anywhere'}
S['conv_aiads_oct26']={'title':'Ridout, Fowler and Franz (The Conversation, via Fast Company): Researchers tracked $80 million spent on AI-generated political ads for the midterms (Oct 2026)','url':'https://fastcompany.com/91618378/midterms-ai-generated-political-ads-spending-research'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/fakes.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'d1b1','w':'d','s':1,
 't':'In 2026, a heavily deepfaked candidate still won',
 'x':"Outside the lab, the 2026 midterms were a large real-world test. At least $187 million went into AI-made ads, over 90% of it backing Republicans, many of whom lost. James Talarico, one of the most deepfaked candidates, won his Texas Senate race, and strategists judged the ads not pivotal.",
 'src':['npr_aiads_nov26','conv_aiads_oct26'],'checked':'2026-12',
 'body':[
 "This reply answers the point that a fake can hurt a candidate even when viewers see through it, based on a lab study in which deepfakes lowered views of targeted politicians. It says the first large election full of AI-made ads did not show that damage in the results.",
 "In the 2026 US midterms, the Wesleyan Media Project, which tracks political ads, estimated that at least $187 million was spent on ads made with AI, according to NPR; more than 90% of that money supported Republican candidates, many of whom lost. Researchers from the project wrote in October that only about a third of the AI ads they had tracked disclosed the use of AI. In Texas, Ken Paxton's campaign and supporters ran several deepfake ads about Democrat James Talarico, including a remake of the famous 'Daisy' ad; Talarico, described by NPR as one of the most deepfaked candidates of the cycle, won the Senate seat. A Democratic strategist told NPR the AI ads weren't necessarily pivotal the way traditional ads can be.",
 "This is weak evidence on its own: it is one election, no study has measured the ads' effect on votes, and a candidate can win despite real damage. It fits the lab study's finding that the effect faded within a week, but doesn't rule out harm from a well-timed fake. About 61% of Americans told a UC San Diego survey they were concerned deepfakes had affected the election."],
 'cx':'Whether lab findings that fakes damage candidates translate into lost votes in real campaigns.',
 'tk':'The 2026 midterms give no sign that AI ads decided races, but nobody has measured their effect. The lab harm and the election outcome can both be true.',
 'kind':'facts','n':[]}
by['d1b']['n'].append('d1b1')
for k in ('cx','tk','kind'): by['d1b'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('d1b'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 12 of 13 (one strategist, not several;
# "first large election" cut; 31% across 35 states, authors not attributed to the project; "Ken" and "famous"
# cut; two close paraphrases reworded; the 61% survey moved and labeled a worry; "neither source measures";
# kind "prediction"; the summary says it tests only the vote part; the parent's timing point kept in the take).
# Not applied: the URL scheme fix (the URL already had https).
