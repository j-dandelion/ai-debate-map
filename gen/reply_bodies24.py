import json,glob
B={
's2':[
"This reply answers the point that it depends how you use AI. The parent says that in the same MIT study, people who wrote on their own first and then used AI to revise showed strong engagement, and it recommends using AI as support, not a substitute.",
"The reply says that in practice many students use it as a substitute. It says students hand in AI-written work, teachers can't reliably tell, and grades become a weaker signal of what students know.",
"The reply below says schools need to change how they test: oral exams, in-class writing and projects that use AI openly."],
'tl1':[
"This reply answers the claim that AI is just a tool and the people who use it are responsible. The parent says a hammer can build a house or hurt someone, and that blame belongs on people who misuse AI, not on the technology or the people who use it well.",
"The reply says how a tool is designed shapes how it's used. It says Grok's image tool produced sexualized images of real women and girls at scale because of how it was built and released, and that the people who make a tool decide what's easy to do with it.",
"The reply below says to hold reckless companies accountable. It says the fix is liability for careless design, which courts and regulators are starting to apply, not blaming the whole technology."],
'sl1':[
"This reply answers the claim that slowing AI down costs lives. The parent says AI is already finding cancers earlier and designing drugs, that a drug discovered with AI for a lung disease entered final-stage (Phase III) trials in 2026, and that every year of delay is lives not saved.",
"The reply says most of the risk isn't from medical AI. It says nobody is proposing to pause mammogram tools, and that calls to slow down target the most powerful general-purpose systems, where it says the risks are largest.",
"The reply below says general-purpose systems drive the breakthroughs. It says the same general-purpose models are increasingly used in science and security, from biology to finding software vulnerabilities, and that slowing them slows the benefits too."],
'hl1':[
"This reply answers the claim that AI shouldn't make health decisions. The parent says a class action alleges UnitedHealth used an algorithm to cut off rehab care for elderly patients, that about 90% of the denials that were appealed got reversed, and that a judge let parts of the case go forward in 2025.",
"The reply says AI catches cancers doctors miss. It says that where AI supports clinicians rather than overriding them it can help patients, so alleged misuse in one case is a case for oversight, not a ban, and it cites a Swedish trial of more than 100,000 women in which mammograms read with AI support found more cancers without more false alarms, cut later cancer diagnoses by 12%, and reduced radiologists' workload.",
"Two replies below respond to it. One says supporting doctors isn't deciding for them: radiologists still reviewed the scans in that trial, and its authors say it doesn't support replacing doctors. The other says mental-health chatbots can do harm."],
'sm1':[
"This reply answers the claim that AI will make culture bland and the same. The parent says that if millions of people draft, design and compose with the same few models, their work starts to converge on the same styles and ideas.",
"The reply says AI can lift individual creativity. It says that, so sameness isn't a given, citing an experiment published in Science Advances in which writers given AI ideas produced stories rated more creative and better written, especially the less experienced writers.",
"Three replies below respond to it. One says the same study found the AI-assisted stories were more similar to each other, so each writer gained while the group lost variety. One says the gains don't reach speakers of smaller languages. One says that even if writers gain, AI output competes with human work."],
'n3a':[
"This reply answers the question 'Why a hard line, when everything else gets nuance?'. The parent says the same people accept trade-offs on phones, cars and meat, and that a refusal with no exceptions looks like a gut reaction.",
"The reply says it's a picket line, not a philosophy. It says that in many creative communities 'never use AI' works like a strike, which only has leverage if nobody crosses the line, that 'just a little, and thoughtfully' is what every strikebreaker says, and that the line is absolute because it's a group's bargaining position, not because each use was weighed and judged evil.",
"The reply below says strikes have demands and an end date. It says a picket line says what would bring it down, like better wages or conditions, while 'never' sets no conditions, so it can't win anything."],
'l2':[
"This reply answers the claim that AI runs on exploited workers. The parent says labeling and content moderation are outsourced to places like Kenya, and that a Time investigation found workers screening disturbing material for an OpenAI contractor for under $2 an hour.",
"The reply says every supply chain has this problem. It says low pay for hard labor runs through many global supply chains, so the fix is pay floors and contract rules, not something peculiar to AI.",
"The reply below says to agree and push on all of them. It says the consistent position is to demand standards across every supply chain, and that AI companies are among the richest in the world, so paying their moderators fairly would cost them little."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
