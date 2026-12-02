# Applied Dec 2, 2026 (2025-source sweep: slop sp0 body with Pew's Aug 2026 web sample). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['pew_aiweb26']={'title':'Pew Research Center: How much of the internet is written with AI? (Aug 2026)','url':'https://www.pewresearch.org/internet/2026/08/20/how-much-of-the-internet-is-written-with-ai/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slop.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['sp0']
n['body']=[
 "The complaint is about volume and cost. Generators make passable articles, videos and images for almost nothing, so people chasing clicks can publish far more than any writer or artist, and the work of real people gets harder to find.",
 "A 2026 measurement shows the spread. Pew Research Center ran a detection model over a random sample of English-language pages and found that about one in ten pages collected in July 2026 showed significant signs of AI authorship, and over a third of pages published since ChatGPT's release. On .com sites the share rose from about 1% in mid-2022 to over 9% by January 2026, while .edu and .gov sites stayed near 1%. Pew notes that detectors can misjudge single pages and are more reliable across large samples.",
 "The word caught on too: Merriam-Webster named 'slop' its word of the year for 2025.",
 "The move claims that AI-made filler is crowding out human work. The replies test that from several sides: whether readers actually see it, whether feeds push it anyway, whether AI summaries hurt the human sites that do rank, and whether junk content is new at all.",
]
n['src']=['mw_slop','pew_aiweb26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 6 of 7 (10,000-page sample and
# its older-pages caveat, 1.1%, .edu/.gov "rose far less", "either direction", unsourced cost wording
# softened, closing says what the move doesn't claim). The JSON note was a diff artifact; check.js parses it.
