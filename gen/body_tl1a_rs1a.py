# Applied 2026-12-05 (hour run): bodies for tool tl1a and responsible rs1a, defender replies that had none. Built
# only from facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/tool.json'); t2,m2=load('data/threads/responsible.json')
a=m1['tl1a']; b=m2['rs1a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that how a tool is designed shapes how it's used, as when xAI's Grok image tool produced sexualized images of real women and girls at scale.",
 "It agrees that design matters and draws a narrower conclusion: the fix is liability for careless design, not blame for the whole technology. It points to regulators starting to act. In January 2026, California's attorney general opened an investigation into xAI over the Grok images. On this view, the right target is the company that built and released a tool carelessly, and other makers who design more carefully shouldn't carry that blame.",
 "This shows that existing accountability tools can reach a careless maker. It doesn't show that they work quickly or well enough; an investigation is not yet a finding.",
]
b['body']=[
 "This reply answers the point that courts are starting to treat chatbots as products, after a federal judge let a wrongful-death suit against Character.AI go forward.",
 "It warns about the other side of liability. If makers are held responsible for every misuse, it argues, they will lock their tools down for everyone, including people who use them safely. It also notes, as Bloomberg Law reports, that some argue chatbot output deserves free-speech protection, like books or video games. That question is part of what courts are now being asked to decide.",
 "This shows that liability has costs as well as benefits. It doesn't show where the line should fall; a standard of reasonable care, as for other products, sits between unlimited liability and none, and the reply doesn't argue against that.",
]
open('data/threads/tool.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/responsible.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: uncited "many" dropped; the free-speech comparison kept to the summary's
# wording; an unsourced timing claim cut. None declined.
