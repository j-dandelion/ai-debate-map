import json
f='data/threads/inevit.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['in1']['body']=[
 "The distinction matters because the two claims need different evidence. 'AI will keep spreading' is a forecast, and the replies in this debate mostly accept it as likely. 'Nothing about how it spreads can change' is a much stronger claim, and the history of other technologies doesn't support it: cars, drugs, financial products and chemicals all spread widely and were still shaped by liability rules, licensing, standards and bans.",
 "The levers named here are ordinary ones: who owns the systems, who is legally responsible when they cause harm, which uses are prohibited, how quickly they are deployed, and what they cost the people who rely on them. Each is decided by laws, contracts and purchasing decisions that people make, which is why the critic says the word 'inevitable' hides choices.",
 "A defender can fairly reply that most of these levers are slow, contested or captured by the companies they would constrain. That is a claim about how hard shaping AI is, which is a different claim from saying it can't be done. The next replies take up what working through those levers looks like."]
D['in1a']['body']=[
 "This reply grants the forecast and asks what follows from it. If AI is going to be part of work, school and public services regardless, then the useful question for most people is what rules it operates under, and who gets a say in them.",
 "The argument is about comparative influence, and it is a judgment rather than something measured here: a person or group that understands how the tools are used in their field is better placed to argue for limits, audits or disclosure than one that has opted out. Abstaining can still be a legitimate choice, particularly where the person objects on principle, and this reply doesn't say otherwise.",
 "The strongest counter, taken up in the next replies, is that influence over rules usually needs organization and leverage, and that most individuals have little of either."]
D['in3a']['body']=[
 "Pointing out who profits from a prediction is a reason to check it, not a reason to reject it. Industry has an interest in saying AI will spread, and it is also true that tools many people find useful do spread. Both can hold at once.",
 "This is why the debate turns to evidence next. The question becomes how widely AI is actually used, how unevenly, and whether past technologies that were still spreading looked like this at the same stage. That keeps the argument on facts any side can check instead of on motives, which nobody can verify."]
D['in2a']['body']=[
 "The ozone comparison works because the Montreal Protocol targeted a limited set of chemicals made by a limited set of producers, for which substitutes could be developed. Both of those are claims about the structure of that problem, offered here as reasoning rather than as a sourced figure.",
 "Model weights differ in a way that matters for enforcement. They are files: once published, copies can't be recalled, and downloadable models trail the best closed ones by about four months according to Epoch AI's analysis. A ban on future training runs could in principle be enforced differently from a ban on possessing a file, which is why the next reply points to computing hardware as a possible chokepoint.",
 "The point isn't that nothing can be restricted. It is that the ozone case doesn't transfer without argument, because the thing being controlled is different."]
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
