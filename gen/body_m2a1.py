# Applied 2026-12-04 (hour run): body for meta m2a1, held back earlier the same day until its Pew figures were
# checked. Pew's Aug 18 2026 short read (McClain and Park; 3,488 US adults, June 2026) was read via fetch: the
# figures are for all US adults. Do not re-run.
import json
f='data/threads/meta.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['m2a1']
assert not m.get('body')
m['body']=[
 "This reply answers the claim that cars had the same four problems as AI and were regulated rather than refused. It accepts the comparison and says it doesn't count against critics, because rules, not a ban, are what it takes most critics to want.",
 "Its evidence is a Pew Research survey of 3,488 US adults in June 2026. 52% said the growing use of AI in daily life makes them more concerned than excited, up from 37% in 2021, and 37% said they were equally concerned and excited. Only 9% were more excited than concerned. Among adults under 30, a majority said they were more concerned than excited for the first time. On this reading, worry about AI is the mainstream view, and the call to refuse AI outright comes from a smaller, louder group.",
 "This shows that concern about AI is widespread and growing. It doesn't show what people want done about it: the survey asked about concern and excitement, not about rules or bans. That most critics want rules, and that the hard line is a loud minority, is the reply's interpretation, not something the survey measured.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: survey wording kept exact, "most critics want
# rules" labelled as the reply's reading, removed "smaller, louder group", exact figures in the summary. Not done
# (in leads): the title and the summary's "loud online minority" line, which the survey doesn't support; the
# coherence audit already proposed reframing m2a1. The reviewer's placement concern was a misreading of key order.
# Follow-up (same day): reworded three "X, not Y" constructions that check.js flagged.
