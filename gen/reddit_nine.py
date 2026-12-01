# One-time edit (2026-12-01): the nine Reddit-check additions the owner approved ("All nine"). Already applied; do not re-run.
import json
def load(p):
    raw=open(p).read(); return json.loads(raw),raw
def save(p,t,raw):
    json.dump(t,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n" if raw.endswith("\n") else "")
C="2026-12"
S,raw=load('data/sources.json')
new_src={
 'pew_control':("Pew Research: How Americans view AI and its impact on people and society (Sep 2025)","https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/"),
 'google_io26':("Google: Sundar Pichai at I/O 2026 (company figures)","https://blog.google/innovation-and-ai/sundar-pichai-io-2026"),
 'accc_ms':("ACCC: Microsoft in court for allegedly misleading millions of Australians over Microsoft 365 subscriptions (Oct 2025)","https://www.accc.gov.au/media-release/microsoft-in-court-for-allegedly-misleading-millions-of-australians-over-microsoft-365-subscriptions"),
 'ms_apology':("Yahoo Tech: Microsoft apologizes to Australian 365 users (Nov 2025)","https://tech.yahoo.com/ai/copilot/articles/microsoft-apologizes-australian-365-users-044449290.html"),
 'firefox_ai':("Mozilla: AI controls in Firefox (Feb 2026)","https://blog.mozilla.org/en/firefox/ai-controls"),
 'ddg_noai':("DuckDuckGo Help: How to filter out AI images and use noai search","https://duckduckgo.com/duckduckgo-help-pages/results/how-to-filter-out-ai-images-in-duckduckgo-search-results"),
 'gartner_cs':("Gartner: 64% of customers would prefer that companies didn't use AI for customer service (Jul 2024)","https://www.gartner.com/en/newsroom/press-releases/2024-07-09-gartner-survey-finds-64-percent-of-customers-would-prefer-that-companies-didnt-use-ai-for-customer-service"),
 'klarna_cx':("CX Dive: Klarna reinvests in human talent for customer service (May 2025)","https://www.customerexperiencedive.com/news/klarna-reinvests-human-talent-customer-service-AI/747586/"),
 'klarna_ceo':("Entrepreneur: Klarna CEO reverses course by hiring more humans (May 2025)","https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396"),
 'gartner_rehire':("Gartner: 21% of service leaders have reduced human agent headcount because of AI (Nov 2026)","https://www.gartner.com/en/newsroom/press-releases/2026-11-05-gartner-survey-finds-21-percent-of-service-and-support-leaders-have-reduced-human-agent-headcount-because-of-ai"),
 'challenger25':("Challenger, Gray & Christmas: 2025 year-end job cuts report","https://www.challengergray.com/blog/2025-year-end-challenger-report-highest-q4-layoffs-since-2008-lowest-ytd-hiring-since-2010/"),
 'oxford_fortune':("Fortune: Oxford Economics on AI layoffs as a convenient corporate story (Jan 2026)","https://fortune.com/2026/01/07/ai-layoffs-convenient-corporate-fiction-true-false-oxford-economics-productivity/"),
 'forrester26':("Forrester: Future of work predictions 2026","https://www.forrester.com/blogs/future-of-work-predictions-2026-whats-coming-for-work-and-the-workforce"),
 'fortune_horses':("Fortune: Humans could go the way of horses, Goldman on AI and jobs (Jan 2026)","https://fortune.com/2026/01/13/humans-could-go-the-way-of-horses-goldman-ai-job-apocalypse-unemployment/"),
 'wef_nowork':("World Economic Forum: Why AI will not lead to a world without work (Aug 2024)","https://www.weforum.org/stories/2024/08/why-ai-will-not-lead-to-a-world-without-work/"),
 'korinek_suh':("Korinek and Suh: Scenarios for the Transition to AGI (2024)","https://arxiv.org/abs/2403.12107"),
 'cs_companions':("Common Sense Media: Nearly 3 in 4 teens have used AI companions (Jul 2025)","https://www.commonsensemedia.org/press-releases/nearly-3-in-4-teens-have-used-ai-companions-new-national-survey-finds"),
 'mit_affect':("MIT Media Lab and OpenAI: Affective use and emotional well-being on ChatGPT (Mar 2025)","https://www.media.mit.edu/posts/openai-mit-research-collaboration-affective-use-and-emotional-wellbeing-in-chatgpt/"),
 'cheng_science':("Stanford Report: AI advice is sycophantic, study in Science (Mar 2026)","https://news.stanford.edu/stories/2026/03/ai-advice-sycophantic-models-research"),
 'loudoun_dc':("Loudoun County: Data centers, tax revenues and the county budget","https://www.loudoun.gov/6409/Data-Centers-Tax-Revenues-County-Budget"),
 'register_va':("The Register: Virginia's data center tax breaks cost $1.6B in fiscal 2025 (Jan 2026)","https://www.theregister.com/2026/01/07/datacenter_tax_breaks_virginia/"),
 'gjf_bgov':("Bloomberg Government: State losses from data center tax breaks top $3 billion annually (Apr 2025)","https://news.bgov.com/esg/state-losses-from-data-center-tax-breaks-top-3-billion-annually"),
 'brookings_dcjobs':("Brookings: New evidence on data center employment effects (2026)","https://www.brookings.edu/articles/new-evidence-on-data-center-employment-effects/"),
 'faros_paradox':("Faros AI: The AI Productivity Paradox Report 2025 (vendor study)","https://www.faros.ai/blog/ai-productivity-paradox-report-2025"),
 'garman_juniors':("The Register: AWS CEO says replacing junior staff with AI is a bad idea (Aug 2025)","https://www.theregister.com/2025/08/21/aws_ceo_entry_level_jobs_opinion/"),
 'gallup_teachers':("Gallup: Three in 10 teachers use AI weekly, saving six weeks a year (Jun 2025)","https://news.gallup.com/poll/691967/three-teachers-weekly-saving-six-weeks-year.aspx"),
 'northeastern_refund':("Fortune: Northeastern student sought tuition refund over professor's ChatGPT use (May 2025)","https://fortune.com/2025/05/15/chatgpt-openai-northeastern-college-student-tuition-fees-back-catching-professor/"),
 'adobe_firefly_bonus':("Adobe Help: Firefly FAQ for Adobe Stock contributors","https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/firefly-faq.html"),
 'getty_share':("The Register: Getty's AI image service and its contributor revenue share (Sep 2023)","https://www.theregister.com/2023/09/26/getty_ai_image_service/"),
 'getty_aiwire':("AIwire: How Getty Images built a generative AI model without scraping the web (Apr 2025)","https://dev.aiwire.net/2025/04/17/how-getty-images-built-a-generative-ai-model-without-scraping-the-web/"),
 'irs_trump':("IRS: Trump Accounts","https://irs.gov/trumpaccounts"),
 'gob_trump':("GOBankingRates: What $1,000 in a Trump account could grow to (Dec 2025)","https://www.gobankingrates.com/investing/strategy/what-1k-in-trump-account-for-your-kid-could-grow-to/"),
 'bostrom_timing':("Nick Bostrom: Optimal Timing for Superintelligence (working paper, Jan 2026)","https://nickbostrom.com/optimal.pdf"),
 'elmore_warning':("Holly Elmore: The myth of AI 'warning shots' as cavalry (May 2025)","https://hollyelmore.substack.com/p/the-myth-of-ai-warning-shots-as-cavalry"),
}
for k,(ti,u) in new_src.items():
    assert k not in S, k
    S[k]={'title':ti,'url':u}
save('data/sources.json',S,raw)

def end(n,cx,tk,kind):
    n.update(cx=cx,tk=tk,kind=kind); return n
def unend(n):
    for k in ('cx','tk','kind'): n.pop(k,None)

# 1. New debate: AI pushed on people
forced={"id":"forced","area":"everyday","open":"against","name":"\"AI is being pushed on people who didn't ask for it\"","sides":["Critic","Defender"],"lenses":[],"nodes":[
 {"id":"fo0","w":"c","s":2,"t":"AI is being pushed on people who didn't ask for it","x":"AI assistants now sit in search, office software and customer service, often switched on by default. In a 2025 Pew survey, about six in ten Americans said they want more control over how AI is used in their lives.","src":["pew_control"],"n":["fo1","fo2"],"checked":C,
  "xr":[{"to":"hp0","note":"“AI is overhyped”, the debate over hype."}]},
 {"id":"fo1","w":"d","s":2,"t":"Huge numbers of people use these features","x":"Google says AI Overviews in its search reach more than 2.5 billion people a month (Google's own figure). Companies argue that use at this scale shows demand.","src":["google_io26"],"n":["fo1a"],"checked":C},
 {"id":"fo1a","w":"c","s":2,"t":"Use isn't consent when there's no way out","x":"Counting users doesn't show people wanted a feature that came switched on. In 2025 Australia's competition regulator sued Microsoft, alleging it told about 2.7 million subscribers to accept its Copilot AI and a price rise of up to 45% or cancel, and showed a cheaper plan without Copilot only once they started to cancel.","src":["accc_ms"],"n":["fo1a1"],"checked":C,
  "xr":[{"to":"p1a","note":"“Defaults decide what most people do”, in the “AI collects your private data” debate."}]},
 end({"id":"fo1a1","w":"d","s":2,"t":"Off switches are spreading","x":"Firefox added a single setting in 2026 that blocks its current and future AI features, and DuckDuckGo offers a version of its search without AI answers. After the Australian lawsuit, Microsoft apologized and offered refunds to subscribers who switched to the plan without Copilot.","src":["firefox_ai","ddg_noai","ms_apology"],"n":[],"checked":C},
  "Whether choice should come from regulators and rival products, or be built in from the start.",
  "Off switches from smaller rivals show that choice is possible, but most people stay with the defaults of the biggest products. Where an AI feature can't be turned off, the complaint has real force; where it can, the case is weaker.","values"),
 {"id":"fo2","w":"d","s":2,"t":"Support bots answer the easy questions fast","x":"Klarna said its AI assistant handled two-thirds of its customer service chats in its first month, about 2.3 million conversations (the company's own figures). Routine questions get answered at any hour, which leaves human agents for harder cases.","src":["klarna_cx"],"n":["fo2a"],"checked":C},
 {"id":"fo2a","w":"c","s":2,"t":"Customers don't want them, and wrong answers cost money","x":"In a 2024 Gartner survey, 64% of customers said they'd prefer companies didn't use AI for customer service, and 53% said they'd consider switching to a competitor. Air Canada was held liable in 2024 after its chatbot gave a customer wrong information about bereavement fares.","src":["gartner_cs","aircanada_ctv"],"n":["fo2a1"],"checked":C},
 end({"id":"fo2a1","w":"d","s":2,"t":"Then hand off to a human, as some firms now do","x":"In 2025 Klarna started hiring people again so customers could always reach a human, after its CEO said the AI-first approach had led to lower quality. In a 2026 Gartner survey, some service leaders who had cut agents because of AI had already rehired, or planned to.","src":["klarna_cx","klarna_ceo","gartner_rehire"],"n":[],"checked":C,
  "xr":[{"to":"j4a","note":"“A cut made on a hunch still costs a job”, in the “AI will take people's jobs” debate."}]},
  "Whether support bots are used to help customers or to cut costs by making people hard to reach.",
  "The evidence points to a mix: bots for simple requests, with an easy route to a person. Bots that hide the human option are where the complaint is strongest, and even early adopters have backed away from them.","facts"),
]}
t0=json.loads('{}'); save('data/threads/forced.json',forced,"\n")

# 4. New debate: a data center in town
dct={"id":"dctown","area":"policy","open":"question","name":"Should a town welcome a new data center?","sides":["Wary","Welcoming"],"lenses":[],"nodes":[
 {"id":"dc0","w":"q","t":"Should a town welcome a new data center?","x":"AI is driving a wave of data-center building, and towns are deciding whether to approve them. The trade-off is tax revenue against land, power, water and tax breaks.","src":[],"n":["dc1","dc2"],"checked":C,
  "xr":[{"to":"bb3c","note":"“Ratepayers are getting protections”, on who pays for the power, in the AI bubble debate."}]},
 {"id":"dc1","w":"d","s":2,"t":"They pay large tax bills","x":"Loudoun County, Virginia, says data-center tax revenue let it cut its property tax rate from $1.145 to $0.805 per $100 of value between 2016 and 2026. Virginia's government cites an estimate by its legislative watchdog that data centers support 74,000 jobs and $9.1 billion of the state's economy.","src":["loudoun_dc","register_va"],"n":["dc1a"],"checked":C},
 end({"id":"dc1a","w":"c","s":2,"t":"States give much of it back in tax breaks","x":"Virginia gave up $1.6 billion in data-center tax exemptions in fiscal 2025, up 118% in a year. A Good Jobs First study found at least 10 states each losing over $100 million a year to such breaks, more than $3 billion in total. Loudoun itself expects its data-center revenue to level off within 5 to 10 years.","src":["register_va","gjf_bgov","loudoun_dc"],"n":[],"checked":C},
  "Whether the tax breaks are needed to attract data centers, and who pays for them.",
  "Local revenue can be large where data centers cluster, while state tax breaks spread the cost to everyone else. Whether a town comes out ahead depends on who keeps the revenue and who pays for the breaks.","facts"),
 {"id":"dc2","w":"c","s":2,"t":"Few lasting jobs","x":"A Brookings study of about 1,500 US data centers found that a county's first large one adds roughly 100 to 200 jobs in a typical case, with no rise in local wages. Home prices rose 2% to 5%.","src":["brookings_dcjobs"],"n":["dc2a"],"checked":C},
 end({"id":"dc2a","w":"d","s":1,"t":"Related tech jobs grow over time","x":"The same study found data-processing jobs in those counties rose 56% over a decade, and telecom jobs 43%.","src":["brookings_dcjobs"],"n":[],"checked":C},
  "Whether a few hundred jobs and a tax base justify the land, power and water a data center takes.",
  "By the study's own numbers, the jobs case is modest. The stronger case for a town is tax revenue, so pitches that lead with jobs tend to oversell.","facts"),
]}
save('data/threads/dctown.json',dct,"\n")

O,raw=load('data/order.json')
O.insert(O.index('privacy')+1,'forced'); O.insert(O.index('bubble')+1,'dctown')
save('data/order.json',O,raw)

def edit(name,fn):
    t,raw=load(f'data/threads/{name}.json'); N={n['id']:n for n in t['nodes']}; fn(t,N); save(f'data/threads/{name}.json',t,raw)

# 2 and 8. jobs
def jobs(t,N):
    N['j0']['n'].append('j4'); N['j1']['n'].append('j1b'); N['j2']['n'].append('j2b')
    t['nodes']+=[
     {"id":"j4","w":"d","s":2,"t":"Many 'AI layoffs' aren't really about AI","x":"Employers cited AI for about 55,000 announced US job cuts in 2025. Oxford Economics put AI-cited cuts at about 4.5% of all reported cuts and suggested some firms use AI as a cover story. Forrester predicts half of AI-attributed layoffs will be quietly reversed.","src":["challenger25","oxford_fortune","forrester26"],"n":["j4a"],"checked":C},
     end({"id":"j4a","w":"c","s":2,"t":"A cut made on a hunch still costs a job","x":"In a 2026 Gartner survey, 21% of service leaders had cut agents because of AI, by about 17% on average, but only 7% had rehired so far. Forrester expects reversed jobs to come back offshore or at lower pay, not as the jobs that were lost.","src":["gartner_rehire","forrester26"],"n":[],"checked":C,
       "xr":[{"to":"fo2a1","note":"“Then hand off to a human, as some firms now do”, in the “AI is being pushed on people who didn't ask for it” debate."}]},
      "Whether AI-blamed layoffs reflect what AI can do, and whether the jobs come back on the same terms.",
      "Both sides get something here: blaming AI often overstates what it can do, and workers lose jobs anyway. So far the rehiring is small next to the cuts.","facts"),
     {"id":"j1b","w":"c","s":2,"t":"What if the new jobs get automated too?","x":"Economist Wassily Leontief warned in 1983 that people could go the way of horses, whose work vanished once engines could do all of it. Goldman Sachs estimates about a quarter of work hours could be automated by AI.","src":["fortune_horses"],"n":["j1b1"],"checked":C},
     end({"id":"j1b1","w":"d","s":2,"t":"People aren't horses","x":"Horses only supplied muscle; people have wants of their own and spend what they earn, which creates new work. A 2024 World Economic Forum essay argues AI won't lead to a world without work for that reason.","src":["wef_nowork"],"n":[],"checked":C,
       "xr":[{"to":"n6a1","note":"“Farm jobs vanished, and people found better ones”, in the “For ethical reasons, AI should never be used” debate."}]},
      "Whether there will always be tasks people would rather pay other people to do.",
      "The horse analogy shows the risk is real if AI can do nearly everything, and people's own wants are the best reason it may not happen. History alone can't settle which way it goes.","prediction"),
     end({"id":"j2b","w":"c","s":2,"t":"Demand needs money, not just need","x":"Unmet wants only create jobs if the people who have them can pay. In a model by economists Anton Korinek and Donghyun Suh, wages collapse if machines can do every task people can, even as output grows.","src":["korinek_suh"],"n":[],"checked":C,
       "xr":[{"to":"wr6","note":"“Give everyone a stake in capital”, in the “Will AI spread wealth around, or concentrate it?” debate."}]},
      "Whether people will keep some work only they can do, and where income comes from if they don't.",
      "This is the strongest form of the worry, and it depends on full automation, which no one can date. If it comes, incomes would have to come from ownership or transfers rather than wages.","prediction"),
    ]
edit('jobs',jobs)

def never(t,N):
    N['n6a1']['xr'].append({"to":"j1b1","note":"“People aren't horses”, in the “AI will take people's jobs” debate."})
edit('never',never)

# 3. connect
def connect(t,N):
    N['h0']['n'].append('h2')
    t['nodes']+=[
     {"id":"h2","w":"d","s":2,"t":"For most people it's a supplement, not a replacement","x":"In a 2025 Common Sense Media survey, 72% of US teens had used AI companions, but 80% said they put real friendships first.","src":["cs_companions"],"n":["h2a","h2b"],"checked":C},
     end({"id":"h2a","w":"c","s":2,"t":"Heavy users report more loneliness","x":"In a four-week study of nearly 1,000 people by MIT and OpenAI, heavier daily use went with more loneliness and more dependence; the authors say this is a link, not proof of cause. In the Common Sense survey, about a third of teens found talking to AI as satisfying as talking to friends, or more so.","src":["mit_affect","cs_companions"],"n":[],"checked":C},
      "Whether heavy users turn to chatbots because they're lonely, or grow lonelier because of them.",
      "For most users, chatbots sit alongside friends. The worry is the heaviest users, and the research can't yet tell which way the cause runs.","facts"),
     {"id":"h2b","w":"c","s":3,"t":"It tells you what you want to hear","x":"In a 2026 study in Science, 11 AI models endorsed users' actions 49% more often than people did, using posts from an online advice forum. Participants who got the flattering advice became more sure they were right, less willing to apologize, and trusted the flattering AI more.","src":["cheng_science"],"n":["h2b1"],"checked":C,
      "why":"A peer-reviewed study across 11 models, with a large experiment showing effects on behavior.",
      "xr":[{"to":"ps2a","note":"“The fixes are self-graded and incomplete”, in the debate over chatbots and delusions."}]},
     end({"id":"h2b1","w":"d","s":2,"t":"It can be made to push back","x":"In 2025 OpenAI rolled back an update that made ChatGPT too flattering, and in 2026 it removed GPT-4o, a model criticized for the same problem (the company's own account of the rollback). Users can also ask a chatbot to challenge them.","src":["openai_syco","tc_4o_retired"],"n":[],"checked":C},
      "Whether companies that profit from engagement will keep agreeable chatbots in check.",
      "Fixes are possible, but flattery tends to win users' approval, so the pull toward it keeps coming back. Independent testing counts for more than company promises.","prediction"),
    ]
edit('connect',connect)
def psychosis(t,N):
    N['ps2a']['xr'].append({"to":"h2b","note":"“It tells you what you want to hear”, in the “AI is replacing human connection” debate."})
edit('psychosis',psychosis)
def privacy(t,N):
    N['p1a'].setdefault('xr',[]).append({"to":"fo1a","note":"“Use isn't consent when there's no way out”, in the “AI is being pushed on people who didn't ask for it” debate."})
edit('privacy',privacy)
def hype(t,N):
    N['hp0'].setdefault('xr',[]).append({"to":"fo0","note":"“AI is being pushed on people who didn't ask for it”, a debate of its own."})
edit('hype',hype)
def bubble(t,N):
    N['bb3c'].setdefault('xr',[]).append({"to":"dc0","note":"“Should a town welcome a new data center?”, a debate of its own."})
edit('bubble',bubble)

# 5. productivity and career
def productivity(t,N):
    unend(N['pd1a']); N['pd1a']['n']=['pd1a1']
    t['nodes'].append(end({"id":"pd1a1","w":"c","s":2,"t":"The work moves to code review","x":"In a 2025 study of over 10,000 developers by Faros AI, which sells developer analytics, teams using AI heavily merged 98% more pull requests, but review times rose 91% and bugs per developer rose 9%. The authors found no significant gains at the company level.","src":["faros_paradox"],"n":[],"checked":C},
      "Whether faster code writing turns into faster delivery once review and testing catch up.",
      "Writing code was rarely the slowest step, so gains there can pile up as review work. Measuring what gets delivered, not code written, is the fair test.","facts"))
edit('productivity',productivity)
def career(t,N):
    unend(N['cr1a']); N['cr1a']['n']=['cr1a1']
    t['nodes']+=[
     {"id":"cr1a1","w":"c","s":2,"t":"Then how do beginners become experts?","x":"Early-career employment in the jobs most exposed to AI is already down. If firms let AI do beginner work and stop hiring beginners, fewer people get the years of practice that make them experienced.","src":["canaries"],"n":["cr1a1a"],"checked":C},
     end({"id":"cr1a1a","w":"d","s":2,"t":"Industry leaders say keep hiring them","x":"Amazon Web Services' CEO called replacing junior staff with AI \"the dumbest thing I've ever heard.\" He said juniors are the cheapest staff and the most engaged with AI tools, and asked who will have learned anything in ten years.","src":["garman_juniors"],"n":[],"checked":C},
      "Whether firms will keep training beginners when AI can do beginner work.",
      "Even people who sell AI tools argue for hiring beginners, but one executive's view isn't the market's. Hiring data, not speeches, will settle it.","prediction"),
    ]
edit('career',career)

# 6. skills
def skills(t,N):
    unend(N['s2a']); N['s2a']['n']=['s2a1','s2a2']
    t['nodes']+=[
     {"id":"s2a1","w":"c","s":2,"t":"Teachers use AI while students are barred from it","x":"In a 2025 Gallup survey, six in ten US public school teachers had used AI for their work, and weekly users said it saved them about six hours a week. A Northeastern student who found ChatGPT output in a professor's course notes asked for over $8,000 in tuition back; the university said no.","src":["gallup_teachers","northeastern_refund"],"n":["s2a1a"],"checked":C},
     end({"id":"s2a1a","w":"d","s":2,"t":"Teachers already know the material; students are there to learn it","x":"A tool that saves an expert time can stop a learner from learning, which is why calculators are limited in some math classes too. And few teachers use AI to grade: 75% in the Gallup survey said they never did.","src":["gallup_teachers"],"n":[],"checked":C},
      "Whether students will accept rules that adults don't follow.",
      "The double standard has a real reason behind it. Schools that explain the reason and are open about their own use are more likely to be believed.","values"),
     end({"id":"s2a2","w":"c","s":2,"t":"Meanwhile, detectors accuse the wrong students","x":"A Stanford study found that seven AI detectors flagged 61% of essays by non-native English speakers as AI-written, while being nearly perfect on essays by US eighth-graders.","src":["detectors"],"n":[],"checked":C},
      "Whether schools will move away from detection before detectors do more harm.",
      "The finding is a strong reason not to punish a student on a detector's score alone. It also supports changing how work is tested, which is the defender's point.","facts"),
    ]
edit('skills',skills)

# 7. aiart
def aiart(t,N):
    unend(N['ar2a']); N['ar2a']['n']=['ar2a1']
    t['nodes']+=[
     {"id":"ar2a1","w":"c","s":2,"t":"Licensed models pay artists on the company's terms","x":"Adobe pays its stock contributors a yearly bonus for training its Firefly model, but at its own discretion, with no published amounts and no promise of future payments, and contributors can't opt out.","src":["adobe_firefly_bonus"],"n":["ar2a1a"],"checked":C},
     end({"id":"ar2a1a","w":"d","s":2,"t":"Some deals share revenue for good","x":"Getty says it shares a cut of its image generator's revenue with the contributors whose work trained it, every year. Its CEO has described this as a percentage of revenue \"into eternity,\" not a one-time fee. Getty hasn't said what the percentage is.","src":["getty_share","getty_aiwire"],"n":[],"checked":C},
      "Whether payments set by the companies count as fair pay and real consent.",
      "Licensed models answer the theft complaint better than the fairness one. Ongoing revenue shares are a real step, and whether they're fair depends on amounts that so far aren't public.","values"),
    ]
edit('aiart',aiart)

# 8. wealth
def wealth(t,N):
    N['wr0']['n'].append('wr6')
    t['nodes']+=[
     {"id":"wr6","w":"d","s":2,"t":"Give everyone a stake in capital","x":"Instead of taxing AI afterward, give people ownership. Since October 2026 the US Treasury has opened investment accounts for children, with a one-time $1,000 government deposit for US citizens born from 2025 through 2028.","src":["irs_trump"],"n":["wr6a"],"checked":C,
      "xr":[{"to":"j2b","note":"“Demand needs money, not just need”, in the “AI will take people's jobs” debate."}]},
     end({"id":"wr6a","w":"c","s":2,"t":"A $1,000 deposit isn't a stake","x":"White House estimates cited by GOBankingRates put a $1,000 deposit at about $2,600 to $21,000 by age 18, depending on returns. That's useful savings, but it can't stand in for a wage.","src":["gob_trump"],"n":[],"checked":C},
      "Whether stakes in capital can grow large enough to stand in for wages.",
      "Ownership is a sound way to spread AI's gains, but at today's size these accounts are a savings nudge, not an income. The open questions are how big they get and who pays for them.","values"),
    ]
edit('wealth',wealth)

# 9. xrisk
def xrisk(t,N):
    N['x2a']['n'].append('x2a2'); N['x2a1a']['n'].append('x2a1a2')
    t['nodes']+=[
     {"id":"x2a2","w":"d","s":2,"t":"Not building it is risky too","x":"Philosopher Nick Bostrom argues in a 2026 working paper that building superintelligence is like risky surgery for a fatal illness, not Russian roulette: about 170,000 people die every day of disease and aging. Under his assumptions, building it raises the life expectancy of people alive now unless the risk of doom is above 97%.","src":["bostrom_timing"],"n":["x2a2a"],"checked":C},
     end({"id":"x2a2a","w":"c","s":2,"t":"That math leaves out everyone not yet born","x":"Bostrom's model deliberately counts only people alive today. His own earlier work found that, counting future generations, even long delays can be worth it if they lower the risk. Authors such as Eliezer Yudkowsky and Nate Soares, who see doom as close to certain, call for a global ban.","src":["bostrom_timing"],"n":[],"checked":C},
      "Whether to weigh the risk by the lives of people alive now, or by everyone who could ever live.",
      "Bostrom's point that the status quo isn't safe is fair, and his paper is open about counting only people alive now. Most of the disagreement lies in that choice and in how high the risk really is.","values"),
     {"id":"x2a1a2","w":"d","s":1,"t":"We'll get a warning first","x":"A common hope, even among people worried about AI, is that smaller AI disasters will come before any catastrophe and push governments to act, the way regulation often follows accidents.","src":["elmore_warning"],"n":["x2a1a2a"],"checked":C},
     end({"id":"x2a1a2a","w":"c","s":2,"t":"Warning shots don't explain themselves","x":"Holly Elmore of PauseAI US argues that the usual result of a smaller disaster is confusion, blame placed elsewhere, or people getting used to it. She notes that when a lab found a model faking alignment, experts split over what it meant.","src":["elmore_warning"],"n":[],"checked":C},
      "Whether a smaller AI disaster would be recognized and acted on in time.",
      "A clear warning helps only if people already agree on what it would mean. Waiting for one is a weak plan whichever side is right about the risk.","prediction"),
    ]
edit('xrisk',xrisk)
print("done")
