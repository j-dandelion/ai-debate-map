# Applied Dec 2, 2026 (2025-source sweep: benefits bn4a gets 2026 evidence of attackers using AI, from Google's threat reports). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['gtig_may26']={'title':'Google Threat Intelligence Group: AI Threat Tracker, adversaries leverage AI for vulnerability exploitation (May 2026)','url':'https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access'}
S['gtig_nov26']={'title':'Google Threat Intelligence Group: AI Threat Tracker, agentic threat activity crosses a significant threshold (Nov 2026)','url':'https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold'}
S['bleeping_gtig26']={'title':'BleepingComputer: Hackers build AI frameworks for widescale credential theft (Nov 2026)','url':'https://www.bleepingcomputer.com/news/security/hackers-build-ai-frameworks-for-widescale-credential-theft/amp/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/benefits.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['bn4a']
n['body'].insert(2,"By 2026 this was no longer only a warning. Google's threat intelligence team reported in May that, for the first time, it had found attackers using a zero-day exploit it believes was built with AI; Google worked with the software's developer on a patch, and mistakes in the attackers' code made wide success less likely. In November it described attackers running AI agents that chained scanning and exploitation steps, including one who planned, built and launched a mass credential-theft campaign in under six hours with an AI coding chatbot. Google reports on misuse partly of its own Gemini models, so these are a developer's own findings.")
n['src']=['urbina','gtig_may26','gtig_nov26','bleeping_gtig26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 7 of 8 (exact dates, "appear to
# have reduced ... at scale", near-copies reworded with the source's "credential-harvesting", "automate parts
# of attacks", Gemini link limited to the May report, tk now names both Anthropic's and Google's roles).
# The JSON note was a diff-display artifact.
