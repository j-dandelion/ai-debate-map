# Applied 2026-12-02: body for hype hp1a; summary corrected to match what Birhane et al. (FAccT 2026) found.
# Search excerpts only (WebFetch at its usage limit). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['capture_tcd']={'title':'Trinity College Dublin: Big AI’s control of narrative and regulation poses significant threat to rule of law (May 2026)','url':'https://www.tcd.ie/news_events/articles/2026/big-ai-threat-to-rule-of-law/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/hype.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['hp1a']
n['x']="Researchers have documented how big AI companies shape the rules that govern them, often with appeals to innovation and national interest. A worry raised sincerely can still be put to use that way."
n['body']=[
"This reply answers the point that many people worried about AI have nothing to sell. It grants that their worry may be sincere and says that doesn't settle who benefits: once a fear is in public debate, companies can use it to shape the rules in their favor.",
"A 2026 study led by Abeba Birhane of Trinity College Dublin's AI Accountability Lab, accepted at the FAccT conference, mapped how large AI companies influence regulation. The team identified 27 patterns of what it calls corporate capture and applied them to 100 news articles from around four big AI policy moments in 2023-2025: the EU AI Act negotiations and the global AI summits in Britain, South Korea and France. It found 249 instances, most often paired with arguments that regulation stifles innovation, that it is needless red tape, or that national interest comes first.",
"The study is about how companies push back on and shape regulation in general, not about warnings of catastrophe specifically, and its authors are critics of the industry's power.",
"The reply shows good intentions don't stop a risk from being turned to other ends. It doesn't show that a particular warning is false; the tradeoff line is to judge the evidence and watch the policy.",
]
n['src']=['capture_birhane','capture_tcd']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 4 in substance.
