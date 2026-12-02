# Applied Dec 2, 2026 (xrisk depth: x1 body and sources). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['lecun_mittr']={'title':"MIT Technology Review: Yann LeCun's new venture is a contrarian bet against large language models (Jan 2026)",'url':'https://www.technologyreview.com/2026/01/22/1131661/yann-lecuns-new-venture-ami-labs/454/'}
S['apple_illusion']={'title':'Shojaee et al. (Apple): The Illusion of Thinking, reasoning models and problem complexity (June 2025)','url':'https://machinelearning.apple.com/research/illusion-of-thinking'}
S['illusion_rethink']={'title':'Dellibarda Varela et al.: Rethinking the Illusion of Thinking (arXiv, July 2025)','url':'https://www.arxiv.org/abs/2507.01231'}
S['bulletin_doom']={'title':'Bulletin of the Atomic Scientists: How the bad science of AI doomerism is good for big business (Sept 2026)','url':'https://thebulletin.org/2026/09/how-the-bad-science-of-ai-doomerism-is-good-for-big-business/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/xrisk.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['x1']
n['body']=[
 "The skeptic's point is that the extinction scenario needs systems that pursue goals of their own and outthink people across the board, and nothing yet shows how today's chatbots become that.",
 "Some prominent researchers make this case. Yann LeCun, a Turing Award winner who left Meta to start his own lab, told MIT Technology Review in January 2026 that the idea that scaling up language models will reach human-level intelligence is false, and that major conceptual breakthroughs must come first. At Davos the same month, Google DeepMind's Demis Hassabis called current systems nowhere near human-level general intelligence. Apple researchers reported in 2025 that reasoning models' accuracy fell to zero on puzzles past a certain difficulty, and that they put in less reasoning effort as problems got harder; a later replication traced the failures partly to output limits and partly to genuine reasoning limits.",
 "The second half of the move is about incentives. Critics quoted by the Bulletin of the Atomic Scientists in September 2026 argue that, with no established path to superhuman AI, extinction odds have no scientific basis, and that doom talk helps AI companies by making their products sound powerful.",
 "The move is rated weak because the reply below shows capabilities rising fast on named tests. It also doesn't show the leap can't happen: LeCun himself expects human-level AI eventually, just not from language models alone.",
]
n['src']=['lecun_mittr','agi_davos','apple_illusion','illusion_rethink','bulletin_doom']
n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))

# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): Apple finding stated as
# "collapsed" with effort falling past a point, replication summarized as "not purely" output limits,
# LeCun and Bulletin lines reworded away from source wording, Amodei's bullish Davos forecast added
# beside Hassabis for even treatment, trimmed.
# Owner note mid-run (Dec 2, 00:22): 2025 sources may be outdated given 2026's pace. Apple 2025 result
# now names the early-2025 models tested and says they're over a year old; effort detail dropped for length.
