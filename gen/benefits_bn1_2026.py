# Applied Dec 2, 2026 (2025-source sweep: benefits bn1 gets 2026 math results, cross-sourced from wall wl4). Do not re-run.
import json
f='data/threads/benefits.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['bn1']
n['body'].insert(2,"2026 added a third kind of check: mathematics, where proofs can be verified line by line. In May, OpenAI announced that one of its models had disproved a 1946 conjecture of Paul Erdős, and the mathematician Tim Gowers wrote that he would have recommended the paper for a top journal. In November, an Anthropic mathematician working with Claude posted a proof of the Riemann hypothesis, and the Lean FRO and Mathlib Initiative certified the computer-checked version on Nov 21. Anthropic is a party to that result; the debate on whether progress is hitting a wall covers both in more detail.")
n['body'][3]="These aren't press releases. A Nobel committee, a weather service that checks its forecasts against reality every day, and computer proof checkers have each judged the results to hold. That's a high bar, and these cleared it."
n['src']=['nobel','uu','ecmwf_aifs','aifs_update','conv_unit','lean_rh','nature_rh']
n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Also before review: bn1 summary gets one sentence on 2026 math results.
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): OpenAI/Gowers reworded with
# Annals named, Google DeepMind's Erdős result added for even treatment, Riemann caveat (no human-readable
# explanation at first), closing line no longer says "aren't press releases", why/by/src updated.
