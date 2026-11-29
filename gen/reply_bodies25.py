import json,glob
B={
'ml2':[
"This reply answers the claim that machines must never decide to kill. The parent says AI weapons that choose and attack targets on their own take human judgment out of killing, that in 2025 the UN General Assembly voted 164 to 6 to address autonomous weapons, and that 76 countries now back negotiating a treaty.",
"The reply says a country under attack can't afford to wait. It says Ukraine uses more than 70 AI-enabled systems to strike Russian targets while defending itself, and that a country under attack can't disarm on its own.",
"The reply below says that's exactly why a treaty is needed. It says that without shared rules, every side feels forced to automate further, and that the treaties on landmines and chemical weapons came from the same logic."],
'p1':[
"This reply answers the claim that AI collects your private data. The parent says chats, documents and scraped personal information become training data and can be kept for years.",
"The reply says you can opt out, and business data is excluded. It says a setting lets you turn training off, and that business and developer data isn't used for training.",
"The reply below says defaults decide what most people do. It says that when sharing is on by default, most people end up sharing, and that court orders can force companies to keep logs anyway, as happened in NYT v. OpenAI."],
'rs2':[
"This reply answers the question of who's responsible when AI causes harm. The parent lists the person who used it, the company that built it, the company that deployed it, or nobody.",
"The reply says the people who use it. It says lawyers who file fake citations get sanctioned, not the chatbot maker, and that professionals who use tools are responsible for their own work.",
"The reply below says users can't see inside the tool. It says that when a system's flaws are hidden, or its design nudges people toward certain behavior, putting all the blame on users lets the makers off the hook."],
'sm2':[
"This reply answers the claim that AI can lift individual creativity. The parent cites an experiment published in Science Advances in which writers given AI ideas produced stories rated more creative and better written, especially the less experienced writers.",
"The reply says the gains don't reach speakers of smaller languages. It says the gains aren't evenly shared, that models perform much worse in many African and other less-documented languages, so their speakers get worse tools, and that online content tilts further toward English.",
"The reply below says that gap is closing. It says researchers are building test sets and data for dozens of African languages and newer models do better on them, though still well behind English."],
'rs1':[
"This reply answers the question of who's responsible when AI causes harm. The parent lists the person who used it, the company that built it, the company that deployed it, or nobody.",
"The reply says the companies that build and sell it. It says courts are starting to treat chatbots as products, that a federal judge let a wrongful-death suit against Character.AI go forward, saying the company hadn't explained why chatbot output counts as protected speech, and that senators have proposed applying product-liability law to AI.",
"The reply below says too much liability freezes useful tools. It says that if makers are liable for every misuse, they'll lock their tools down for everyone, and that some argue chatbot output deserves free-speech protection, like books or video games."],
'pd1':[
"This reply answers the claim that AI makes workers much more productive. The parent cites a study of more than 5,000 customer-support agents, in which AI help raised productivity by 14% on average and 34% for the newest workers, and customers were happier.",
"The reply says the gains vary a lot. It says experienced workers saw little benefit in that study, and that in METR's trial experienced developers were actually slowed down while believing they'd been sped up.",
"The reply below says to use it where it helps. It considers the case where AI helps beginners and routine work most, and says that case would still be a big deal, because that is where most people start and where training is expensive."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
