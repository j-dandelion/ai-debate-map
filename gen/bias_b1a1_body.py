# Applied 2026-12-02: body for bias b1a1 (NY State Comptroller's Dec 2025 audit of NYC Local Law 144;
# Bloomberg Law on audit laws). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['osc_ll144']={'title':'New York State Comptroller: Enforcement of Local Law 144, automated employment decision tools (audit, Dec 2, 2025)','url':'https://www.osc.ny.gov/press/releases/2025/12/dinapoli-new-yorkers-deserve-transparent-hiring-process-when-artificial-intelligence-used-vet-their'}
S['dla_ll144']={'title':'DLA Piper: Critical audit of NYC’s AI hiring law signals increased risk for employers (Jan 30, 2026; law firm)','url':'https://www.dlapiper.com/en/insights/publications/2026/01/critical-audit-of-nyc-ai-hiring-law-signals-increased-risk-for-employers'}
S['bl_auditlaws']={'title':'Bloomberg Law: AI hiring bias laws limited by lack of transparency in tools','url':'https://news.bloomberglaw.com/employment/ai-hiring-bias-laws-limited-by-lack-of-transparency-in-tools'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/bias.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['b1a1']
n['body']=[
"This reply answers the point that hiring AI could be audited but mostly isn't. It says the fix is to require audits, not to give up a tool that could end up fairer than people.",
"The one US law that does require them shows how much the details matter. New York City's Local Law 144 has required employers using automated hiring tools to get an independent bias audit each year and post a summary. Bloomberg Law reported that the law's narrow definition let most employers decide it didn't apply to them. In December 2025, the New York State Comptroller's audit of enforcement from July 2023 to June 2025 called the city's system ineffective: officials struggled to spot non-compliance when employers didn't disclose AI use or post audits, complaints were mishandled, and applicants often didn't know AI was screening them. The city agency agreed to most of the recommendations.",
"Newer laws in Colorado and Illinois require employers to tell candidates when AI is used, but not public audits.",
"The reply shows audits are a workable demand. New York's experience shows they help only with a broad definition, public results and active enforcement.",
]
n['src']=['osc_ll144','dla_ll144','bl_auditlaws']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1, 2, 3, 4, 6 applied; 5 kept (the reply's own reviewed summary).
