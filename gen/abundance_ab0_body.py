# Applied Dec 2, 2026 (abundance depth: ab0 body and sources). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['amodei_mlg']={'title':'Dario Amodei (Anthropic CEO): Machines of Loving Grace (Oct 2024)','url':'https://www.darioamodei.com/essay/machines-of-loving-grace'}
S['altman_ia_axios']={'title':"Axios: Altman's hazy AI utopia, on his essay The Intelligence Age (Sept 2024)",'url':'https://www.axios.com/2024/09/25/openai-sam-altman-ai-intelligence-age'}
S['hassabis_fortune26']={'title':'Fortune: Hassabis predicts an AI renaissance and radical abundance (Feb 2026)','url':'https://fortune.com/2026/02/11/demis-hassabis-nobel-google-deepmind-predicts-ai-renaissance-radical-abundance/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/abundance.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['ab0']['body']=[
 "The argument borrows from history. Machines made physical goods cheap, and over time living standards rose almost everywhere. If AI does the same for thinking work, such as diagnosis, legal advice, software and research, then services that are scarce and expensive today could become cheap and plentiful, and faster science could bring new medicines and energy sources.",
 "The boldest versions come from the heads of the three biggest labs, who all sell AI. In an October 2024 essay, Anthropic's Dario Amodei guessed that AI-driven biology could fit 50 to 100 years of progress into 5 to 10. Weeks earlier, OpenAI's Sam Altman wrote in The Intelligence Age that AI could bring shared prosperity on a scale hard to imagine, while granting that without enough computing power it could end up mostly a tool for the rich. In February 2026, Google DeepMind's Demis Hassabis told Fortune he expects radical abundance and a new golden age of discovery within 10 to 15 years.",
 "These are forecasts from people with a stake in them, not measurements. Amodei's essay itself warns that AI companies praising AI's benefits can sound like propagandists.",
 "The move claims that cheaper thinking work could raise everyone's living standards. It doesn't say how soon, or show that the gains will be shared. The replies question both: one says serious economic estimates are far smaller, and the other asks who will capture the gains.",
]
D['ab0']['src']=['amodei_mlg','altman_ia_axios','hassabis_fortune26']
D['ab0']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): "predicted" (Amodei's own word),
# Altman dated Sept 2024 and his infrastructure condition restored, labs named instead of ranked, the
# credibility caveat applied to all three labs and reworded, Hassabis quote placed on the Fortune podcast,
# "much more modest", unsourced examples trimmed. Kept the industrialization framing (ab2 grants it).
