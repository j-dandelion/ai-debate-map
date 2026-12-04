# Applied 2026-12-04 (hour run): bodies for energy e4a and jobs j1b, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
fe='data/threads/energy.json'; te=json.load(open(fe)); me={x['id']:x for x in te['nodes']}['e4a']
fj='data/threads/jobs.json'; tj=json.load(open(fj)); mj={x['id']:x for x in tj['nodes']}['j1b']
assert not me.get('body') and not mj.get('body')
me['body']=[
 "This reply answers the claim that big tech is buying record amounts of clean power. It doesn't dispute the purchases. It says the companies' total emissions are still going up, so the purchases aren't keeping pace with the build-out.",
 "Google reported that its greenhouse gas emissions, on its own 'ambition-based' count, rose 18% in 2025, its largest annual increase. Microsoft reported a 25% rise in its 2025 fiscal year, and says part of that came from pausing its use of some renewable-energy certificates. Google's average share of carbon-free electricity, matched hour by hour, slipped from 66% to 65%, and its sustainability chief wrote that its AI build-out is outpacing the grid's shift to clean power. All of these are the companies' own figures.",
 "This shows that clean-power deals haven't stopped emissions from rising at two of the largest builders. It doesn't show where the rise comes from: the next reply argues that electricity-related emissions fell, and that most of the increase came from building data centers and making hardware.",
]
mj['body']=[
 "This reply answers the claim that technology always creates more jobs. It asks what happens if the new jobs can be automated too, which would break the pattern the claim relies on.",
 "It draws on a warning from the economist Wassily Leontief in 1983: people could go the way of horses, whose work vanished once engines could do all of it. The reply pairs that warning with a current estimate. Goldman Sachs, as reported by Fortune in January 2026, estimates that about a quarter of work hours could be automated by AI.",
 "This shows a reason the past pattern might not hold, if AI can do new work as well as old. It doesn't show that it will: a quarter of work hours being automatable is not the same as a quarter of jobs disappearing, and the estimate comes from a bank's model. The next reply argues that people, unlike horses, are also customers whose spending creates new work.",
]
open(fe,'w').write(json.dumps(te,indent=1,ensure_ascii=False)+'\n')
open(fj,'w').write(json.dumps(tj,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m['body']) for m in (me,mj)])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: "own emissions counts" rather than "total", no
# keeping-pace inference, named Google and Microsoft, Google's figures attributed, "comes from Goldman Sachs".
