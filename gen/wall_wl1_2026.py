# Applied Dec 2, 2026 (2025-source sweep: wall wl1 body adds a Feb 2026 critic preprint so the skeptic side isn't only 2025). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['ge_plateau26']={'title':'Ge, Bastani and Bastani (Penn): Are AI Capabilities Increasing Exponentially? A Competing Hypothesis (arXiv, Feb 2026)','url':'https://www.arxiv.org/pdf/2602.04836'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/wall.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['wl1']
n['body']=[
 "The skeptic's case is about the old recipe for progress: make models bigger and train them on more text. Critics say each step up now buys less, that good human-written text is running short, and that some big 2025 releases, such as GPT-5, brought only modest gains on benchmarks. Gary Marcus has argued this since 2022, and Yoshua Bengio has warned that the field could hit a wall nobody sees coming.",
 "A 2026 paper sharpens the statistical point. In a February preprint, Haosen Ge, Hamsa Bastani and Osbert Bastani of the University of Pennsylvania argued that METR's task-length data, often cited as proof of exponential growth, fits a curve that levels off just as well. Their S-shaped fit put the turning point in mid-2025, and they concluded a near-term plateau is plausible unless new breakthroughs arrive. They say their aim is to show how fragile exponential forecasts are, not to make a forecast of their own.",
 "The move claims that the recipe behind recent gains is weakening. It doesn't claim progress has stopped. The replies point to outside trackers that still show fast rises through late 2026, to new methods such as reasoning models and agents, and to AI that now helps with AI research.",
]
n['src']=['marcus_wall','wall_futurism','ge_plateau26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 7 of 8 (METR finding "not well
# supported", exact inflection date, "definitive forecast", the preprint predates METR's May 2026 data,
# AGI and training text, "climb continuing", replies listed with wl1b before the closing claim). Kept the
# verified PDF URL. Gary Marcus line reworded before review to match the Fortune column.
