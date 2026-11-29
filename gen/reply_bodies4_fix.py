import json,glob
B={
'a3':[
"This reply answers the claim that AI is gutting creative livelihoods by pointing to a general feature of markets. Jobs have always come and gone as technology and demand change, and the reply says nobody guaranteed typesetters or elevator operators their jobs either. On this view, losing paid work to a cheaper method is a familiar kind of change.",
"The reply does not say the illustrators, writers, translators and voice actors named in the parent are not losing work. It says only that nobody was guaranteed these jobs, as with typesetters and elevator operators.",
"The reply below asks whether people would still accept 'nobody's owed a job' if it applied to programmers, analysts and most office work, and so to their own job."],
'a3a':[
"This reply takes the parent's principle, that nobody is owed a career, and extends it. If AI keeps improving, the work at risk is not limited to creative jobs: the reply names programmers, analysts and eventually most office work.",
"The point is a test of consistency. The reply suggests checking whether you would still accept the principle when it applies to your own job.",
"The reply does not say the principle is false. It says the principle is worth checking against your own job."],
'wl2':[
"This reply answers the claim that AI progress is hitting a wall by pointing to what happened when one method slowed. When plain scaling, making models bigger, paid off less, reasoning models and agents took over. The reply says that so far a wall for one technique has meant a detour for the field, not a stop.",
"The argument is from track record: when plain scaling slowed, other methods took its place, so the reply treats a limit on one technique as a detour, not a stop.",
"The reply below says this reasoning has a history on the other side: earlier AI booms in the 1970s and 1980s ended in 'AI winters' when promises outran results, and confidence that a new trick will always turn up is not itself evidence."],
'wl2a':[
"This reply answers the argument that new methods keep taking over by pointing to earlier cycles. AI booms in the 1970s and 1980s ended in what became known as 'AI winters', when promises outran results, and the reply says that confidence that a new trick will always turn up is not evidence.",
"The argument is about what the record shows: the reply says earlier booms ended in 'AI winters' when promises outran results, and that confidence a new trick will turn up is not evidence.",
"The reply does not say the wall is here. It says confidence in new methods is not evidence they will keep appearing."],
'kd2':[
"This reply answers the question of whether kids should use AI with an argument from the future. AI will be part of most jobs, so teaching kids to use it critically is better than banning it and leaving them to figure it out alone.",
"The reply argues that banning leaves kids to figure AI out alone, while teaching them to use it critically is better. The parent notes that many teens already use chatbots without their parents knowing.",
"The reply below answers with a question of order: kids need to learn to write, reason and do math themselves before they can judge what AI tells them, and leaning on it too early can stunt those skills."],
'tr1':[
"This reply answers the claim that you cannot trust what AI says by changing the standard. People do not trust coworkers blindly either, and the reply says you check a coworker's work too. The comparison treats AI as a useful colleague whose output needs review.",
"The reply gives conditions: used to draft, explain and brainstorm, with the key facts checked, AI is very useful. It treats AI as something that makes mistakes and says the key facts should be checked.",
"The reply below questions whether people do check. It says the lawyers sanctioned for fake citations knew they should verify them, and cites 'automation bias', a documented pattern of trusting machine output without checking."],
's1':[
"This reply answers the claim that relying on AI weakens people's thinking by pointing to past tools. The reply says people hand skills off to tools all the time and spend their attention elsewhere, and that calculators and GPS did not make us dumber.",
"On this view, handing off writing or problem-solving is the same kind of trade as handing off arithmetic or navigation.",
"The reply below says writing and reasoning are not like arithmetic: writing is how people figure out what they think. It cites an MIT study that measured brain activity, in which ChatGPT users showed the weakest engagement and the worst recall of what they had written, and the 2026 International AI Safety Report, which notes early evidence that relying on AI weakens critical thinking."],
'k2':[
"This reply answers the claim that AI concentrates power in a few companies by pointing to history. Railroads, oil, telephones and search all had dominant firms, and the reply says antitrust law eventually caught up with each of them. On this view, concentration at the start of a technology wave is normal and can be corrected.",
"The argument is about precedent. If earlier waves produced dominant firms that were later brought under rules, then the presence of dominant firms in AI is not by itself a sign that this wave is different.",
"The reply below says the correction may not come, because if the same companies control the most capable systems and much of the information people see, the usual political checks weaken. It also cites a figure, with no source given, that AI stocks drove about 70% of the S&P 500's gains in 2025."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
