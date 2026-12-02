# Applied Dec 2, 2026 (lead from this run: source voice actors for art a0 with NAVA's 2026 survey). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['nava_survey26']={'title':'National Association of Voice Actors: 2026 State of Voiceover Survey, part 3 (AI)','url':'https://navavoices.org/vo-survey-2026/voiceover-survey-2026-part-3-ai'}
S['edna_nava26']={'title':'Enterprise DNA (via GlobeNewswire/NAVA): Voice actors head to DC as AI job losses hit 21 percent (2026)','url':'https://enterprisedna.co/resources/news/nava-voice-actors-washington-ai-creative-economy-2026'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/art.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['a0']
n['x']="Illustrators, writers, translators and voice actors are losing paid work to cheap generated content."
b=n['body']
b[1]=b[1]+" In the National Association of Voice Actors' 2026 survey of 1,379 performers, 21% said they had knowingly lost a job to a synthetic voice in the past year, up from 14% a year earlier."
b[2]="Each has limits. The platform study counts job posts, not earnings, and found the posts left in exposed fields tended to be harder and better paid, with more freelancers competing for each. The Society of Authors survey drew 787 responses from about 12,500 people invited, and both it and the voice actors' association lobby government on AI."
n['src']=['mgmtsci','freelance','soa_survey24','soa_lithub','nava_survey26','edna_nava26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in b))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 4 of 6 in full and 1 in part (NAVA
# labeled as an advocacy group and reworded, "members and others", "cheap" dropped from the summary,
# trimmed; why line now says "reported" and names the peer-reviewed study). Kept strong: a peer-reviewed
# platform study plus three surveys across fields meets the scope test for the narrowed claim. JSON note was a
# diff artifact.
