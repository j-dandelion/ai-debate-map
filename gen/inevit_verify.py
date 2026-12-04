# Applied 2026-12-04 (hour run): skeptic reply in2a1a1 under inevit in2a1a ("The two biggest hosts are rivals"),
# which ended a five-move chain on the pro-AI side. Sources: CNAS (Scanlon & Egan, Sept 22 2026) and CFR
# (McGuire, Sept 24 2026), both read in full via fetch. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['cnas_verify26']={"title":"CNAS: U.S.-China AI agreements need verification, not trust (Sep 2026)","url":"https://www.cnas.org/publications/cnas-insights/cnas-insights-u-s-china-ai-agreements-need-verification-not-trust"}
S['cfr_aideal26']={"title":"CFR: How to reach an AI arms control deal with China (Sep 2026)","url":"https://www.cfr.org/articles/how-to-reach-an-ai-arms-control-deal-with-china"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/inevit.json'; t=json.load(open(f)); N=t['nodes']; m={x['id']:x for x in N}
p=m['in2a1a']; assert p['n']==[]
leaf={k:p.pop(k) for k in ('cx','tk','kind')}
p['n']=['in2a1a1']
new={"id":"in2a1a1","w":"c","s":2,"t":"Rivals have made limits checkable before",
 "x":"In 1972 the US and the Soviet Union capped missiles and missile defenses while still competing, and each counted the other's silos from satellites. A September 2026 CNAS analysis says limits on AI computing could be checked in similar ways: satellite images of new data centers, records of chip purchases and electricity use, and reports from compute operators. A former US arms-control official writing for CFR the same week called a US-China AI deal exceedingly unlikely for now, since past deals came at parity or once one side felt it was losing.",
 "by":"Arms-control and AI-verification researchers","n":[],
 "cx":leaf['cx'],
 "tk":"Verification tools could make a deal between rivals workable, as satellites did for Cold War missile limits. They don't create the will to sign one, and the analysts who describe the tools also say neither government is close. Whether that changes depends on whether either side comes to see a race without limits as worse than a checked deal.",
 "kind":"prediction","checked":"2026-12",
 "body":[
  "This reply answers the claim that limits on frontier AI fail because the US and China, which host most of the computing power, would have to bind themselves at once while racing. It says rivals have done that before, when they had a way to check each other.",
  "In 1972 the US and the Soviet Union signed SALT I and the ABM Treaty, capping missiles and missile defenses in the middle of the Cold War. A September 2026 CNAS analysis by Ruby Scanlon and Janet Egan notes that each side counted the other's missile silos from reconnaissance satellites, and argues that checking made selective cooperation possible. It says limits on AI, such as a cap on the computing power used to train a model, could be checked with satellite images of new data centers, financial records and sensors for chip purchases and electricity use, reports from compute operators, and cryptographic proofs from auditors. It also says checking can't rule out cheating, since countries could hide stores of chips and firms could hide ownership.",
  "This shows a deal could be made checkable. It doesn't show either side wants one. In a CFR article the same week, Chris McGuire, who led US-China AI policy at the National Security Council under President Biden, argued that every past arms deal between the two Cold War rivals came at rough parity or after one side concluded it was losing, and called a US-China AI deal exceedingly unlikely under current conditions."],
 "src":["cnas_verify26","cfr_aideal26"]}
i=max(k for k,x in enumerate(N) if x['id'].startswith('in2a1a'))
N.insert(i+1,new)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(x.split()) for x in new['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: source wording kept exact ("under current
# conditions", "concluded", financial records / sensors), tk attribution moved to the CFR author, parent's claim
# restated fairly, acronyms spelled out, scope "bilateral strategic arms control agreement", body reordered to end
# on what it shows. Declined: new crux wording (branches keep the thread's crux).
