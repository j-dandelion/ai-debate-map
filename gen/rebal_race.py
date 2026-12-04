# Applied 2026-12-04 (rebalance run): defender reply under race rc1a2 ("pause pledges were loosened, citing the
# race"): rc1a2a, binding rules now require the largest labs to write, follow and publish safety frameworks.
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['cdt_tfaia26']={'title':'California Department of Technology: Transparency in Frontier Artificial Intelligence Act (SB 53), review of definitions (Nov 2026)','url':'https://www.cdt.ca.gov/wp-content/uploads/2026/11/CDT-TFAIA-Annual-Report-2027.pdf'}
S['ca_sb53']={'title':'California SB 53, Transparency in Frontier Artificial Intelligence Act (chaptered Sept 29, 2025)','url':'https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB53'}
S['aei_frontier26']={'title':'AEI: Regulating the frontier, how California, New York and Illinois are governing the most powerful AI models (Oct 2026)','url':'https://aei.org/research-products/report/regulating-the-frontier-how-california-new-york-and-illinois-are-governing-the-most-powerful-ai-models'}
S['eu_gpai_code']={'title':'European Commission: The General-Purpose AI Code of Practice, chapters and signatories (page updated Nov 2026)','url':'https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/race.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'rc1a2a','w':'d','s':2,
 't':'Laws now make the biggest labs follow their own safety plans',
 'x':"Voluntary pledges are no longer the only check. Since January 2026, California law has required the largest AI developers to write, follow and publish a plan for catastrophic risks and to report serious safety incidents. New York and Illinois follow in 2027, and the EU began enforcing its rules for the most capable models in August 2026.",
 'src':['ca_sb53','cdt_tfaia26','aei_frontier26','eu_gpai_code'],'checked':'2026-12',
 'body':[
 "This reply answers the point that labs loosened their pause pledges, with the race as a stated reason. It accepts that voluntary promises bend under competition, and says that is why rules binding every large lab now matter more than any one company's pledge.",
 "California's Transparency in Frontier Artificial Intelligence Act (SB 53), in force since January 1, 2026, requires developers of the largest models with over $500 million in revenue to write, implement, comply with and publish a framework for assessing and reducing catastrophic risks, update it at least yearly, and publish any material change with a justification within 30 days. Frontier developers must report critical safety incidents to the state within 15 days, and the law protects whistleblowers. According to an AEI analysis, New York's RAISE Act and Illinois's SB 315 take a similar approach from January 2027, with fines of up to $1 million per violation, and $3 million for repeats in those two states. In the EU, obligations for the most capable general-purpose models have applied since August 2025 and have been enforceable since August 2026; Anthropic, OpenAI, Google, Microsoft, Amazon and Mistral signed the EU's code of practice for meeting them, and xAI signed its safety chapter.",
 "This shows the race now runs inside legal limits that apply to rivals alike. It doesn't show those limits are strong: the US laws require disclosure and companies write their own frameworks, with no licensing or pre-release approval, and none of them requires a pause. They also don't bind labs outside these markets."],
 'cx':'Whether disclosure laws that let companies write their own safety plans can hold back racing pressure, or only constrain how it is reported.',
 'tk':'The rules answer the "only binding rules can work" worry in form: they bind every large lab in these markets. Whether disclosure without approval powers is enough is still open.',
 'kind':'values','n':[]}
by['rc1a2']['n'].append('rc1a2a')
for k in ('cx','tk','kind'): by['rc1a2'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('rc1a2'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 9 of 10 (Illinois's 2028 start for
# framework duties; "critical" incidents; two close paraphrases reworded and split; $500M test; the EU code
# described as a voluntary route; "covered" rivals; recall power instead of the unsourced "pause"; title says
# "developers"). Institute for Law & AI added for the Aug 2026 EU enforcement date. kind set to "prediction"
# rather than the reviewer's "facts", since the crux asks whether the laws will restrain racing.
