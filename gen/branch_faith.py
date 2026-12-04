# Applied 2026-12-04 (branching run): second reply under faith fa3 ("most people don't find meaning in their
# jobs"), so the branch forks: fa3a (losing work hurts more than losing pay) and fa3b (disengaged isn't the same
# as meaningless). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['pew_jobs23']={'title':'Pew Research Center: How Americans view their jobs (Mar 2023; survey of 5,188 US workers, Feb 2023)','url':'https://www.pewresearch.org/social-trends/2023/03/30/how-americans-view-their-jobs/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/faith.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
fa3b={'id':'fa3b','w':'c','s':2,
 't':'Not engaged isn\'t the same as getting nothing from work',
 'x':"Not being engaged at work is different from getting nothing out of it. In a 2023 Pew survey of US workers, about half found their job fulfilling most of the time, two in three had a close friend at work, and about four in ten called it central to who they are.",
 'src':['pew_jobs23'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that most people don't find meaning in their jobs, based on Gallup's finding that only about one in five employees worldwide is engaged at work. It says low engagement is a narrower thing than meaninglessness: people can be unexcited by their work and still get things from it that would be hard to replace.",
 "Its evidence is a Pew Research Center survey of 5,188 US employees in February 2023. About half (51%) were extremely or very satisfied with their job overall, half found it enjoyable all or most of the time, and 47% found it fulfilling that often. Many of the goods were social: 65% had at least one close friend at work, 78% felt treated with respect most of the time, and 62% felt their contributions were valued. Asked about identity, 39% said their job or career was extremely or very important to who they are, and another 34% somewhat important.",
 "This shows that a job being 'a paycheck' and a job mattering to a person often go together. It covers US workers only, and it also leaves room for the parent's point: about half did not find their job fulfilling most of the time, and 27% said it was not important to their identity. It doesn't show which of these goods could be found outside paid work."],
 'cx':'How much of what work gives people, beyond pay, could come from somewhere else.',
 'tk':'The figures cut both ways: a large minority get identity and friendship from work, and a large minority don\'t. Neither side can speak for "most people".',
 'kind':'values','n':[]}
by['fa3']['n'].append('fa3b')
i=[x['id'] for x in N].index('fa3a1a'); N.insert(i+1,fa3b)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in fa3b['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 5 of 7 (exact 65% and 39% wording;
# "valued a great deal or a fair amount"; closing claim limited to what the survey measures; population named;
# take corrected, since 65% is a majority; crux sharpened to the engagement point). Not applied: dropping "all
# or most of the time" from "fulfilling"; Pew's own text says "find their job to be fulfilling all or most of
# the time" in its income breakdown.
