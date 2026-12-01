# One-time edit (2026-12-01): reviewer fixes to the nine Reddit-check additions. Already applied; do not re-run.
import json
def load(p):
    raw=open(p).read(); return json.loads(raw),raw
def save(p,t,raw):
    json.dump(t,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n" if raw.endswith("\n") else "")
def fix(name,nid,field,old,new):
    p=f'data/threads/{name}.json'; t,raw=load(p); n=[x for x in t['nodes'] if x['id']==nid][0]
    assert old in n[field],(nid,field,old); n[field]=n[field].replace(old,new); save(p,t,raw)
# batch A
fix('forced','fo2','x',"Klarna said its AI assistant","Klarna said in 2024 that its AI assistant")
fix('forced','fo2','x',"Routine questions get answered at any hour, which leaves human agents for harder cases.","Defenders say bots answer routine questions at any hour and leave human agents for harder cases.")
fix('forced','fo1a1','tk',"but most people stay","but many people stay")
fix('aiart','ar2a1','x',"Adobe pays its stock contributors a yearly bonus for training its Firefly model, but at its own discretion, with no published amounts and no promise of future payments, and contributors can't opt out.","Adobe's own FAQ says it pays stock contributors a yearly bonus for training its Firefly model, but at its own discretion, with no published amounts and no promise of future payments, and that stock content can't be opted out.")
fix('aiart','ar2a1a','x',"Getty hasn't said what the percentage is.","Neither statement gives the percentage.")
# batch B
fix('jobs','j2b','x',"wages collapse if machines can do every task people can, even as output grows.","wages collapse if machines can do every task people can.")
# batch C
fix('skills','s2a1','t',"Teachers use AI while students are barred from it","Teachers use AI while many students are told not to")
fix('productivity','pd1a1','tk',"Writing code was rarely the slowest step","Writing code is often not the slowest step")
fix('connect','h2b1','x',"In 2025 OpenAI rolled back an update that made ChatGPT too flattering, and in 2026 it removed GPT-4o, a model criticized for the same problem (the company's own account of the rollback). Users can also ask a chatbot to challenge them.","In 2025 OpenAI rolled back an update that made ChatGPT too flattering (the company's own account), and in 2026 it removed GPT-4o, a model criticized for the same problem.")
fix('skills','s2a1a','x',"A tool that saves an expert time can stop a learner from learning, which is why calculators are limited in some math classes too.","A tool that saves an expert time can stop a learner from learning.")
# batch D
fix('wealth','wr6','x',"Since October 2026 the US Treasury has opened investment accounts for children, with a one-time $1,000 government deposit for US citizens born from 2025 through 2028.","Since October 2026 the US Treasury has automatically opened investment accounts, called Trump Accounts, for eligible children. US citizens born from 2025 through 2028 can get a one-time $1,000 government deposit if a parent elects it.")
fix('wealth','wr6a','x',"put a $1,000 deposit at about $2,600 to $21,000 by age 18, depending on returns.","put a $1,000 deposit at about $2,577 to $21,229 by age 18, assuming steady returns and no other deposits or withdrawals.")
fix('xrisk','x2a2','x',"die every day of disease and aging. Under his assumptions, building it raises the life expectancy of people alive now unless the risk of doom is above 97%.","die every day of disease, aging and other causes. Under what he calls conservative assumptions, building it raises the life expectancy of people alive now as long as the chance of AI wiping out humanity is below 97%.")
fix('xrisk','x2a2a','x',"His own earlier work found that, counting future generations, even long delays can be worth it if they lower the risk. Authors such as Eliezer Yudkowsky and Nate Soares, who see doom as close to certain, call for a global ban.","His 2003 paper found that, counting future generations, even very long delays could in theory be worth it if they lower the risk. Eliezer Yudkowsky and Nate Soares, whom the paper describes as seeing near-certain doom, call for a global ban.")
fix('xrisk','x2a1a2a','x',"She notes that when a lab found a model faking alignment, experts split over what it meant.","She notes that when Anthropic researchers observed a model faking alignment, experts quickly disagreed over whether it was the red line they had expected.")
print('ok')
