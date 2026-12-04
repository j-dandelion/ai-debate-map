# Applied 2026-12-04 (hour run): body for health hl1a, a reply that had none. Built only from facts in its summary, its
# parents' summaries and sources already in the map. Do not re-run.
import json
f='data/threads/health.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['hl1a'].get('body')
m['hl1a']['body']=[
 "This reply accepts that AI-supported screening finds more cancers. It answers the step from there to treating one alleged misuse as a case for oversight rather than a ban, and says the misuse is a different kind of use.",
 "In the Swedish mammography trial the claim cites, known as MASAI, radiologists still reviewed the scans; the AI supported their reading rather than replacing it. The trial's authors say their results don't support replacing doctors. The case this debate opens with is different: a class action alleges that UnitedHealth used an algorithm to cut off rehab care for elderly patients. The reply says the algorithm overrode doctors to save money; that is the plaintiffs' case, not a finding. A judge let parts of that case go forward in 2025.",
 "This shows that the trial's good results were reached with clinicians still reading the scans, which is the line the opening argues for. It doesn't show that the insurance algorithm did harm, since those are the plaintiffs' allegations, or that AI tools never belong in decisions about care.",
]
for k in ('nhpredict','nhpredict_2025'):
    if k not in m['hl1a']['src']: m['hl1a']['src'].append(k)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['hl1a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): override claim attributed to the reply and the plaintiffs, no causal claim about the setup, opening names what the reply answers, case sources added. Declined here: strong to solid (listed in leads).
