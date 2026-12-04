# Applied 2026-12-04 (hour run): bodies for jobs j1b1 and never n6a1, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
fj='data/threads/jobs.json'; tj=json.load(open(fj)); mj={x['id']:x for x in tj['nodes']}['j1b1']
fn='data/threads/never.json'; tn=json.load(open(fn)); mn={x['id']:x for x in tn['nodes']}['n6a1']
assert not mj.get('body') and not mn.get('body')
mj['body']=[
 "This reply answers the worry that the new jobs technology creates could be automated too, leaving people where horses ended up once engines could do all their work. It says the comparison breaks down because people, unlike horses, are also customers.",
 "Horses only supplied muscle. When engines replaced it, nothing about horses created demand for new kinds of horse work. People have wants of their own and spend what they earn, and that spending creates new work, often in jobs nobody had imagined. A 2024 World Economic Forum essay makes this argument for why AI won't lead to a world without work.",
 "This shows a real difference between people and horses. It doesn't show that new work will appear fast enough, pay as well, or go to the people who lost the old jobs. And if AI can do the new work too, spending alone doesn't guarantee that people do it. The source is an essay making an argument, not a study measuring an outcome.",
]
mn['body']=[
 "This reply answers the point that the farmer owned the tractor, while many workers replaced by AI own nothing that replaces them. It grants that and looks at the longer record: farm workers lost those jobs, and the economy still came out ahead.",
 "Farms employed close to half of US workers around 1900 and about 2% today, according to the US Department of Agriculture's history of 20th-century farming and later reporting. Machines let a small share of the old workforce feed everyone. Over the same century, living standards rose for nearly everyone, and people who left farm work, or their children, moved into other jobs.",
 "This shows that mechanization's long-run record is strongly positive, even though displacement was real. It doesn't show the transition was easy for the people who lived through it, or that AI will follow the same path and pace. The farm shift took most of a century, and much of the gain went to later generations rather than to the workers who were displaced.",
]
open(fj,'w').write(json.dumps(tj,indent=1,ensure_ascii=False)+'\n')
open(fn,'w').write(json.dumps(tn,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in x['body']) for x in (mj,mn)])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: removed claims beyond the summaries (horse work,
# jobs nobody imagined, "came out ahead", workers moving into other jobs, gains to later generations), named the two
# sources. Declined for now (in leads): retitling n6a1.
