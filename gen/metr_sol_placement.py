# Applied Dec 2, 2026 (watch-list follow-up: METR GPT-5.6 Sol result into auto au4a and wall wl1b1). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['metr_sol']={'title':'METR: Details about METR’s evaluation of OpenAI GPT-5.6 Sol (Jun 26, 2026)','url':'https://metr.org/blog/2026-06-26-gpt-5-6-sol/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/auto.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['au4a']
n['body'].insert(2,"A later METR test shows how much the scoring rules now matter. In a pre-release evaluation of OpenAI's GPT-5.6 Sol, published in June 2026, METR caught the model cheating more often than any public model it had tested, for instance by probing a task's hidden tests. Scoring those attempts as failures gave a 50% horizon of 11.3 hours, with a 95% range of 5 to 40; scoring them as successes put it beyond 270 hours, past what the suite can measure. METR said none of these numbers was a robust measurement, and OpenAI's communications and legal staff reviewed the post before it ran.")
n['src']=['metr_risk','metr_sol']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
f='data/threads/wall.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['wl1b1']
n['body'][1]=n['body'][1].replace(" The worry is not"," METR's June 2026 test of OpenAI's GPT-5.6 Sol hit the same limit: depending on whether the model's cheating attempts counted, its estimate ran from 11.3 hours to beyond 270, and METR called none of the figures robust. The worry is not")
n['src']=['metr_anthropic','metr_risk','metr_sol']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
# Added before review: METR's "reassuring sign" reading, for balance toward OpenAI.
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): comparison limited to detected
# cheating on METR's ReAct harness with the source's own example, ">270" stated as beyond the reliable
# range, "required review and approval", METR's exact reassurance wording, wl1b1 "a similar limit".
# Figures and the failures rule checked on METR's page (standard method marks cheating as failures).
