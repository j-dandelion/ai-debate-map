import json,glob
B={
'rc6':[
"This reply answers the claim that democracies must build AI before authoritarian rivals do. The parent says that if democracies slow down, China sets the terms, and that Chinese models are only months behind US ones.",
"The reply says the argument pictures a US-China contest, but many other countries use and buy AI. In Microsoft's data the United Arab Emirates had the highest adoption at the end of 2025, with 64.0% of working-age people using AI, ahead of Singapore at 60.9% and well above the US at 28.3%. On this view, those buyers' choices help decide which models spread.",
"The reply below says computing power and the best models sit mostly in two countries. It cites Microsoft's November 2025 report, which said the US and China together host 86% of the world's data-center capacity, and notes that the report does not state how either figure was measured."],
'ri2b':[
"This reply answers the claim that faster coding isn't faster progress. The parent says AI can speed up one step in research while other steps become the bottleneck, such as human review, deciding what to try, and the computing needed to run experiments.",
"The reply says bottlenecks in one step don't settle that progress stays slow. It cites a 2026 analysis of automated AI research which found that diminishing returns wouldn't by themselves rule out an intelligence explosion, though the analysis rests on limited data and stylized assumptions.",
"The reply below says compute for experiments may be the hard limit. It says the same analysis finds a software-driven explosion isn't possible if experiments need proportionally more computing as frontier training runs grow, and that it's unclear whether they do."],
'sp2':[
"This reply answers the claim that most AI-written web content never gets seen. The parent says about half of new English-language web articles are now mostly AI-written, but Graphite found 86% of articles that rank in Google Search were written by people.",
"The reply says hiding the junk isn't the whole story, because even where rankings favor human writing, AI summaries cut the clicks that reach it. In Pew's tracking of real browsing, Google users clicked a result on 8% of visits when an AI summary appeared, versus 15% without one. Wikipedia's human pageviews fell about 8% in 2025, which it blamed on AI summaries and chatbots.",
"The reply below says people get answers faster, and that's the point: if a summary answers a question in seconds, the reader is better off, even if a website loses a visit."],
'sp2a':[
"This reply answers the claim that even the human-written sites that rank are losing readers. The parent cites Pew's tracking, in which Google users clicked a result on 8% of visits when an AI summary appeared versus 15% without one, and Wikipedia's human pageviews falling about 8% in 2025.",
"The reply says search exists to answer questions. It says that if a summary answers one in seconds, the reader is better off, even if a website loses a visit.",
"The reply below says that if the sources wither, the answers get worse. It says AI answers depend on sites people write, and cites a 2024 study in Nature finding that models trained again and again on AI-made text degrade, losing rare details first."],
'tr2a':[
"This reply answers the claim that AI is getting better at checking itself. The parent says newer systems search the web, link their sources and reason before answering, that invented answers have become less common on many tests, and that some models now say 'I don't know' instead of guessing.",
"The reply says links can be wrong too. Models sometimes cite real pages that don't say what they claim: in a 2025 test of eight AI search tools, more than 60% of answers about news articles were wrong, usually delivered with confidence and a citation. It says a link creates false confidence if nobody opens it.",
"The reply below says the fix is known: reward 'I don't know'. It says OpenAI's researchers argue models make things up because training and tests reward guessing over admitting uncertainty, and that on one hard quiz a model trained to hold back declined 52% of questions instead of guessing, while an older one declined 1%."],
'e3':[
"This reply answers the claim that AI is bad for the environment. The parent says AI's footprint goes beyond electricity to include rising company emissions, new gas plants, local air pollution and electronic waste, and that data-center electricity use is set to more than double by 2030, with AI the main driver.",
"The reply says AI is one of many energy uses. Streaming, gaming, crypto, air conditioning and holiday lights all use energy too, so singling out AI needs a reason.",
"The reply below gives a reason: new demand gets extra scrutiny because there's still time to choose how it's built, and the IEA expects data-center use to grow more than four times faster than electricity use in every other sector."],
'e4':[
"This reply answers the claim that AI is bad for the environment. The parent points to rising company emissions, new gas plants, local air pollution and electronic waste, and says data-center electricity use is set to more than double by 2030.",
"The reply says the Clean Energy Buyers Association reports that tech companies bought record amounts of clean energy in 2024 and 2025. It adds that Google says its Mesa, Arizona data center is powered by 86% clean electricity, a company-reported figure for a single site, and that solar, wind, geothermal, hydro and nuclear deals are being signed to power the build-out.",
"The reply below says their emissions are still rising. Google reported an 18% rise in 2025 on its own 'ambition-based' count, and Microsoft reported a 25% rise in its 2025 fiscal year. All of these are company-reported figures."],
'w1a':[
"This reply answers the claim that per prompt, AI uses about five drops of water. The parent says Google measured 0.26 mL per typical prompt, and that worldwide, data-center water use is small next to farming or manufacturing.",
"The reply says that leaves out the power plant's water. It cites researcher Shaolei Ren, who points out that Google counts on-site cooling but not the water used off-site to generate the electricity, which can be a large share. It adds that global totals also hide strain on particular towns.",
"The reply below says that makes it a question of where data centers are built. It says national totals are manageable and the problem is particular sites in the wrong places, and that some newer facilities use closed-loop or recycled-water cooling that consumes almost nothing."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
