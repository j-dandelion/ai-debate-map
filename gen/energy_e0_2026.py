# Applied Dec 2, 2026 (2025-source sweep: energy e0 summary figure updated to IEA's April 2026 update). Do not re-run.
import json
f='data/threads/energy.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['e0']
n['x']="AI's footprint goes beyond electricity: rising company emissions, new gas plants, local air pollution and electronic waste. In its April 2026 update, the IEA projects data-center electricity use roughly doubling by 2030, with use by AI-focused data centers tripling."
n['src']=['iea_kq26','iea']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): both (exact TWh figures instead of
# the source's wording; e0's detail line updated from the 2025 report's 945 TWh and "quadruple" to the 2026
# figures; the household comparison stays on the 2025 report, which is still cited).
