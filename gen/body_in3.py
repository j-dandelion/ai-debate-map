# Applied 2026-12-04 (hour run): body for inevit in3 ("calling AI inevitable is useful to the companies selling
# it"), a first reply that had no body. Source: IE Insights opinion piece (Oct 27, 2026). Do not re-run.
import json
f='data/threads/inevit.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['in3']
assert not m.get('body')
m['body']=[
 "This reply answers the claim that holding back won't stop AI from spreading. It doesn't dispute the forecast directly. It asks who gains when the forecast is repeated, and says that a claim which serves the people making it deserves closer checking.",
 "Its evidence is an October 2026 opinion piece by Pablo Sanguinetti on IE University's IE Insights. He argues that the idea of inevitable AI rests on three assumptions: that capabilities will keep improving very fast, that better technology turns into adoption on its own, and that human choices don't shape it. The practical message that follows is to use AI or be left behind. He argues that warnings from AI developers can strengthen the industry's position, presenting voluntary slowdowns as responsibility and making the companies seem indispensable to governing AI. In his view, that crowds out questions such as fairness, privacy and environmental costs, and leaves the public out of the question of what kind of AI it wants. He says rejecting inevitability doesn't mean rejecting AI, only debating whether and how to deploy it.",
 "This shows a reason to scrutinize the framing. It doesn't show the forecast is wrong: a claim can serve its makers and still be true, which is the next reply's point. The source is one opinion piece, not a study of who uses the argument or with what effect.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): both ("exponentially"; the two effects
# attributed separately), plus the slogan in quotation marks as in the source.
