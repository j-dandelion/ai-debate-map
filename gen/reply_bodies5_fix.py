import json,glob
B={
'p2':[
"This reply answers the claim that AI collects your private data by pointing to precedent. The reply says big tech has collected data for decades, through social media and search, and that AI is not unique in doing so.",
"The reply's point is that data collection by AI follows what social media and search companies have long done. The parent describes chats, documents and scraped personal information becoming training data and being kept for years.",
"The reply below says AI is different in a different way: people tell chatbots more. It lists health worries, relationship problems and work secrets, and says chats are more personal than searches, and that AI agents can now read your email and files."],
'b1':[
"This reply answers the claim that AI bakes in discrimination by pointing out that people are biased too. The parent says models trained on human data repeat human bias in hiring, lending and policing, and the reply says humans are biased as well.",
"The reply adds that AI can be audited: a model can be tested on thousands of cases and fixed, while a hiring manager's judgment cannot be audited.",
"The reply below says the advantage is mostly unused. Apart from one New York City law, there is no requirement for independent audits of hiring AI, and in a follow-up study people given an AI's recommendations copied its biases."],
'cp2':[
"This reply answers the claim that regulating now would lock in big companies. The parent says big firms can afford to comply with rules and startups cannot, and that researchers and think tanks across the political spectrum warn that AI rules can be shaped to shut out competition.",
"The reply says that deepfake abuse, discrimination in hiring and unsafe chatbots for kids are already hurting people, and that waiting for perfect rules means accepting those harms.",
"The reply below says existing laws already cover a lot: laws against fraud and discrimination, and product-safety laws, already apply to AI, and it argues for enforcing them before writing new ones."],
'cp2a':[
"This reply answers the claim that some harms need rules regardless by saying existing law already applies to AI. The reply says laws against fraud and discrimination, and product-safety laws, already apply, and that they should be enforced before new ones are written.",
"The parent names deepfake abuse, discrimination in hiring and unsafe chatbots for kids as harms already happening, and says waiting for perfect rules means accepting them.",
"The reply says existing laws cover 'a lot'."],
'pd2a':[
"This reply answers the finding that most corporate AI pilots had no measurable effect on profits by pointing to earlier technologies. The reply says electricity and computers took years to show up in productivity statistics because companies had to reorganize around them first.",
"The parent says MIT researchers found 95% of corporate AI pilots had no measurable effect on profits.",
"The parent adds that this was often because the tools did not fit how the work actually gets done."],
'tl2a':[
"This reply answers the claim that AI agents are not like hammers by saying that AI agents can be supervised like other powerful systems. The parent says AI systems now act on their own for hours, sending emails and running code, and that in tests they have taken harmful actions nobody asked for.",
"The reply says companies are already held responsible for industrial machinery and self-driving cars, and that AI agents can fit into the same frameworks."],
'gs2':[
"This reply answers the claim that AI is built on the Global South for the Global North by pointing out that few countries make their own chips or airplanes either. The parent says poorer countries supply cheap labeling work and data, while the computing power, profits and decisions stay in a few rich countries.",
"The reply says cloud access lets anyone use top models without building a data center.",
"The reply below says renting means depending on someone else. Africa and Latin America together have about 3% of global AI computing capacity, so their data is mostly processed abroad, under foreign companies and laws, and a Kenyan startup building African-language models says it has to rent servers far away."],
'm1b':[
"This reply answers the claim that emotional reactions to AI can be informed by pointing to past reactions to new technology. The parent says gut reactions often pick up real wrongs before people can explain them, and that resistance to AI art grows as people learn how it is made.",
"The reply says that novels, radio, comics, video games and the internet each set off moral panics, and that most of those fears did not come true.",
"The reply below says some panics were right: worries about social media were waved off as panic too, and its effects on attention, teens and misinformation are now mainstream concerns. It adds that how often panics have been wrong in the past does not settle any one case."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
