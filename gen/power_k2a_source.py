# Applied Dec 2, 2026 (power k2a: unsourced 70% figure replaced with a sourced one). Do not re-run.
import json
f='data/threads/power.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
a="AI stocks drove about 70% of the S&P 500's gains in 2025, which raises the cost of reining them in."
assert a in D['k2a']['x']
D['k2a']['x']=D['k2a']['x'].replace(a,"A JPMorgan analysis found AI-related stocks made up about 75% of the S&P 500's returns from ChatGPT's launch in late 2022 to September 2025, which raises the cost of reining them in.")
D['k2a']['src']=D['k2a'].get('src',[])+['econofact_ai_sp']
D['k2a']['checked']='2026-12'
k=[i for i,p in enumerate(D['k2']['body']) if '70%' in p][0]
D['k2']['body'][k]="The reply below says the correction may not come, because if the same companies control the most capable systems and much of the information people see, the usual political checks weaken. It also cites a JPMorgan analysis finding that AI-related stocks made up about 75% of the S&P 500's returns from late 2022 to September 2025."
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['econofact_ai_sp']={'title':'EconoFact: Have AI-related companies driven stock gains since ChatGPT? (Mar 2026; JPMorgan Sept 2025 analysis)','url':'https://econofact.org/factbrief/fact-check-have-ai-related-companies-driven-stock-gains-since-the-launch-of-chatgpt'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')
# s1a caveat (same unit)
f='data/threads/skills.json'; t=json.load(open(f))
OLD="In an MIT study that measured brain activity,"
NEW="In a small MIT study that measured brain activity (54 students, released as a preprint in June 2025 before peer review),"
for n in t['nodes']:
    if OLD in n['x']: n['x']=n['x'].replace(OLD,NEW); n['checked']='2026-12'
    if n.get('body'): n['body']=[p.replace(OLD,NEW) for p in n['body']]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
OLD2="It cites an MIT study that measured brain activity,"
NEW2="It cites a small MIT study that measured brain activity (54 students, a preprint),"
t=json.load(open(f))
for n in t['nodes']:
    if n.get('body'): n['body']=[p.replace(OLD2,NEW2) for p in n['body']]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message).
