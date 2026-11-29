import json,glob
B={
'd3':[
"This reply answers the claim that AI floods the world with fakes. The parent lists deepfake scams, fake news, cloned voices and nonconsensual sexual images.",
"The reply says AI also helps detect and debunk fakes, through detection tools, fact-checking assistants and standards that track where content came from.",
"Two replies below respond to it. One says fact-checking AI can't be assumed safe: detection keeps lagging behind generation, and researchers testing AI tools in 2026 found that models sometimes suggested ways around their own election safeguards. The other says debunking doesn't undo nonconsensual sexual deepfakes, because the harm is the image itself, and it cites Grok being used in January 2026 to make sexualized images of real women and girls at huge scale."],
'sp1':[
"This reply answers the claim that AI slop is ruining the internet. The parent says cheap AI-made articles, videos and images are flooding search results and feeds and burying work by people, and that Merriam-Webster named 'slop' its 2025 word of the year.",
"The reply says most of it never gets seen. About half of new English-language web articles are now mostly AI-written, but Graphite found 86% of articles that rank in Google Search were written by people, and it says search engines and readers mostly pass over the junk.",
"Two replies below respond to it. One says feeds push it at people anyway: on a brand-new YouTube account, 104 of the first 500 Shorts were AI slop. The other says even the human-written sites that rank are losing readers, because AI summaries cut the clicks that reach them."],
'w1a1':[
"This reply answers the point that Google's per-prompt water figure leaves out the power plant's water. The parent cites researcher Shaolei Ren, who says Google counts on-site cooling but not the water used off-site to generate the electricity, which can be a large share, and that global totals also hide strain on particular towns.",
"The reply says it's then a question of where data centers are built. National totals are manageable, and it says the problem is particular sites in the wrong places, while some newer facilities use closed-loop or recycled-water cooling that consumes almost nothing.",
"The reply below says siting is going badly. It cites a June 2026 Guardian analysis finding that about two-thirds of the 809 data centers planned in the US are headed for areas that had drought in the past year, and says host towns' water systems can face costly upgrades and communities often can't get basic water figures before projects are approved."],
'ab2':[
"This reply answers the claim that AI will create abundance for everyone. The parent says that if AI makes knowledge work cheap, goods and services get cheaper, science speeds up, and everyone ends up richer, the way industrialization raised living standards.",
"The reply asks 'Abundance for whom?'. It says industrialization did raise living standards, but only after decades of upheaval and political fights over wages and hours, and that without similar policies AI's gains could pool with the people who own it.",
"Two replies below respond to it. One says lower prices reach everyone, even if owners capture the profits, the way cheap computing and phones did. The other says abundance breaks up power instead of feeding it, because when a capability gets cheap it stops being a moat."],
'fa3a1':[
"This reply answers the claim that losing work hurts far more than losing pay. The parent says decades of research find that unemployment lowers life satisfaction several times more than the lost income alone explains, through lost structure, status and contact with other people.",
"The reply says to replace the structure, not the job. It says income and security can be provided other ways, which covers part of the harm, while structure and status would have to be rebuilt elsewhere, and it cites Finland's national basic-income trial, in which recipients were more satisfied with their lives and felt less mental strain than the control group.",
"The reply below says cash alone hasn't done it. In the largest US cash study, $1,000 a month raised recipients' wellbeing in the first year, but it then fell back to the control group's level, and it says money helps but doesn't seem to replace what work provides."],
'bb3c':[
"This reply answers the claim that if it pops, people who never bet on AI pay too. The parent says utilities are building power for data centers that may never come, among other exposures for people who never invested in AI.",
"The reply says ratepayers are getting protections. New 'large load' tariffs make data centers pay for a minimum share of the power they reserve even if they use less, and after Ohio approved one, its biggest utility's projected data-center demand fell from about 30 gigawatts to 13, which the reply says weeded out speculative projects.",
"The reply below says the protections are patchy. Many of the safeguards are pledges and state-by-state rules, and as of mid-2026 policy analysts were warning that the industry's ratepayer pledge still needed enforcement through utility commissions and legislatures."],
'wr4b':[
"This reply answers the claim that governments can share the gains on purpose. The parent says that in 2026 Congress saw a token tax, a robot tax, data center taxes, and a bill to put half the stock of the biggest AI firms into a public fund paying every American about $1,000 a year, and that Alaska has paid oil dividends to residents for decades.",
"The reply says taxing AI is harder than it sounds. It asks what counts as one robot or one token, says payroll taxes bring in about $1.8 trillion a year against about $404 billion from corporate taxes, so replacing workers can shrink the tax base faster than AI profits refill it, and adds that free-market critics say AI taxes would slow the gains they're meant to share.",
"The reply below says to tax capital, not robots. It says some economists, including authors at Brookings, suggest changing how capital is taxed in general, such as corporate profits and capital gains, instead of trying to define 'AI' in the tax code, which sidesteps the definition problem."],
'tu1':[
"This reply answers the claim that AI tutors could transform education. The parent says one-on-one tutoring is one of the most effective ways to teach and has always been expensive, and that AI could give every student a patient tutor.",
"The reply says many students use it to do the work, not learn from it. About 54% of US teens use chatbots for schoolwork, and about 1 in 10 say they do all or most of their schoolwork with AI's help, so it says a patient tutor is not what a sizable share is using.",
"The reply below says design matters: tools built to ask questions instead of handing over answers, and assignments that use AI openly, can steer students toward learning."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
