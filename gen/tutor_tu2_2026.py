# Applied Dec 2, 2026 (2025-source sweep: tutor tu2 adds the field trial a 2026 IZA paper summarizes, which tests "struggle" directly). Do not re-run.
import json
f='data/threads/tutor.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['tu2']
n['body'].insert(2,"A larger field trial makes the point sharper, as summarized in an October 2026 IZA discussion paper. Students who practiced math with a plain chatbot scored 48% higher during practice, and those with a version built to tutor scored 127% higher. On the exam that followed, taken without AI, the plain-chatbot group scored 17% below students who had practiced without it, and the tutor group showed no detectable advantage. Help that hands over answers can lift practice scores while weakening what students can do alone.")
n['src']=['mit_brain','iza_poorschools26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 (paper named, no "larger field
# trial" or "math", "no detectable exam advantage", closing limited to what the exam showed).
