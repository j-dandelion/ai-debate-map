# Applied 2026-12-04 (hour run): body for accessibility ac0, the opening, which had none; adds two 2026 studies
# (both CHI '26, read via fetch) next to the 2024 Be My AI study. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['chi26_diary_blv']={"title":"Gonzalez Penuela et al. (Cornell): How multimodal LLMs support access to visual information, a diary study with blind and low vision people (CHI 2026)","url":"https://arxiv.org/html/2602.13469v2"}
S['chi26_sayitmyway']={"title":"Zamiri Zeraati et al. (Maryland): Say it my way, control in conversational visual question answering with blind users (CHI 2026)","url":"https://www.arxiv.org/pdf/2602.16930"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/accessibility.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['ac0']
assert not m.get('body')
m['src']=m['src']+['chi26_diary_blv','chi26_sayitmyway']
m['body']=[
 "This opening argues that AI is one of the biggest gains in years for people with disabilities, and blind and low-vision people are its clearest example. Apps that describe a photo on demand let them read mail, check labels and describe their surroundings without waiting for a human volunteer.",
 "Two studies presented at the CHI 2026 conference looked at this in daily life. In a Maryland study, 11 blind participants used Be My AI, the AI feature of the Be My Eyes app, for 10 days. They valued the near-instant answers compared with waiting for a volunteer, and rated 83% of their 418 interactions successful. In a two-week Cornell diary study, 20 blind and low-vision people used an app built on GPT-4o to read labels, identify products and describe scenes, mostly at home. They rated it fairly satisfying and trustworthy, and its first photo descriptions were accurate, with 92% containing no invented details.",
 "This shows that people who rely on these tools find them useful for everyday tasks. It doesn't show they are reliable enough to trust alone. In the Cornell study, about one answer in five to follow-up questions was wrong, and one participant was told there was no mold on cheese that had mold. Both studies were small and drew experienced users. The replies argue that the AI still makes mistakes and that cheap AI help could become an excuse to cut human support.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: dropped unsourced superlatives, the Maryland
# figure stated as users' ratings, the Cornell ratings and both 22% figures given separately, "visible blue mold",
# expert users only for Cornell, ends on what it shows. Declined for now (in leads): lowering ac0 from strong to
# solid and retitling it; ratings changes go through the re-rating pass, and the title matches the debate name.
