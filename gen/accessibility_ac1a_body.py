# Applied 2026-12-02: body for accessibility ac1a (CHI 2026 studies; ASSETS 2024). Search excerpts only
# (WebFetch at its usage limit). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['umd_sayitmyway']={'title':'Zamiri Zeraati et al.: Say It My Way, exploring control in conversational visual question answering with blind users (CHI 2026)','url':'https://arxiv.org/html/2602.16930v1'}
S['cornell_diary26']={'title':'Gonzalez Penuela et al.: How multimodal large language models support access to visual information, a diary study with blind and low vision people (CHI 2026)','url':'https://arxiv.org/html/2602.13469v2'}
S['umich_misfit']={'title':'Alharbi et al.: Misfitting with AI, how blind people verify and contest AI errors (ASSETS 2024)','url':'https://par.nsf.gov/servlets/purl/10557171'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/accessibility.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['ac1a']
n['body']=[
"This reply answers the point that AI visual assistants still get things wrong. It says blind users know that and work with it: they double-check what matters and decide when to call a human instead, and imperfect independence still beats waiting for help.",
"Recent studies show users actively managing the tools. In a University of Maryland study presented at CHI 2026, 11 blind participants used Be My AI in the lab and then in daily life for 10 days; most of their interactions succeeded, and they experimented with ways to steer the answers, cutting long descriptions down, pointing the AI at the detail they needed and building trust in what it said. A 2024 University of Michigan study of 26 blind people looked at how they check and contest AI errors they can't verify by sight.",
"The errors are real, though. In a Cornell diary study, also at CHI 2026, the AI gave wrong answers to 22.2% of follow-up questions and declined to answer 10.8%.",
"The reply shows users adapt and still find the tools worth using. It doesn't show adapting catches every error, since some mistakes are hard to detect without sight.",
]
n['src']=['umd_sayitmyway','umich_misfit','cornell_diary26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 2, 3, 4 applied; 1 kept (restates the reply's own reviewed summary, framed as 'it says').
