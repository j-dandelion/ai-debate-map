# Applied 2026-12-05 (hour run): opening body for wall wl0, from search excerpts of METR's Q4 2026 capability
# update (Nov 20 2026) and the Stanford AI Index 2026 report. Do not re-run.
import json
S=json.load(open('data/sources.json'))
new={
 'metr_q4_26':{"title":"METR: AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure (Nov 2026)","url":"https://metr.org/blog/2026-11-20-q4-2026-capability-update/"},
 'aiindex_2026':{"title":"Stanford HAI: The 2026 AI Index Report","url":"https://hai.stanford.edu/ai-index/2026"},
}
for k,v in new.items():
    assert k not in S and all(v['url']!=x['url'] for x in S.values()); S[k]=v
t=json.load(open('data/threads/wall.json')); m={x['id']:x for x in t['nodes']}
w=m['wl0']; assert not w.get('body') and not w.get('src')
w['src']=['metr_q4_26','aiindex_2026']
w['body']=[
 "This opening asks whether AI progress is slowing to a stop. 'Hitting a wall' can mean three different things: the best systems stop getting better, they stop getting reliable enough to use, or the money, chips and power run out.",
 "On the first meaning, two major measures from late 2026 still point up. METR, a nonprofit that tests AI systems, reported in November 2026 that the length of task the best public models can finish half the time keeps doubling roughly every 3.6 months. A separate METR index showed no strong overall speed-up or slowdown. Coverage of the report noted weaker results on tasks that call for judgment, such as open-ended research, than on tasks with a clear right answer. Stanford's 2026 AI Index said capability is not plateauing, but warned that some widely used tests are unreliable: a review found invalid questions in 2% to 42% of items, depending on the test.",
 "This shows that measured capability is still climbing quickly. It doesn't settle the other two meanings, reliability and cost, or whether the measures capture real-world usefulness, which the replies below argue over.",
]
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
open('data/threads/wall.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in w['body']))
# Reviewer fixes applied: 1-4. Declined 5 (interval) for plain language, and 6: the critics' case is carried by wl1 and wl5 directly below.
