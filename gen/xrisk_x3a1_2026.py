# Applied 2026-12-02 (2025-source sweep): x3a1 notes that the Sept 2026 Call for Control asks to explore a body
# that could check compliance, and the Oct 2026 follow-up. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['control_call_followup']={'title':'Government of Norway: Joint statement by Stubb and Støre on following up the call for control of frontier AI models (Oct 28, 2026)','url':'https://www.regjeringen.no/en/whats-new/joint-statement-how-to-follow-up-the-call-for-control-over-development-of-frontier-ai-models/id3186489/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/xrisk.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['x3a1']
n['body'].insert(2,"The 2026 government call raised the same question rather than answering it. It asked UN members to explore an international body that could check compliance, but set none up, and the United States and China stayed out. At a follow-up meeting in October 2026, Finland's president and Norway's prime minister said more countries were joining and that the aim was to find realistic paths forward.")
n['src']=n['src']+['control_call_2026','control_call_followup']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']), n['src'])
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 3 ("neither ... signed it", which
# Al Jazeera's report supports; follow-up wording reworded; "without creating one").
