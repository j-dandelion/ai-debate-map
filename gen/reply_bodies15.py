import json,glob
B={
'p2a':[
"This reply answers the claim that AI privacy is no different from social media and search. The parent says big tech has collected data for decades and that AI isn't unique.",
"The reply says people tell chatbots more. Health worries, relationship problems and work secrets show up in chats, which it says are more personal than searches, and AI agents can now read your email and files.",
"The reply below says private options exist: models can run on your own device, many services let you turn off training, and business plans usually exclude your data. It says you can get the benefits without handing over your secrets."],
'ok1':[
"This reply answers the question of whether it is okay to use AI for school, work or art. The parent calls it not a policy question, but a personal one most people face.",
"The reply says not when the point is to learn. If an assignment exists to build a skill, having AI do it defeats the purpose, and it cites a study in which students who started with AI were less engaged and remembered less of their own essays.",
"The reply below says to use it as a tutor, not a ghostwriter. In the same study, students who wrote first and then used AI to revise stayed highly engaged, and it says the tool isn't the problem; the order is."],
'bb1':[
"This reply answers the question of whether AI is a financial bubble and what happens if it pops. The parent says Big Tech's 2026 capital spending runs to hundreds of billions of dollars, mostly for AI, that in early November 2026 a sharp sell-off pulled the Nasdaq into correction territory, and that some AI chip and power stocks were down 20% to 60% from their 2026 peaks.",
"The reply says spending is far ahead of revenue. By one estimate AI would need about $1.4 trillion a year in customer revenue to justify the build-out, MIT researchers found 95% of company AI pilots had no measurable effect on profits, and it says circular deals, where chipmakers invest in the customers who buy their chips, add fragility.",
"The reply below says the big spenders can fund the gap from profits. It says the firms spending the most are among the most profitable in history and pay largely from their own cash flow, and that Nvidia alone reported more than $120 billion in net income for fiscal 2026."],
'bb3b':[
"This reply answers the claim that if it pops, people who never bet on AI pay too. The parent says tech stocks are a huge share of the index funds in retirement accounts and that utilities are building power for data centers that may never come.",
"The reply says it's mostly paid for with profits, not debt. Unlike 2008, it says a pop wouldn't cascade through lenders, because the 2008 crash spread through borrowed money, while the biggest AI spenders are among the most profitable companies in history and pay mostly from their own cash flow.",
"The reply below says the borrowing is growing fast. Bond issuance by the biggest cloud companies jumped from about $20 billion in 2024 to $109 billion in 2025, and more is going through off-balance-sheet deals with private credit funds, which the Bank for International Settlements has called 'shadow borrowing'."],
'm2b1':[
"This reply answers the claim that refusing changes little in practice. The parent says AI is already built into search, email, maps and phones, that personal boycotts can't stop it, and that the hard line is largely symbolic.",
"The reply says symbolic acts are how norms form. Refusing sends a signal to schools, employers and clients about what's acceptable, creative communities enforce norms with things like bans on AI submissions, and it says refusing is also about not taking part yourself, citing 'I think it's important I do this myself' as the top reason graduating students gave for avoiding AI.",
"The reply below says norms can punish the people AI helps most. Shaming AI use lands hardest on people who rely on it, such as non-native English writers, disabled users and people who can't pay for help, and it says AI detectors used to enforce 'no AI' rules flagged over half of essays by non-native English speakers as AI-written."],
'ag2':[
"This reply answers the claim that human-level AI is only a few years away. The parent says lab leaders talk about AGI within years, forecasters keep moving their dates earlier, and measured capabilities keep compounding.",
"The reply says the labs have reasons to hype. Talk of AGI helps raise money and recruit talent, critics argue it inflates company valuations, and it says executives' timelines have slipped before.",
"The reply below says independent researchers report fast progress too. It says it isn't only companies saying this, and that independent evaluators like METR and the International AI Safety Report also document fast capability gains."],
'a1a':[
"This reply answers the claim that photography didn't kill painting. The parent says each new medium, from photography to recorded music to digital art, displaced some work but also created new forms and more creative work overall.",
"The reply says the speed and the price are different. Photography took decades to spread and still needed a skilled operator, while generative tools turn out passable work in seconds for almost nothing, and they were trained on the work of the same artists they now compete with.",
"The reply below says high-end work is doing fine. On Upwork, earnings for high-value writing contracts rose after generative AI arrived, and it says it's the cheap, repetitive work that dropped."],
'sv1':[
"This reply answers the claim that AI supercharges surveillance and policing. The parent says facial recognition has led to at least 14 documented wrongful arrests in the US, mostly of Black people, after police acted on bad matches.",
"The reply says it also catches dangerous people. Live facial recognition used by West Yorkshire Police in England led to 82 arrests of wanted suspects in under a year, including people linked to serious crimes.",
"The reply below says whether it works isn't the question: surveillance can work and still give the state too much power, and it says tools that track everyone in public change what it means to be free in public, whoever runs them."],
'et1':[
"This reply answers the question of what would make an AI product ethical enough to use. The parent says that instead of 'AI: yes or no', many critics' demands can be read as a checklist, and asks which items matter most.",
"The reply puts consent and payment for training data on the checklist: train only on licensed or opted-in data, pay creators, and stop using pirated material. It says licensing deals are spreading, but they mostly reach big rights-holders.",
"The reply below says that would favor the biggest companies: only giant firms can afford to license everything, which it says could shut out smaller and open developers."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
