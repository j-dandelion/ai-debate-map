import json,glob
B={
'sb1':[
"This reply answers the claim that AI lets anyone start a business. The parent says one person can now do design, copywriting, coding and bookkeeping that used to take a team, which lowers the cost of starting something.",
"The reply says that if anyone can do it, it's worth less. It says that when everyone has the same tools, the work gets cheaper and more crowded, and that on freelance platforms, demand for easily automated writing and coding jobs fell sharply after ChatGPT arrived.",
"The reply below says the advantage moves to judgment and taste. It says that on Upwork, high-value contracts did better while cheap, repetitive work shrank, and that knowing what to build, and for whom, still matters."],
'pd2':[
"This reply answers the claim that AI makes workers much more productive. The parent cites a study of more than 5,000 customer-support agents, in which AI help raised productivity by 14% on average and 34% for the newest workers, and customers were happier.",
"The reply says results at companies lag far behind. It says MIT researchers found 95% of corporate AI pilots had no measurable effect on profits, often because the tools didn't fit how the work actually gets done.",
"The reply below says new technology always takes time to pay off. It says electricity and computers took years to show up in productivity statistics, because companies had to reorganize around them first."],
'o1':[
"This reply answers the claim that using AI makes you complicit. The parent says every prompt adds to demand for the data centers, the scraped data and the underpaid labelers, and that if the system is built on harms, using it endorses them.",
"The reply says refusing AI means refusing its benefits too. It says AlphaFold won a share of the 2024 Chemistry Nobel and is used by researchers worldwide, that an Anthropic-run AI security project reported over 10,000 serious software vulnerabilities in about a month, and that treating all AI use as complicity means turning those down as well.",
"The reply below says those benefits don't come from your chatbot use. It says protein folding and security scanning don't depend on anyone generating images, and that a critic can support AI for science and still object to consumer uses that carry the harms without the big payoffs."],
'o2a':[
"This reply answers the claim that one person's use changes nothing. The parent says one person's prompts are a rounding error in energy, data and revenue.",
"The reply says everyone saying that adds up to the whole. It says the same logic excuses every shared harm, from littering to not voting, and that philosophers argue about this (it's called the collective action problem), but 'I'm just one person' doesn't settle it.",
"The reply below says to use the levers that actually work. It says policy, company decisions and where real money goes shift outcomes far more than one person abstaining, and that the answer is to use AI and push for better rules."],
'w2':[
"This reply answers the claim that data centers drain water from communities. The parent says cooling uses water, mostly treated drinking water drawn from local public systems, and that about a quarter of data centers sit in areas already under water stress.",
"The reply says communities push back, so the system works. It says local opposition can stop a harmful drain before it happens, and that in the first three months of 2026 local opposition blocked or delayed 75 major US data-center projects worth about $130 billion.",
"The reply below says pushback after plans are filed is a late check, not protection. It says each of those 75 projects had to be fought one at a time, by residents who showed up at zoning meetings, and that a system that depends on communities blocking projects one by one is not the same as one that protects them in advance."],
'sp2a1':[
"This reply answers the point that people get answers faster, and that's the point. The parent says search exists to answer questions, and that if a summary answers one in seconds, the reader is better off, even if a website loses a visit.",
"The reply says that if the sources wither, the answers get worse. It says AI answers depend on sites people write, and that a 2024 study in Nature found that models trained again and again on AI-made text degrade, losing rare details first.",
"The reply below says collapse comes from replacing human data, not adding to it. It says follow-up work found the decline doesn't happen when AI-made data is added alongside the original human data instead of replacing it, and that the real question is whether new human writing keeps getting made and paid for."],
'su1':[
"This reply answers the claim that it's fine if AI eventually replaces us. The parent says some AI researchers argue that handing the future to smarter AI is the next step in evolution, and that Richard Sutton says we should not resist this 'succession' but embrace it.",
"The reply says preferring humanity isn't prejudice. It says Larry Page reportedly called Elon Musk a 'speciesist' for wanting to protect humanity, and that caring about your own kind is like caring about your family: nobody thinks you should swap your children for smarter, kinder strangers.",
"The reply below says AI would be our descendants. It says Sutton describes AIs as our descendants, and that every generation is replaced by the next and nobody calls that a tragedy."],
'j1a2':[
"This reply answers the point about automation: the parent says the research behind a 1940 figure also finds that since 1980 automation has displaced work faster than new work has been added, and that the new jobs went to high-paid professionals and low-paid service workers, which hollowed out the middle.",
"The reply says job loss is a policy problem. It says retraining, wage insurance and a safety net are the answer, and that the technology isn't the villain.",
"The reply below says the policy isn't showing up. It says there's still no significant federal AI law and that federal effort has gone into blocking state AI rules instead, and that saying 'policy will handle it' while no policy is coming is an IOU."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
