# Applied 2026-12-04 (rebalance run): defender reply under meta m4a2 ("young adults use it most and worry
# most"): m4a2a, users judge chatbots' effect on their own work and learning mostly helpful. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['pew_ai_jun26_age']={'title':'Pew Research Center: How opinions and use of AI differ by age (June 2026; part of Americans and AI 2026)','url':'https://www.pewresearch.org/internet/2026/06/17/how-opinions-and-use-of-ai-differ-by-age/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/meta.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'m4a2a','w':'d','s':2,
 't':'Users say it helps them, even when they worry about society',
 'x':"Worry about society isn't a verdict on the tools. In the same 2026 Pew survey, 30% of US adults said chatbots help their productivity and 5% said they hurt it; for how informed they are, 28% said help and 5% hurt. Nearly all who answered were users, since half of adults use chatbots.",
 'src':['pew_ai_jun26','pew_ai_jun26_age'],'checked':'2026-12',
 'body':[
 "This reply answers the point that young adults use AI the most and also worry the most, which suggests familiarity breeds concern rather than enthusiasm. It says the survey asks two different questions: what AI will do to society, and what using chatbots does for the person using them. On the second, the answers lean clearly toward help.",
 "Pew surveyed 5,119 US adults in February 2026. Asked about chatbots' effect on them personally, 30% of all adults said chatbots help how productive they are and 5% said they hurt; 28% said they help how informed they are and 5% said they hurt. Creativity was closer, 21% help to 11% hurt. People who don't use chatbots weren't counted in these answers, and about half of adults use them, so among users the helpful answers outnumber the harmful ones several times over for productivity and knowledge. On happiness and relationships most users saw no effect either way. Adults under 30 were the most split on creativity: 25% said help and 20% hurt.",
 "This shows users mostly find the tools useful for themselves while many expect wider harm, so heavy use and worry can both be true without contradicting the parent. It is also narrower than AI in general: asked about AI's impact on them personally over the next 20 years, 31% of all adults expected it to be negative and 23% positive. It doesn't show users are right about their own productivity; self-reported gains can be wrong, as the productivity debate on this map discusses."],
 'cx':'Whether people\'s worry about AI\'s effect on society, or their judgment of its effect on their own lives, is the better guide.',
 'tk':'Both readings fit the survey: users say it helps them and many still fear for society. The data can\'t say which view is more accurate.',
 'kind':'values','n':[]}
by['m4a2']['n'].append('m4a2a')
for k in ('cx','tk','kind'): by['m4a2'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('m4a2'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 7 (title limited to productivity;
# the users-only reading explained from the 49% sum; "more than the average adult"; under-30 creativity "nearly
# even"; personal-impact question without the unsourced 20-year frame; cross-reference cut; crux restored to the
# parent thread's question, kind "facts", take reworded).
