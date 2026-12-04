# Applied 2026-12-04 (branching run): second reply under fakes d1 ("the election fear hasn't materialized"),
# so the branch forks: d1a (elections were never the main harm) and d1b (fakes hurt reputations even when
# spotted). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['hameleers_deepfake26']={'title':'PsyPost: Deepfake videos degrade political reputations even when viewers realize they are fake (May 2026; on Hameleers et al., Communication Research)','url':'https://www.psypost.org/deepfake-videos-degrade-political-reputations-even-when-viewers-realize-they-are/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/fakes.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
d1b={'id':'d1b','w':'c','s':2,
 't':'A fake can hurt a candidate even when people see through it',
 'x':"Changing minds about issues is hard, but damaging a person is easier. In a 2026 study of over 3,000 Americans and Dutch adults, deepfake videos lowered views of the targeted politicians even though viewers found them far less believable than real footage, and fact-checks didn't undo the damage.",
 'src':['hameleers_deepfake26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that the election fear hasn't materialized because AI's measurable effect on elections was small and changing many minds at once is hard. It says that measure misses a narrower harm: a fake doesn't have to be believed, or change anyone's politics, to hurt the person in it.",
 "Its evidence is an experiment by Michael Hameleers and colleagues, published in Communication Research in 2026 and run over a week in 2021 with more than 3,000 adults in the United States and the Netherlands. Participants saw deepfake videos of a politician in each country, Nancy Pelosi and a Dutch party leader, appearing to voice extreme or contradictory views. They rated the videos far less believable than real footage. Yet their opinion of the politician still fell, most of all among the politician's own supporters, and seeing the video twice deepened the drop for the US group. Fact-checks made people even less likely to think the videos were real but did not restore the politicians' standing. The fakes did not shift people's wider political views.",
 "This shows a real harm that vote counts can miss. It also supports part of the parent: the damage had largely faded by the end of the week, it was measured in an experiment, not a live campaign, and the authors call for tests during real elections. It doesn't show that deepfakes have changed an election result."],
 'cx':'Whether short-lived damage to a targeted candidate is a serious threat to elections, or a cost that fades before votes are cast.',
 'tk':'The study finds a real effect on how candidates are seen, but it faded within a week in the lab. Timing a fake just before a vote is the scenario it leaves open.',
 'kind':'prediction','n':[]}
by['d1']['n'].append('d1b')
i=[x['id'] for x in N].index('d1a1a'); N.insert(i+1,d1b)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in d1b['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 5 of 7 (no "easier" comparison; Buma
# named; three close paraphrases reworded). Not applied: dropping "2026" (PsyPost, May 2026, calls it a new
# study in Communication Research). Follow-up commit: authors named by surname as the source gives them.
