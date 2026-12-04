# Applied 2026-12-04 (hour run): defender reply under water w2a ("pushback after plans are filed is a late
# check"): w2a1, states are moving water checks to before approval. Clears the water branch-balance warning. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['cov_ca_dc26']={'title':"Covington (Inside Energy & Environment): California's new data center package highlights growing state focus on energy, water and environmental impacts (Sept 25, 2026)",'url':'https://www.insideenergyandenvironment.com/2026/09/californias-new-data-center-package-highlights-growing-state-focus-on-energy-water-and-environmental-impacts/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/water.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'w2a1','w':'d','s':2,
 't':'States are moving water checks to before approval',
 'x':"The check is moving earlier. In September 2026 California barred local approval of data-center permits until the applicant submits a water supply assessment, and required operators to report projected and actual water use. Texas paused data-center permits for a water review, and New York and Virginia ordered water studies.",
 'src':['cov_ca_dc26'],'checked':'2026-12',
 'body':[
 "This reply answers the point that community pushback is a late check, fought project by project after plans are filed. It says states are starting to build the check into the approval process itself, so water use is assessed before a project goes ahead.",
 "According to a September 2026 summary by the law firm Covington & Burling, California's governor signed a seven-bill data-center package on September 21, 2026. One bill, AB 2469, bars local governments from approving certain permits for building or expanding a data center unless the applicant first submits a water supply assessment and information on water use and efficiency. Two others require operators to report projected and actual water use and its source to regulators, local agencies and water suppliers. Other states acted through their governors: Texas's governor told the state environmental agency to pause data-center permits while it reviews the effects on water, New York ordered a statewide environmental review covering water for large facilities, and Virginia's governor directed the state to define cooling-water scarcity areas.",
 "This shows the parent's worry is being answered in some states with checks that come before approval. It doesn't show those checks are strong or widespread: California's are new, the other actions are executive orders and reviews rather than laws, and most states have not acted. The summary is a law firm's account; the bill texts were not checked."],
 'cx':by['w2a'].get('cx'),'tk':"Pushback stops some projects, and a few states now check water before approval. Whether those early checks are strong enough is still untested.",'kind':by['w2a'].get('kind'),'n':[]}
by['w2a']['n'].append('w2a1')
for k in ('cx','tk','kind'): by['w2a'].pop(k,None)
i=[x['id'] for x in N].index('w2a'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 8, adjusted (New York and Virginia
# described as the summary does; "certain" permits; AB 2469 reworded; "only four states" instead of an unsourced
# claim; title "Some states"; tk keeps the critic's test; Texas review described with its October due date).
