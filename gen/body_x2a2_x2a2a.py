# Applied 2026-12-05 (hour run): bodies for xrisk x2a2 and x2a2a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/xrisk.json')); m={x['id']:x for x in t['nodes']}
a=m['x2a2']; b=m['x2a2a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that a 5% chance of extinction is enormous, since nobody would board a plane with a 5% chance of crashing.",
 "It says the comparison leaves out the cost of not building. The philosopher Nick Bostrom argues in a January 2026 working paper that building superintelligence is less like Russian roulette and more like risky surgery for a fatal illness: about 170,000 people die every day of disease, aging and other causes. Under what he calls conservative assumptions, building it raises the life expectancy of people alive now as long as the chance of AI wiping out humanity is below 97%.",
 "This shows that the risk of building has to be weighed against the deaths that continue without it. It doesn't show that building is the right choice; the answer depends on whose lives are counted, which is what the reply below takes up.",
]
b['body']=[
 "This reply answers Nick Bostrom's argument that building superintelligence raises the life expectancy of people alive now unless the chance of disaster is above 97%.",
 "It says that result depends on who is counted. Bostrom's 2026 model deliberately counts only people alive today, and the paper is open about that choice. His own 2003 paper, Astronomical Waste, found that, counting future generations, even very long delays could in theory be worth it if they lower the risk. The 2026 paper also describes Eliezer Yudkowsky and Nate Soares as seeing near-certain doom; they call for a global ban.",
 "This shows that the 97% threshold rests on a choice about whose lives count, not only on the risk itself. It doesn't show which choice is right, or how high the risk really is.",
]
open('data/threads/xrisk.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: the 2003 paper named. Declined: dropping the global-ban clause (Yudkowsky and
# Soares call for an international ban in their 2025 book). The missing source entry for the 2003 paper goes to leads.
