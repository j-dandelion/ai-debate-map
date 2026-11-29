import json,glob
B={
'm2b':[
"This reply answers the claim that emotion isn't the opposite of reason. The parent says gut reactions often pick up real wrongs before people can explain them, and that resistance to AI art grows as people learn how it is made, which it says points to an informed reaction and not a knee-jerk one.",
"The reply says that even an informed hard line changes little. AI is already built into search, email, maps and phones, and it says personal boycotts can't stop it, so the hard line is largely symbolic.",
"The reply below says symbolic acts are how norms form. It says refusing sends a signal to schools, employers and clients about what's acceptable, that creative communities enforce norms with things like bans on AI submissions, and that it is also about not taking part yourself. It cites 'I think it's important I do this myself' as the top reason graduating students gave for avoiding AI."],
'bb3a':[
"This reply answers the claim that if the AI bubble pops, people who never bet on AI pay too. The parent says hyperscalers were set to spend about $800 billion in 2026, that one estimate puts tech investment at around a third of US economic growth this year, that tech stocks are a huge share of the index funds in retirement accounts, and that utilities are building power for data centers that may never come.",
"The reply says busts leave useful infrastructure behind. After the dot-com crash, most of the fiber laid by bankrupt telecoms sat unused, and then it carried the streaming and cloud era. It says overbuilt AI capacity would get cheaper for everyone in the same way.",
"The reply below says chips age in years and fiber in decades. Fiber in the ground lasts decades, while Nvidia releases a new chip generation every year or so, and hyperscalers spread chip costs over about six years, a gap it says critics like investor Michael Burry argue flatters their profits."],
'ac1':[
"This reply answers the claim that AI is an accessibility breakthrough. The parent says blind and low-vision people use apps like Be My AI to read mail, check labels and describe their surroundings on demand, without waiting for a human volunteer.",
"The reply says it still gets things wrong. Users report that the AI sometimes invents details, misjudges people's age or gender, and buries the answer in long descriptions.",
"The reply below says users know and adapt. It says studies find blind users double-check and decide when to call a human instead, and that imperfect independence still beats waiting."],
'sp1a':[
"This reply answers the claim that most AI-written content never gets seen. The parent says about half of new English-language web articles are now mostly AI-written, but Graphite found 86% of articles that rank in Google Search were written by people, and that search engines and readers mostly pass over the junk.",
"The reply says feeds push it at people anyway. On a brand-new YouTube account, 104 of the first 500 Shorts were AI slop, and Kapwing also found 278 trending channels that post nothing but slop, with 63 billion views between them. It adds that recommendation feeds don't wait for you to search.",
"The reply below says platforms are starting to fight it. It says YouTube's CEO used the word 'slop' in his January 2026 annual letter and pledged to build on YouTube's spam and clickbait detection to fight it."],
'rc1':[
"This reply answers the claim that democracies must build AI before authoritarian rivals do. The parent says that if democracies slow down, China sets the terms, and that Chinese models are only months behind US ones.",
"The reply says racing pressure pushes safety aside. It says the case for building first rests on a rival being close behind, and that the same pressure justifies cutting corners on testing, and it adds that arms-race thinking has led to dangerous outcomes before.",
"The reply below says you can compete and stay careful. It says competing doesn't require cutting safety, because US limits on exporting advanced chips slowed China's ability to scale while US labs kept their safety programs, and it cites experts at the Council on Foreign Relations who judged in 2026 that the US lead is holding."],
'w1':[
"This reply answers the claim that data centers drain water from communities. The parent says cooling uses water, mostly treated drinking water drawn from local public systems, and that about a quarter of data centers sit in areas already under water stress.",
"The reply says that per prompt, it's about five drops of water. It says Google measured 0.26 mL per typical prompt, and that worldwide, data-center water use is small next to farming or manufacturing.",
"The reply below says that figure leaves out the power plant's water. It cites researcher Shaolei Ren, who points out that Google counts on-site cooling but not the water used off-site to generate the electricity, which can be a large share, and it adds that global totals also hide strain on particular towns."],
'k1':[
"This reply answers the claim that AI concentrates power in a few companies. The parent says the biggest cloud companies could spend up to about $700 billion on AI in 2026, and that the eight largest companies, all tech firms with AI ambitions, make up nearly half the S&P 500.",
"The reply says competition is fierce and open models exist: there are several competing labs, downloadable open models, and prices that keep falling.",
"The reply below says competition among a few giants is still concentration. It says building the most advanced models takes computing power only a handful of companies and governments can afford, that the industry and its allies have pushed to block state AI laws, and that a December 2025 executive order set up a Justice Department task force to challenge them."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
