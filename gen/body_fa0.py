# Applied 2026-12-04 (hour run): body for faith fa0, the opening, which had none. Sources read via fetch:
# Vatican News on Magnifica humanitas (May 25 2026) and Winkelmann, IZA World of Labor (2014). Do not re-run.
import json
f='data/threads/faith.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['fa0']
assert not m.get('body')
m['body']=[
 "This opening argues that work and care are more than costs. Work gives many people purpose, skill and a place in their community, and care means a person showing up. If AI is used mainly to cut those costs, the case goes, life becomes less human even where it becomes more efficient.",
 "Labor advocates, secular humanists and religious leaders make versions of this case. In May 2026 Pope Leo XIV issued an encyclical on AI, Magnifica humanitas. As reported by Vatican News, it says AI promises to take over mundane tasks but often forces workers to keep pace with machines, and that technology must not cause unemployment in the name of cutting costs. It calls for measuring progress by more than economic output, including the dignity of work. Research on job loss points the same way. Rainer Winkelmann's 2014 review for IZA World of Labor finds that losing a job lowers life satisfaction even after accounting for lost income, that the non-financial cost is larger than the financial one, and that the unemployed show no sign of growing less unhappy over time.",
 "This shows that work matters to well-being beyond pay, and that a major religious voice has made the dignity of work central to its view of AI. It doesn't show AI will take those jobs, or that the work it replaces is the meaningful kind. The review is about unemployment, not automation, and finds that nearly half of people who lost a job reported no drop in satisfaction. The replies argue that many jobs aren't a source of meaning and that the encyclical asks for guardrails, not rejection.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: explained "encyclical", reworded a sentence that
# followed Vatican News closely, "suggests" and "part of" instead of "shows" and "central". Declined: rewording the
# replies' "guardrails, not rejection" (it is fa1's own title) and retitling the opening (it matches the debate name).
