# Applied 2026-12-04 (hour run): defender reply in1a2a under inevit in1a2 ("The rules route runs into industry
# money"), to clear the inevit last-word warning that in2a1a1 caused. Sources read via fetch: TechCrunch
# (Anthony Ha, Dec 20 2025) and Route Fifty / City & State (Rebecca C. Lewis, Dec 22 2025); ca_sb53 already in
# the map. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['tc_raise_signed']={"title":"TechCrunch: New York governor Kathy Hochul signs RAISE Act to regulate AI safety (Dec 2025)","url":"https://techcrunch.com/2025/12/20/new-york-governor-kathy-hochul-signs-raise-act-to-regulate-ai-safety"}
S['rf_raise_watered']={"title":"Route Fifty: Hochul signs watered down AI regs, but New York lawmakers still got some wins (Dec 2025)","url":"https://www.route-fifty.com/artificial-intelligence/2025/12/hochul-signs-watered-down-ai-regs-new-york-lawmakers-still-got-some-wins/410333/"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/inevit.json'; t=json.load(open(f)); N=t['nodes']; m={x['id']:x for x in N}
p=m['in1a2']; assert p['n']==[]
leaf={k:p.pop(k) for k in ('cx','tk','kind')}
p['n']=['in1a2a']
new={"id":"in1a2a","w":"d","s":2,"t":"The safety laws passed despite the lobbying",
 "x":"California's SB 53 became law in September 2025, and New York's RAISE Act was signed in December 2025 despite tech-industry lobbying to scale it back. It requires large AI developers to publish safety plans and report serious incidents within 72 hours, with fines of up to $1 million. Critics said the final version was watered down to match California's.",
 "by":"Supporters of state AI safety laws","n":[],
 "cx":leaf['cx'],
 "tk":"The two biggest state AI safety laws passed despite heavy industry lobbying and spending, which shows the rules route can work. Both were narrowed along the way, and industry money then targeted one of their authors, so the route works but at a price.",
 "kind":leaf['kind'],"checked":"2026-12",
 "body":[
  "This reply answers the claim that people working on AI rules run into well-funded industry opposition. It grants the money and says the rules got passed anyway.",
  "California's Transparency in Frontier Artificial Intelligence Act, SB 53, became law in September 2025. In New York, lawmakers passed the RAISE Act in June 2025. After tech-industry lobbying, Governor Kathy Hochul proposed changes to scale it back, then signed it in December 2025. TechCrunch reports that it requires large AI developers to publish their safety protocols and report safety incidents to the state within 72 hours, with fines of up to $1 million for a first violation and $3 million after that. OpenAI and Anthropic both said they supported it while calling for federal rules.",
  "This shows that the rules route can produce law even against heavy lobbying. It doesn't show the money had no effect. Route Fifty reports that the final deal was set to be rewritten largely to match California's language, and that it dropped a bar on releasing unsafe models and replaced the computing-cost test for which companies are covered with a revenue test. The super PAC spending described in the reply above came after the bill was signed, and its co-author lost his primary."],
 "src":["ca_sb53","tc_raise_signed","rf_raise_watered"]}
i=max(k for k,x in enumerate(N) if x['id'].startswith('in1a2'))
N.insert(i+1,new)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(x.split()) for x in new['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: title narrowed to New York, summary and body
# kept to the sources' wording (safety incidents, what the fines are for, "align", the unsafe-model bar became a
# warning, the original bill signed with changes deferred), "critics" replaced by Route Fifty, body ends on what it
# doesn't show, take rebalanced.
