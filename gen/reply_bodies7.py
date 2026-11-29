import json,glob
B={
'm1a':[
"This reply answers the claim that emotion is not the opposite of reason, and that resistance to AI is informed. The parent says gut reactions often pick up real wrongs before people can explain them, and that resistance to AI art grows as people learn how it is made.",
"The reply says that if the reaction is informed, the arguments have to stand on their own. It says many popular arguments, such as a bottle of water per prompt or 'AI art is legally theft', are weaker than they sound.",
"The reply below agrees that the arguments should be judged one by one, and says several of them hold up: the collapse in entry-level hiring, harm concentrated on local communities, pirated books in some training data, and nonconsensual deepfakes."],
'm4a':[
"This reply answers the claim that identity drives both sides. The parent says that for some people being anti-AI is part of their group identity, for others being pro-AI is, and that both sides get an emotional payoff.",
"The reply says pro-AI views at least come from using the tools: enthusiasts tend to be heavy users who have seen the benefits firsthand, while many critics have never seriously tried the tools.",
"The reply below says users overrate it too. In METR's controlled trial, experienced developers believed AI had made them about 20% faster, and it had actually made them 19% slower, so firsthand experience comes with its own bias."],
'pd1a':[
"This reply answers the claim that the gains from AI vary a lot. The parent says experienced workers saw little benefit in that study, and that in METR's trial experienced developers were slowed down while believing they had been sped up.",
"The reply says that if AI helps beginners and routine work most, that is still a big deal, because that is where most people start and where training is expensive. Its title puts the point as using AI where it helps.",
"The reply accepts that the gains are uneven and argues that the uneven pattern still matters."],
'sb2a':[
"This reply answers the claim that the platforms take the gains. The parent says small businesses that depend on a few AI and cloud providers are renting their capabilities, that those providers can raise prices or change terms, and that three providers handle about 88% of US business use of AI through their APIs.",
"The reply says open-weight models, which anyone can download and run, let small companies run AI themselves and depend less on any one provider."],
'tu2a':[
"This reply answers the claim that learning needs struggle. The parent says early research suggests leaning heavily on AI weakens memory and engagement, and that in one study students who started with AI remembered less of their own work.",
"The reply says a tutor that gives hints instead of answers keeps the useful struggle and takes away the hopeless kind."],
'hy2a':[
"This reply answers the claim that publishing their own failures shows the labs are not hypocrites. The parent says the labs publish research showing their own models misbehaving in tests and share incidents like cyberattacks, which it says is not what a cover-up looks like.",
"The reply says self-reporting is not oversight: companies choose what to publish, and independent testing with real access and real consequences is a different thing."],
'sv1a':[
"This reply answers the claim that facial recognition also catches dangerous people. The parent says live facial recognition used by West Yorkshire Police in England led to 82 arrests of wanted suspects in under a year, including people linked to serious crimes.",
"The reply says whether it works is not the question. Surveillance can work and still give the state too much power, and tools that track everyone in public change what it means to be free in public, whoever runs them."],
'sv2a':[
"This reply answers the claim that police use, not the tool, is the problem. The parent says the wrongful arrests happened because police treated a match as proof, and that Detroit's settlement banned arrests based only on a facial-recognition lead plus a photo lineup.",
"The reply says policies only work if officers follow them, and that many wrongful arrests happened in departments that had policies. It adds that some cities have banned the tools outright."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
