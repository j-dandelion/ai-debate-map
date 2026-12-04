# Applied 2026-12-04 (branching run): second reply under race rc1a ("you can compete and stay careful"), so the
# branch forks: rc1a1 (the chip limits may be backfiring) and rc1a2 (the labs loosened their own pause pledges,
# citing the race). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['govai_rsp3']={'title':'GovAI: Anthropic’s RSP v3.0, how it works, what’s changed, and some reflections (Mar 2026)','url':'https://www.governance.ai/analysis/anthropics-rsp-v3-0-how-it-works-whats-changed-and-some-reflections'}
S['anthropic_rsp3']={'title':'Anthropic: Responsible Scaling Policy version 3.0 (Feb 2026; the company’s own account)','url':'https://anthropic.com/news/responsible-scaling-policy-v3'}
S['axios_fli_jul26']={'title':'Axios: AI companies retreat from safety pledges even as capabilities grow (Jul 2026; on the Future of Life Institute’s AI Safety Index)','url':'https://www.axios.com/2026/07/07/report-ai-safety-pledges'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/race.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
rc1a2={'id':'rc1a2','w':'c','s':2,
 't':'The labs loosened their own pause pledges, citing the race',
 'x':"In February 2026 Anthropic dropped its pledge to pause if it couldn't make a model safe enough, saying such commitments only work if rivals match them. In July a Future of Life Institute index said Anthropic, OpenAI, Google DeepMind and Meta had all weakened or dropped earlier pause commitments.",
 'src':['anthropic_rsp3','govai_rsp3','axios_fli_jul26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that competing doesn't require cutting safety, because US labs kept their safety programs while chip limits slowed China. It says the labs' own policies show competition pulling the other way: the strongest promises they made, to stop if risks got too high, have been loosened, and in at least one case the race was the stated reason.",
 "In February 2026 Anthropic published version 3 of its Responsible Scaling Policy, its framework for catastrophic risks. According to an analysis by GovAI, a research group, the new version removes language implying Anthropic would pause development if it couldn't keep risks acceptable, and recasts some stronger future safeguards as recommendations for the whole industry. Anthropic argued that acting alone could let less careful companies take the lead. It kept its existing protections and added public risk reports and a safety roadmap of goals it calls nonbinding. In July 2026 the Future of Life Institute, an advocacy group, graded companies in its AI Safety Index; its reviewers said Anthropic, OpenAI, Google DeepMind and Meta had weakened or eliminated earlier pause commitments, and gave xAI, DeepSeek and Mistral failing grades.",
 "This shows racing pressure reshaping safety promises, not that current safeguards were removed. GovAI, after initial concern, judged the honesty and new reports a partial offset. Whether looser promises lead to riskier releases is not yet known."],
 'cx':'Whether voluntary safety promises can hold under competition, or only rules that bind every lab can.',
 'tk':'The labs\' own documents show the race shaping their commitments. That cuts against "compete and stay careful" as a description of voluntary policy, while leaving open how careful the releases themselves have been.',
 'kind':'facts','n':[]}
by['rc1a']['n'].append('rc1a2')
i=[x['id'] for x in N].index('rc1a1'); N.insert(i+1,rc1a2)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in rc1a2['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 9 in substance (title no longer
# says every lab cited the race; GovAI's "required mitigations" wording; claims limited to Anthropic's own
# policy plus an outside index; descriptors cut; the other labs attributed to Axios's report; no causal claim for
# them; GovAI's "help compensate"; take reworded). Bloomberg Law added for the February 2026 date. The reviewer
# made one stray end-of-turn call; it did nothing.
