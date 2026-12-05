# Applied 2026-12-05 (hour run): bodies for race rc1a1 and rc4a1, critic replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/race.json')); m={x['id']:x for x in t['nodes']}
a=m['rc1a1']; b=m['rc4a1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that the US can compete and stay careful, since limits on exporting advanced chips slowed China's ability to scale while US labs kept their safety programs.",
 "It says the chip limits may be backfiring. Some analysts, as a June 2026 National Review piece described, argue that the export limits pushed China to build its own chips. As one sign, DeepSeek's 2026 model was tuned to run on chips from the Chinese company Huawei. On this view, a policy meant to hold China back may be speeding up the independence it was meant to prevent.",
 "This shows that the export limits have costs that the first claim leaves out. It doesn't show that they have failed overall, or that competing and staying careful can't go together; that takes deliberate effort either way.",
]
b['body']=[
 "This reply answers the point that a lasting lead would come from the frontier, the US bet that JPMorgan's Center for Geopolitics described in May 2026, with the US ahead in frontier models and advanced computing.",
 "It says a lead in everyday use may matter more. Some analysts, such as Mathew Burrows of the Stimson Center, argue that the lasting advantage comes from how widely AI is used, and that China may be years ahead on that. The Center for Strategic and International Studies (CSIS) found the data mixed. A 2024 survey by the software firm SAS had 83% of Chinese organizations using generative AI against 65% of US ones, though the US was slightly ahead in full implementation. Microsoft's own estimate had 15.4% of working-age people in China using AI against 26.3% in the US.",
 "This shows that a lead in models and a lead in use can point in different directions. It doesn't show that China leads in use; CSIS concluded that it is unclear China has an advantage in adoption.",
]
open('data/threads/race.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: JPMorgan described the US bet rather than holding it; CSIS spelled out;
# "parent" jargon dropped; Microsoft's figure labelled as its own. None declined.
