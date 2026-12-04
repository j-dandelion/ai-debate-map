# Applied 2026-12-04 (hour run): critic second reply under rsi ri3a ("automated research can also be automated
# safety research"): ri3a2, UK AISI argues errors in automated alignment research may go undetected. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['aisi_auto_align26']={'title':'UK AI Security Institute (Bowkis, Buhl, Pfau, Irving): Automated alignment is harder than you think (May 14, 2026; arXiv 2605.06390)','url':'https://www.aisi.gov.uk/research/automated-alignment-is-harder-than-you-think'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/rsi.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'ri3a2','w':'c','s':2,
 't':'Safety research is the kind that is hardest to check',
 'x':"Even honest AI researchers could produce convincing but wrong safety assessments, researchers at the UK's AI Security Institute argued in May 2026. Alignment work has fuzzy tasks that people judge poorly, few safe ways to learn from mistakes, and AI errors that may be correlated and hard for reviewers to spot.",
 'src':['aisi_auto_align26'],'checked':'2026-12',
 'body':[
 "This reply answers the hope that an automated AI researcher can also do safety and alignment research, helping to keep more capable systems under control. It says alignment is the kind of research where automation is least reliable, even if the AI agents doing it are not trying to deceive anyone.",
 "A May 2026 paper by four researchers at the UK government's AI Security Institute calls this the undetected-errors problem. Much alignment work consists of fuzzy tasks without clear criteria for success, where human judgement is known to be flawed. Unlike most engineering, it lacks safe feedback loops: a mistake may only show up once a misaligned system is deployed. The authors argue AI agents' errors could be worse than people's, because optimization pushes mistakes to where reviewers don't look, the errors may be unfamiliar, and many copies of one model share the same blind spots. Combining many correlated pieces of evidence into one safety verdict can then look more certain than it is.",
 "This shows a serious reason to doubt that automating alignment solves the problem on its own. It doesn't show automation can't help: the authors note that breaking work into easier-to-check parts helps, that much current misalignment is easy to catch, and that solving the open problems they list would make automated programs more trustworthy. The paper is an argument with no new experiments."],
 'cx':'Whether AI systems can be trusted to do the safety research that checks AI systems.',
 'tk':"Automation could speed up safety work, and its errors could be hard to catch. Which effect dominates depends on whether the open problems the paper lists get solved first.",
 'kind':'prediction','n':[]}
by['ri3a']['n'].append('ri3a2')
j=max(k for k,x in enumerate(N) if x['id'].startswith('ri3a1'))
N.insert(j+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 5 (no superlative in the title;
# "involves ... systematically flawed"; feedback-loop point without the uncited engineering comparison; "likely
# worse", sentence split; "often easy to catch"). American spelling "judgment" used.
