import json,glob
B={
'h1':[
"This reply answers the claim that AI is replacing human connection. The parent says companion chatbots simulate friendship and romance, and that some users come to depend on them.",
"The reply says it helps lonely people. It says that for some people, a responsive companion is better than isolation.",
"The reply below says some products are designed to hook vulnerable users. It says that by the end of 2025 there were at least 10 lawsuits against OpenAI and Character.AI, including wrongful-death claims involving teenagers, and that Kentucky became the first state to sue a chatbot company, alleging its bots were deliberately built to foster emotional attachment."],
'fa2':[
"This reply answers the claim that AI threatens human dignity and the meaning of work. The parent says work gives many people purpose, skill and a place in their community, and that treating all of that as costs to automate away makes life less human.",
"The reply says freeing people from drudgery is humane. It says machines took over backbreaking and repetitive labor before, and that if AI does the same for tedious mental work, people get more time for relationships and meaningful work.",
"Three replies below respond to it. One says free time is a blessing only if the gains are shared. One cites an ethnography of a Japanese care home, where robots added work for staff and cut into hands-on contact. One says offloading tedious work can erode the skill behind it."],
'op1':[
"This reply answers the question of whether the most powerful AI models should be open for anyone to download. The parent says that in 2026 a coalition of more than 270 companies argued that open-weight models are essential, and that Anthropic's CEO argued the most powerful ones carry risks that can't be undone once they're released.",
"The reply says that once released, the safeguards can be stripped out. It says downloaded models can be modified to remove their safety training and used by anyone, including for cyberattacks or abuse imagery, and that a release can't be taken back.",
"The reply below says openness lets the world test and check. It says stripped-down models are the ones defenders most need to study, and they can only do that if the model's trained settings (its weights) are public, and that independent researchers can only verify safety claims they can examine. It adds that three providers handle about 88% of US business use of AI through their APIs, and that open models reduce that dependence."],
'd1a':[
"This reply answers the claim that the election fear hasn't materialized. The parent says the 'fake news' part of the worry has not shown up where it was most feared, that in 2024 AI's measurable effect on elections was small, and that cheap edits and ordinary lies did more damage than deepfakes.",
"The reply says elections were never the main harm. It says the damage showed up somewhere else: recorded deepfake fraud losses reached about $3.7 billion, and 89% of that came in 2025 and 2026.",
"The reply below says fraud existed before AI. It says scammers used phones and email long before deepfakes, and that AI is just a new tool for an old crime."],
'd2a1':[
"This reply answers the point that the harm came from one reckless company, not AI. The parent says the harm in this example came from one company's design choices, that most major labs block this, and that xAI's choices were the problem and regulators responded.",
"The reply says freely available models make the safeguards optional. It says that once capable image models can be downloaded by anyone, the safeguards are only as strong as the least careful developer, and that the harm to victims doesn't depend on which company made the tool.",
"The reply below says to go after the abuse with law. It says the 2025 TAKE IT DOWN Act made publishing nonconsensual intimate images, including AI-made ones, a federal crime and requires platforms to remove them within 48 hours of a request, and that targeting abusers and platforms doesn't require banning image models."],
'rc1a':[
"This reply answers the claim that racing pressure pushes safety aside. The parent says the case for building first rests on a rival being close behind, that the same pressure justifies cutting corners on testing, and that arms-race thinking has led to dangerous outcomes before.",
"The reply says you can compete and stay careful. It says competing doesn't require cutting safety, that US limits on exporting advanced chips slowed China's ability to scale while US labs kept their safety programs, and that experts at the Council on Foreign Relations judged in 2026 that the US lead is holding.",
"The reply below says the chip limits may be backfiring. It says some analysts argue the export limits pushed China to build its own chips, and that DeepSeek's 2026 model was tuned to run on chips from the Chinese company Huawei."],
'n1a':[
"This reply answers the claim that 'never' covers far too much. The parent says AI already catches fraud, filters spam, reads medical scans, captions video for deaf viewers, and helped crack protein folding, which won a share of the 2024 Chemistry Nobel, and that a rule forbidding all of that has to be wrong somewhere.",
"The reply says 'fine: never use generative AI'. It says that, read charitably, most people mean chatbots and image generators built on scraped work and sold by a few companies, and that narrowing the claim makes it much easier to defend.",
"The reply below says even generative AI has uses that are hard to call wrong: a blind person getting a photo described, a non-native speaker drafting a work email, a security team finding bugs before attackers do. It says 'never' still has to say all of those are wrong."],
'ab1':[
"This reply answers the claim that AI will create abundance for everyone. The parent says that if AI makes knowledge work cheap, goods and services get cheaper, science speeds up, and everyone ends up richer, the way industrialization raised living standards.",
"The reply says serious estimates are much more modest. It says economist Daron Acemoglu estimated AI would raise productivity by only about 0.7% over ten years, that Goldman Sachs forecast about 7% added to global GDP, and that neither looks like abundance.",
"The reply below says early estimates miss what's new. It says Acemoglu's estimate assumed AI could profitably do only about 5% of tasks, and that if capabilities keep compounding, that assumption ages quickly."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
