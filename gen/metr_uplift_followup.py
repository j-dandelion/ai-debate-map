# Applied Dec 2, 2026 (2025-source sweep: METR's Feb 2026 follow-up added where the map cites the 2025 slowdown trial: productivity pd1, meta m4a1). Do not re-run.
import json
f='data/threads/productivity.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['pd1']
n['x']="Experienced workers saw little benefit in that study. In METR's early-2025 trial, experienced developers were actually slowed down while believing they'd been sped up; METR's February 2026 follow-up thinks they are probably faster with newer tools, but couldn't measure by how much."
n['body'][1]="The reply says the gains vary a lot. It says experienced workers saw little benefit in that study, and that in METR's early-2025 trial, experienced open-source developers took 19% longer with AI tools while believing they had been sped up. In a February 2026 update, METR said developers are probably faster with late-2025 tools, but its new experiment gave an unreliable estimate because many developers declined to take part if it meant working without AI, which likely biases the measured speedup downward."
n['src']=['metr','genai_work','metr_uplift26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
f='data/threads/meta.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['m4a1']
n['x']="In METR's early-2025 controlled trial, experienced developers believed AI had made them about 20% faster. It had actually made them 19% slower. Firsthand experience comes with its own bias."
n['body'][1]="The reply says users overrate AI too. In METR's early-2025 controlled trial, experienced developers believed AI had made them about 20% faster, and it had actually made them 19% slower, so firsthand experience comes with its own bias. METR's February 2026 follow-up said newer tools have probably sped developers up, but it couldn't measure by how much; the gap between how fast people feel and how fast they are hasn't been re-measured."
n['src']=['metr','metr_uplift26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): "unreliable signal" wording in pd1's
# summary and body and in m4a1, the selection effect reworded. Not applied: the follow-up's point estimates,
# because the sign convention couldn't be confirmed from the excerpts.
