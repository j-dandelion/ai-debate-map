# Applied 2026-12-04: wording sweep after the owner found the inevit opening hard to follow. Titles (and a few
# summary phrases) that were vague, jargon-heavy or leaned on a quote the reader hadn't seen. Do not re-run.
import json
T={
 ('meta','m0'):("The hard line is mostly emotion","The hard line against AI is mostly emotion"),
 ('meta','m2a'):("Accepted technologies had all four too","Cars had the same four problems, and were regulated instead"),
 ('copy','c2a'):("Scale and replacement change things","Unlike an artist, a model can compete with all its sources at once"),
 ('copy','c3'):("The dispute is being settled by deals instead of being treated as theft","Licensing deals suggest it's a contract question, not theft"),
 ('copy','c4'):("The disputed works matter less than 'built on stolen work' implies","Models trained only on openly licensed text were competitive with older ones"),
 ('training','tn1'):("Scale and replacement change it","Unlike a person, a model can absorb millions of works and compete on demand"),
 ('energy','e1a1a'):("'Could save' is carrying a lot","The projected savings depend on overcoming adoption barriers"),
 ('slop','sp2a1a'):("Replacing human data causes collapse, and adding to it does not","A follow-up found no decline when AI text is added to human text"),
 ('wall','wl1b1'):("The ruler may run out before the progress does","The tests may max out before progress stops"),
 ('wall','wl1b1a'):("The estimate held without the saturated benchmarks","The speed-up estimate held after dropping tests scored above 85%"),
 ('agents','aq2a1'):("A ruling about words isn't a ruling about actions","A case about a chatbot's words doesn't settle who pays for an agent's actions"),
 ('rsi','ri2b'):("Models of research still allow a runaway","Bottlenecks don't rule out a runaway speed-up"),
 ('mathai','mr5b1'):("Here the checked statement came from Mathlib instead of from the proof","Here the statement was checked against the shared math library's definition"),
 ('skills','s0b'):("Built to give hints, a chatbot avoided the loss","A hints-only chatbot didn't lower later exam scores"),
 ('faith','fa1'):("The encyclical asks for guardrails without calling for a rejection","The Pope's letter on AI asks for guardrails, not rejection"),
 ('inevit','in3'):("The framing is not neutral","Calling AI inevitable is useful to the companies selling it"),
 ('inevit','in1b1'):("The dilemma isn't a counsel of despair","Collingridge's dilemma doesn't mean giving up"),
 ('race','rc3a1'):("The gap in values doesn't settle whether speed is what protects them","The values gap doesn't show that speed is what protects democracy"),
}
X={('faith','fa1'):("The encyclical calls for","The encyclical, a formal teaching letter from the Pope, calls for")}
for (f,i),(a,b) in T.items():
  p=f'data/threads/{f}.json'; t=json.load(open(p)); m={x['id']:x for x in t['nodes']}[i]
  assert m['t']==a,(f,i,m['t']); m['t']=b
  if (f,i) in X:
    xa,xb=X[(f,i)]; assert m['x'].count(xa)==1; m['x']=m['x'].replace(xa,xb)
  open(p,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
p='data/threads/wall.json'; s2=open(p).read(); a='This reply answers the claim that the ruler may run out before the progress does.'
assert s2.count(a)==1; open(p,'w').write(s2.replace(a,'This reply answers the claim that the tests may max out before progress stops.'))
print('ok',len(T))
# Reviewer fixes folded in before applying (Haiku review, Dec 4, 2026): 14 of 15 titles adjusted to match their
# summaries (no "every", "suggest" for c3, "competitive", one follow-up study, tests above 85%, statement vs
# library definition, exam scores, "useful to", Collingridge named, rc3a1 subject made explicit). Declined: renaming
# the meta opening, which matches its debate name like every other opening. wl1b1a's body quoted the old title.
