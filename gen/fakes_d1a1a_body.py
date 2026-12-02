# Applied 2026-12-02: body for fakes d1a1a (Consumer Reports 2025 voice-cloning assessment; Surfshark Nov 2026).
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['cr_voiceclone']={'title':'Consumer Reports: Assessment of AI voice cloning products (Mar 2025)','url':'https://www.consumerreports.org/media-room/press-releases/2025/03/consumer-reports-assessment-of-ai-voice-cloning-products'}
S['register_voiceclone']={'title':'The Register: Consumer Reports calls out slapdash AI voice-cloning safeguards (Mar 2025)','url':'https://www.theregister.com/2025/03/10/ai_voice_cloning_safeguards/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/fakes.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['d1a1a']
n['body']=[
"This reply answers the claim that fraud existed before AI and deepfakes are just a new tool for an old crime. It agrees the crime is old and says the cost is what changed: a convincing copy of a boss's or a child's voice used to be beyond small-time scammers, and making a harm cheap and easy to repeat is a real change.",
"Consumer Reports tested six popular voice-cloning products in 2025 and found that four of them, including ElevenLabs, let testers clone a voice from publicly available audio with no meaningful check that the speaker had agreed; only Descript and Resemble AI had stronger safeguards. Many such tools need only a short clip of someone speaking.",
"The scale has grown with it. Surfshark, a VPN company that compiles publicly reported cases, counted 768 fraud incidents involving deepfakes from 2020 to September 2026, with an estimated $3.91 billion lost, and more incidents in each quarter of 2026 than in the same quarter of 2025.",
"The reply shows cheap tools make an old crime easier to commit widely. It doesn't show how much of today's fraud would happen anyway without them.",
]
n['src']=n.get('src',[])+['cr_voiceclone','register_voiceclone','surfshark_nov26_origins','surfshark_nov26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']), n['src'])
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): both.
