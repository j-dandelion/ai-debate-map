# Applied 2026-12-02: body for slowing sl1a (Project Glasswing, May 2026, with CSA's patching figures).
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['glasswing_csa']={'title':'Cloud Security Alliance: Project Glasswing, AI discovery outpaces open-source patching capacity (Jun 2026)','url':'https://cloudsecurityalliance.org/artifacts/project-glasswing-ai-discovery-outpaces-open-source-patching-capacity'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slowing.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['sl1a']
n['body']=[
"This reply answers the claim that calls to slow AI target general-purpose systems rather than medical tools like AI mammogram reading. It says that distinction doesn't hold up, because the same general-purpose models are now behind many of the benefits, in science and in security.",
"Its clearest example is computer security. In April 2026 Anthropic gave an unreleased general model, Claude Mythos Preview, to a group of large technology and security companies to hunt for flaws in their own software. Anthropic reported in May that within a month they had found more than 10,000 high- or critical-severity vulnerabilities; Mozilla alone fixed 271 in one Firefox release. Slowing models like this, the reply says, slows that kind of defense too.",
"The example also shows the limits. The figures are Anthropic's own, and fixes lagged: of 1,596 flaws reported to open-source maintainers by May 22, only 97 were known to be patched, according to the Cloud Security Alliance. The same skill at finding flaws is why Anthropic kept the model out of general release.",
"The reply shows benefits and risks can come from the same systems. It doesn't show that oversight of the most powerful models would cost more than it saves.",
]
n['src']=['glasswing','glasswing_csa']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 3 and 4 applied; 2 in part (the
# reason for withholding the model dropped as unsourced, the fact kept); 1 rejected ("science and security" is
# the reply's own claim, stated as "it says").
