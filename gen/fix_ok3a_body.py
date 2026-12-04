# Applied 2026-12-04 (hour run): ok3a body, "Some use AI" -> "Some artists use AI" after a reviewer cut left the subject unclear.
import json
f='data/threads/okay.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
b=m['ok3a']['body']; assert b[1].startswith("Some use AI")
b[1]="Some artists use AI"+b[1][len("Some use AI"):]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
