import json,glob
B={
'a3':[
"This reply answers the claim that AI is gutting creative livelihoods by pointing to a general feature of markets. Jobs have always come and gone as technology and demand change, and the reply says nobody guaranteed typesetters or elevator operators their jobs either. On this view, losing paid work to a cheaper method is a familiar kind of change, not a special injustice.",
"The reply separates two questions: whether the loss is real, and whether anyone is entitled to be protected from it. It does not say the illustrators, writers, translators and voice actors named in the parent are not losing work. It says that losing work to a new method does not by itself create a claim to keep it.",
"The reply below accepts the principle and tests it. If AI keeps improving, the same principle covers programmers, analysts and eventually most office work, and it asks whether people would still accept it when it is their own job."],
'a3a':[
"This reply takes the parent's principle, that nobody is owed a career, and extends it. If AI keeps improving, the work at risk is not limited to creative jobs: the reply names programmers, analysts and eventually most office work.",
"The point is a test of consistency. A principle that sounds acceptable when it applies to other people's jobs may look different when it applies to your own, so the reply suggests checking that you would still accept it in that case.",
"The reply does not say the principle is false, and it does not say anyone is owed a particular job. It says the principle should be accepted with its full reach in view. It rests on a prediction, that AI keeps improving, which is uncertain."],
'wl2':[
"This reply answers the claim that AI progress is hitting a wall by pointing to what happened when one method slowed. When plain scaling, making models bigger, paid off less, reasoning models and agents took over. The reply says that so far a wall for one technique has meant a detour for the field, not a stop.",
"The argument is from track record. Each time one approach has run into limits, researchers have found another, so a slowdown in one place is weak evidence that progress as a whole has stopped.",
"The reply below says this reasoning has a history on the other side: earlier AI booms in the 1970s and 1980s ended in 'AI winters' when promises outran results, and confidence that a new trick will always turn up is not itself evidence."],
'wl2a':[
"This reply answers the argument that new methods keep taking over by pointing to earlier cycles. AI booms in the 1970s and 1980s ended in what became known as 'AI winters', when promises outran results, and the reply says that confidence that a new trick will always turn up is not evidence.",
"The argument is about what the record shows. People in earlier booms also expected progress to continue, and it did not. A pattern of recent detours around limits is consistent with continued progress, but it is also what a boom looks like before it ends.",
"The reply does not say the wall is here or that today's methods will fail. It says the past pattern the parent cites cannot by itself settle the question."],
'kd2':[
"This reply answers the question of whether kids should use AI with an argument from the future. AI will be part of most jobs, so teaching kids to use it critically is better than banning it and leaving them to figure it out alone.",
"The reply starts from what the parent reports: many teens already use chatbots, and many parents do not know it. On this view, a ban would not stop use but would leave it unguided, while teaching would give kids a way to judge what the tools tell them.",
"The reply below answers with a question of order: kids need to learn to write, reason and do math themselves before they can judge what AI tells them, and leaning on it too early can stunt those skills."],
'tr1':[
"This reply answers the claim that you cannot trust what AI says by changing the standard. People do not trust coworkers blindly either, and the reply says you check a coworker's work too. The comparison treats AI as a useful colleague whose output needs review.",
"The reply gives conditions: used to draft, explain and brainstorm, with the key facts checked, AI is very useful. It does not say the output is reliable on its own. It accepts the parent's point that AI states false things with confidence and says the answer is to verify.",
"The reply below questions whether people do check. The lawyers sanctioned for fake citations knew they should verify them, and the reply cites a documented pattern, 'automation bias', in which people trust machine output without checking."],
's1':[
"This reply answers the claim that relying on AI weakens people's thinking by pointing to past tools. People hand skills off to tools all the time, the reply says, and spend their attention elsewhere. Calculators and GPS did not make us dumber.",
"The argument is about how skills move. When a tool takes over a task, people stop practicing that task but gain time and attention for others. On this view, handing off writing or problem-solving is the same kind of trade.",
"The reply below says writing and reasoning are not like arithmetic: writing is how people figure out what they think, and it cites an MIT study that measured brain activity, in which ChatGPT users showed the weakest engagement and the worst recall of what they had written."],
'k2':[
"This reply answers the claim that AI concentrates power in a few companies by pointing to history. Railroads, oil, telephones and search all had dominant firms, and the reply says antitrust law eventually caught up with each of them. On this view, concentration at the start of a technology wave is normal and can be corrected.",
"The argument is about precedent. If earlier waves produced dominant firms that were later brought under rules, then the presence of dominant firms in AI is not by itself a sign that this wave is different.",
"The reply below says that this time the correction may be harder: if the same companies control the most capable systems and much of the information people see, the usual political checks weaken. It adds that AI stocks drove about 70% of the S&P 500's gains in 2025, which raises the cost of reining them in."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
