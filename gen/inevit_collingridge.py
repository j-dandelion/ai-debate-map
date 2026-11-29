import json
S=json.load(open('data/sources.json'))
S["ucla_collingridge"]={"title":"UCLA Law Review: Social Control of Technological Risks: The Dilemma of Knowledge and Control in Practice, and Ways to Surmount It","url":"https://www.uclalawreview.org/?p=7106"}
S["arxiv_innov_rights"]={"title":"Position paper: If Innovation in AI Systematically Violates Fundamental Rights, Is It Innovation at All? (arXiv 2511.00027)","url":"https://arxiv.org/pdf/2511.00027"}
S["collingridge_wiki"]={"title":"Wikipedia: Collingridge dilemma","url":"https://en.wikipedia.org/wiki/Collingridge_dilemma"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
f='data/threads/inevit.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['in1']['n'].append('in1b')
t['nodes'].extend([
{"id":"in1b","w":"d","s":2,"t":"Rules are easiest to change when we know least","x":"David Collingridge's 1980 book The Social Control of Technology described a double bind. Early in a technology's life, its harms aren't well enough known to support effective control. By the time they are known, the technology is entrenched and change is costly. A defender can say this is what 'inevitable' points to: not that nothing can be changed, but that the window when change is easiest is the window when we know least.","src":["ucla_collingridge","collingridge_wiki"],"n":["in1b1"],"checked":"2026-11"},
{"id":"in1b1","w":"c","s":2,"t":"The dilemma isn't a counsel of despair","x":"A 2025 position paper notes that Collingridge did not claim the dilemma is insurmountable; he advocated governance that adapts as evidence arrives. Rules written to be reviewed and revised, instead of fixed once, are the practical form of that answer. The same paper argues this matters for AI because deployment in high-stakes areas can embed problems before they are recognized.","src":["arxiv_innov_rights"],"n":[],"cx":"Whether rules can be made early enough to matter and flexible enough not to be wrong.","tk":"Whether adaptive rules can be written and enforced in practice is open. One side points to the cost of waiting until harms are visible, the other to the risk of guessing wrong early and locking in the guess.","kind":"prediction","checked":"2026-11"}])
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
