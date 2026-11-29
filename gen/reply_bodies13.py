import json,glob
B={
'ds1a':[
"This reply answers the claim that honesty means saying so. The parent says people care how a message was made, especially a personal one, and that studies find most people never suspect a personal message was written by AI, so staying quiet can mislead them.",
"The reply says disclosing gets you punished. Across 13 experiments with more than 5,000 participants, people trusted those who disclosed AI use less, even when the use was appropriate, and it says that pushes people to hide it.",
"The reply below says a penalty doesn't make hiding it honest. It says that if people would trust you less knowing how you worked, that's often information they're entitled to, as with a personal apology or graded work."],
'au1':[
"This reply answers the claim that AI is just fancy autocomplete. The parent says language models predict the next word from patterns in text, that there is no understanding behind it, only statistics, and that talk of 'intelligence' is hype.",
"The reply says predicting well can require real modeling. It says that to predict well you have to keep track of what's going on, that Anthropic's interpretability research found a model planning a rhyme several words ahead before writing the line, and that top systems now reach gold-medal level on Math Olympiad problems.",
"The reply below says planning a rhyme isn't understanding the world. It says models still make mistakes nobody who understood the topic would make, invent facts confidently, and fail on small variations of problems they otherwise ace, and that a model can learn to score well on a test without the skill the test is meant to measure."],
'ab2b':[
"This reply answers the question 'Abundance for whom?'. The parent says industrialization did raise living standards, but only after decades of upheaval and political fights over wages and hours, and that without similar policies AI's gains could pool with the people who own it.",
"The reply says abundance breaks up power instead of feeding it. When a capability gets cheap, it stops being a moat: the price of a given level of AI performance has fallen about 13 times a year, and open models anyone can download trail the best closed ones by about four months. It says power built on scarce expertise erodes when expertise is nearly free.",
"The reply below says cheap tools can still come with concentrated ownership. The internet made information nearly free and a few platforms still came to dominate it, running the newest frontier models is getting more expensive, not less, and historians of technology find that gains were shared only where workers and voters forced it."],
'wl3a':[
"This reply answers the claim that AI is now helping build the next AI. The parent says Anthropic says AI writes most of its code, that both it and OpenAI say AI runs growing parts of their research, and that if the tools that make AI better are themselves AI, progress doesn't have to depend on bigger models alone.",
"The reply says faster coding isn't faster progress. Writing code is one step in research, and deciding what to try, reviewing results and getting enough computing power can become the limits. It says Anthropic's own essay names these limits and says progress could flatten.",
"The reply below says AI can now run whole experiments, not just write code. It cites Anthropic's report that in an April 2026 test, nine AI agents recovered 97% of a performance gap in about 800 hours (roughly $18,000 of computing), versus 23% for two human researchers in about a week, and that humans still chose the problem and the scoring rule."],
'fa5':[
"This reply answers the claim that freeing people from drudgery is humane. The parent says machines took over backbreaking and repetitive labor before, and that if AI does the same for tedious mental work, people get more time for relationships and meaningful work.",
"The reply says offloading tedious work can erode the skill behind it. It says even routine mental work can be where expertise is maintained, and cites a case where, after an AI polyp detector came into four Polish clinics, experienced doctors found fewer precancerous growths in exams done without it, about 22% instead of 28%.",
"The reply below says one observational study isn't proof. It says that was a retrospective study at four clinics, not a trial, so other changes in that period could explain the drop, and that fields that rely on automation can keep skills alive by requiring regular practice without it."],
'su1a':[
"This reply answers the claim that preferring humanity isn't prejudice. The parent says Larry Page reportedly called Elon Musk a 'speciesist' for wanting to protect humanity, and argues that caring about your own kind is like caring about your family, since nobody thinks you should swap your children for smarter, kinder strangers.",
"The reply says AI would be our descendants. It says Sutton describes AIs as our descendants, and that every generation is replaced by the next and nobody calls that a tragedy.",
"The reply below says children continue us, while replacement ends us. It says generations change gradually and each one raises the next, and that critics say they could accept slow change that every generation endorses, but not humanity being swapped out."],
'm3a1':[
"This reply answers the claim that inconsistency shows the real motive. The parent says that if someone happily uses other products that burn energy and rely on exploited labor, then energy and labor probably aren't their real objection to AI.",
"The reply says to answer the real motive. It says the real reason is often about meaning: losing a craft, being replaced, being treated as raw material. It calls those claims about values, not mistakes, and says studies find the strongest bias against AI art in people who see creativity as uniquely human.",
"The reply below says loss of meaning matters, but it can't bind everyone else. Weavers, scribes and typesetters all lost crafts to machines, and it says we honor that loss and help people through it, but we didn't ban looms or presses so the craft could stay paid."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
