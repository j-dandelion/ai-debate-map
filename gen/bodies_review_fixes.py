import json
S=json.load(open('data/sources.json'))
S["ballard_ross"]={"title":"Ballard Spahr: Third Circuit addresses fair use in AI training but leaves generative AI questions unresolved (Oct 2026)","url":"https://www.ballardspahr.com/insights/alerts-and-articles/2026/10/third-circuit-addresses-fair-use-in-ai-training-but-leaves-generative-ai-questions-unresolved"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
def load(th):
    f=f'data/threads/{th}.json'; t=json.load(open(f)); return f,t,{n['id']:n for n in t['nodes']}
def save(f,t): json.dump(t,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
def rep(n,i,old,new):
    assert old in n['body'][i],(n['id'],i,old); n['body'][i]=n['body'][i].replace(old,new)
# copy
f,t,D=load('copy')
c=D['c0']
rep(c,0,"as of January 2026","as of its year-end 2025 review")
rep(c,1,"Counts of lawsuits show how many owners object, not who is legally right; courts have so far split on parts of the question, which the replies lay out.","Counts of lawsuits show how many owners object, not who is legally right. The replies lay out what courts have decided so far.")
c=D['c1']
rep(c,0,"described the use as 'exceedingly' transformative","described the use as 'exceedingly' transformative") if False else None
rep(c,0,"also found the training fair use but was narrow and rested on the plaintiffs' lack of evidence, with the court discussing market-substitution harm.","also found the training fair use, but the Copyright Alliance describes that ruling as narrow and resting on the plaintiffs' lack of evidence.")
c['body'][1]="The rulings are not uniform. In Thomson Reuters v. Ross, a district court rejected a fair-use defense, and on September 29, 2026 the Third Circuit affirmed, in what law firms describe as the first federal appellate decision on fair use in AI training. Ross's tool was a legal-search product, not a generative model, and the opinion does not decide whether training a generative model on books or other expressive works is fair use. As of early 2026 the Copyright Alliance expected further fair-use decisions in other pending cases no earlier than summer 2026; this review did not check whether they have since issued."
rep(c,2,"is accurate for two district-court rulings and incomplete as a statement of the law.","is accurate for two district-court rulings on generative models; the one appellate ruling so far went the other way on a non-generative tool, so it is incomplete as a statement of the law.")
c['src']=list(dict.fromkeys(c.get('src',[])+['lawsuits','ballard_ross']))
c=D['c3']
c['body'][0]=c['body'][0].replace(", a settlement and opt-in licensing deal between Warner Music Group and Udio (November 19),",", a settlement between Warner Music Group and Udio (November 19),")
rep(c,1,"about $3,000 for each of roughly 482,460 books downloaded from shadow libraries, announced in September 2025 and given final approval on July 20, 2026 by Judge Araceli Martínez-Olguín, according to The Next Web.","about $3,000 for each of 482,460 books downloaded from shadow libraries (per the Copyright Alliance), announced in September 2025 and given final approval on July 20, 2026 by Judge Araceli Martínez-Olguín (per The Next Web).")
c['src']=list(dict.fromkeys(c.get('src',[])+['lawsuits','bartz']))
save(f,t)
# jobs
f,t,D=load('jobs')
c=D['j0']
rep(c,2,"A Lightcast economist told HRD America that stories of AI replacing workers en masse are not showing up in the labor data, though the article gives no figures for that claim. Andy Challenger doesn't dispute the counts and suggests asking employees directly.","Lightcast economist Elena Magrini told HRD America 'we are not seeing that in the labor data' about stories of AI replacing workers en masse, though the article gives no figures for that claim. Andy Challenger, the firm's chief revenue officer, said the gold standard for measuring AI's effect on staff is asking employees directly.")
rep(c,1,"AI citations peaked at 38,579 in May, about 40% of that month's cuts, and fell to 1,265 in October.","AI citations were 38,579 in May, about 40% of that month's cuts, and fell to 1,265 in October, under 3% of that month's cuts and the lowest monthly count of the year.")
c=D['j3']
rep(c,1,"So the finding supports 'helps more than it replaces' for people already in a job and is less comfortable for people trying to enter one.","So the finding is consistent with 'helps more than it replaces' for experienced workers, though it shows no direct benefit, and is less comfortable for people trying to enter a job.")
rep(c,2,"the gaps shrink when education is accounted for,","the gaps shrink when education is accounted for, the estimates are larger in the ADP sample than in national survey benchmarks,")
c=D['j1a']
rep(c,2,"The work is US-only and described by Autor as a starting point.","The data are from the US only, and the article says the methods can be further refined.")
c=D['j1']
rep(c,1,"but consumer demand creates much of the rest, for example tattooers and personal health-care aides for an aging population.","but consumer wants and needs also generate new occupations, such as tattooers, and an aging population creates personal health-care aides.")
rep(c,2,"and the effects of AI on work are unclear.","and MIT News describes the effects of AI on work as unclear.")
save(f,t)
# meta
f,t,D=load('meta')
c=D['m1']
rep(c,0,"The evidence offered is from AI art. Researchers at ETH Zurich (Ionela Bara and colleagues) ran three experiments of 100 participants each. In the first, people who read a short explanation of how an image generator is trained and works judged its images less morally acceptable than people who saw them with no context, especially where money or acclaim was involved. Their aesthetic ratings did not change.","The evidence offered is from AI art, as described in a Scientific American piece by the researcher Ionela Bara, not independent reporting. Researchers at ETH Zurich ran three experiments of 100 participants each. In the first, people rated 40 Impressionist-style images made with DALL-E 3. Those who read a short explanation of how an image generator is trained and works judged it less morally acceptable to make and profit from such images than people who saw them with no context, especially where money or acclaim was involved. Their aesthetic ratings did not change.")
rep(c,1,"The authors note that transparency about how AI art is made may invite criticism, though they suggest it could also build credibility.","The author suggests that transparency about how AI art is made may invite criticism but could also build credibility.")
c=D['m4']
rep(c,1,"so the claim that views are splitting along party lines isn't supported by it and needs a separate source.","so the claim that views are splitting along party lines isn't supported by what was checked here. Pew's page links to a separate Pew report on Democrats and Republicans and jobs, which was not checked.")
c=D['m0']
rep(c,1,"which the authors read as moral intuition rather than on a weighing of outcomes.","which the authors read as moral intuition rather than on a weighing of outcomes") if False else None
c['body'][1]=c['body'][1].replace("which the authors read as moral intuition.","which the authors read as moral intuition, which is not the same thing as fear.")
save(f,t)
