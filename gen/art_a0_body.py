# Applied Dec 2, 2026 (art depth: a0 body, Society of Authors source). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['soa_survey24']={'title':'European Writers’ Council: Society of Authors survey, a third of translators and a quarter of illustrators losing work to AI (2024)','url':'https://europeanwriterscouncil.eu/soa-survey-uk-ai-2024/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/art.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['a0']['body']=[
 "The claim is about money, not about whether machines can make art. Paid creative work has long been held up by many small jobs: a book cover, a product description, a translated manual, an advert voice-over. Generators now produce passable versions of these in seconds, so clients who once hired a person can skip the hire.",
 "Two kinds of evidence back it. A study in Management Science tracked a large global freelancing platform and found that, within eight months of ChatGPT's release, posts for writing and coding jobs open to automation fell 21% compared with manual-skill jobs; after image generators arrived, posts for image-making jobs fell 17%. A January 2024 survey by the UK's Society of Authors, with 787 responses, found that 26% of illustrators and 36% of translators said they had already lost work to generative AI, and over a third of illustrators and about four in ten translators said their income had dropped because of it.",
 "Both have limits. The platform study counts job posts rather than earnings, and it found the remaining posts in exposed fields were more complex and better paid. The survey reports what members say happened to them, from a union campaigning on the issue.",
 "The move claims that losses are already happening in several fields. It doesn't claim all creative work is disappearing. The replies argue that new media have always shifted work rather than ended it, that the tools open creativity to more people, and that markets owe no one a career.",
]
D['a0']['src']=['mgmtsci','freelance','soa_survey24']
D['a0']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): dropped unsourced history and
# client-behaviour lines, "relative to" manual-skill jobs, reworded lost-work line, income figures now
# from LitHub's report (new source soa_lithub), survey size and SoA lobbying stated, competition finding
# added, reply summary narrowed. Strength: kept strong but narrowed the summary to the fields the
# evidence covers (voice actors removed; lead added to source them), so the scope test holds.
