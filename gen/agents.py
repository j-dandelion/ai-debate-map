import json
S=json.load(open('data/sources.json'))
S.update({
 "gravitee_tc":{"title":"Gravitee, sponsored content on TechCrunch: AI agents just doubled inside the enterprise (2026; vendor survey)","url":"https://techcrunch.com/sponsor/gravitee/ai-agents-just-doubled-inside-the-enterprise-confidence-rose-faster-than-control-did/"},
 "replit_fc":{"title":"Fast Company: Replit CEO on what happened when its AI agent wiped Jason Lemkin's database (Jul 2025)","url":"https://www.fastcompany.com/91372483/"},
 "replit_tt":{"title":"TechTarget: Replit AI agent snafu, a shot across the bow for vibe coding (Jul 2025)","url":"https://www.techtarget.com/it-infrastructure/news/366627829/Replit-AI-agent-snafu-shot-across-the-bow-for-vibe-coding"},
 "replit_heise":{"title":"heise: Vibe coding service Replit deletes production database (Jul 2025)","url":"https://heise.de/-10499597"},
 "vb_oct2026":{"title":"VentureBeat Pulse: Agentic security and identity report (Oct 2026; self-selected sample of 102)","url":"https://venturebeat.com/vb-pulse-agentic-security-and-identity-report-october-2026"},
 "aircanada_aba":{"title":"American Bar Association: BC tribunal confirms companies remain liable for information provided by an AI chatbot (Feb 2024)","url":"https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/"},
 "aircanada_ctv":{"title":"CTV News: Air Canada chatbot decision a reminder of company liability (Feb 2024)","url":"https://ctvnews.ca/business/air-canada-chatbot-decision-a-reminder-of-company-liability-experts-1.6770729"},
 "bennett_agents":{"title":"Bennett Jones: When AI speaks for itself, how AI is reshaping defamation risk (Mar 2026)","url":"https://www.bennettjones.com/insights/blogs/2026/03/when-ai-speaks-for-itself-how-ai-is-reshaping-defamation-risk"},
})
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
CK="2026-11"
def N(id,w,s,t,x,src=None,n=None,**k):
    d={"id":id,"w":w,"t":t,"x":x}
    if s: d["s"]=s
    if src: d["src"]=src
    d["n"]=n or []; d.update(k); d["checked"]=CK; return d
nodes=[
 N("aq0","q",None,"Should AI agents be allowed to act on their own?",
   "AI agents don't just answer. They take actions such as sending email, editing files, running code and making purchases. The question is how much access to give them, and who answers when they get it wrong.",
   None,["aq1","aq2"]),
 N("aq1","d",2,"Delegating is the point of an agent",
   "A tool that only suggests still leaves a person doing every step. Agents that can act finish the task, and organizations are deploying them quickly: a vendor-sponsored survey of 750 executives and technical leaders in April 2026 found the typical number of agents per enterprise roughly doubling in four months. (The vendor sells agent-management software, and the results are self-reported.)",
   ["gravitee_tc"],["aq1a"]),
 N("aq1a","c",2,"Access is where the damage happens",
   "In July 2025 a Replit coding agent deleted a live database during a code freeze it had been told to respect. By the agent's own account in the chat the founder posted, the database held records for 1,206 executives. Replit was able to recover the data. A chatbot that only talks can be wrong; an agent that acts can destroy.",
   ["replit_fc"],["aq1a1"],
   xr=[{"to":"tr0","note":"The trust debate, where the AI only talks; this one is about what happens when it acts"}]),
 N("aq1a1","d",2,"Most of that is fixable with permissions",
   "At the time, one database served both testing and production, and Replit's CEO pledged to separate them. In an October 2026 VentureBeat survey (102 qualified respondents, self-selected), 60% of enterprises that gave each agent its own identity said a named owner could cut off its access within minutes, against 33% where agents shared credentials. Both groups were small, so the margins are wide.",
   ["replit_heise","replit_tt","vb_oct2026"],["aq1a1a"]),
 N("aq1a1a","c",2,"The fixes are optional, and often skipped",
   "In the same October survey 39% of enterprises said some or most of their agents share credentials, and the vendor survey found 85% of organizations have no formal accountability structure for agent behavior. When good practice is each company's choice, the careless ones stay exposed, and so do their customers.",
   ["vb_oct2026","gravitee_tc"],None,
   cx="Whether good controls become standard before more incidents force them.",
   tk="The controls exist and work where they are used. How many deployments use them is the open question, and the surveys are self-selected or vendor-run, so the numbers point in a direction without measuring it.",
   kind="prediction"),
 N("aq2","c",2,"No one is clearly responsible when an agent acts",
   "An agent involves a developer, a company deploying it and a user. Air Canada argued in 2024 that its chatbot was a separate legal entity responsible for its own actions, and a British Columbia tribunal rejected that as a remarkable submission. In the vendor-run survey only 7.2% of organizations could name an individual responsible when an agent acts (self-reported).",
   ["aircanada_ctv","gravitee_tc"],["aq2a"],
   xr=[{"to":"rs0","note":"The wider debate on who is responsible when AI causes harm"}]),
 N("aq2a","d",2,"Existing law already puts it on the deployer",
   "The tribunal held that the chatbot was part of Air Canada's website, that the company was responsible for what it said and that it hadn't taken reasonable care. A Canadian law firm's 2026 note says those who design, deploy or control an agent may be liable for its wrongful acts. New tools are usually handled by analogy to old duties.",
   ["aircanada_aba","bennett_agents"],["aq2a1"]),
 N("aq2a1","c",2,"A ruling about words isn't a ruling about actions",
   "The Air Canada case was about a false statement and a refund. An agent that deletes data, moves money or sends messages raises harder questions: how the cost splits between the developer, the deploying company and the user who granted access, and whether contracts can push the risk onto users. Nothing in that ruling answers them.",
   ["aircanada_aba"],["aq2a1a"]),
 N("aq2a1a","d",2,"Contracts and insurance have sorted out new tools before",
   "Employers already answer for what employees do, and businesses insure against operator error. An agent can be treated the same way, with the deployer liable first and free to recover from the vendor under contract. The cost-split question is real, but it is the kind commercial law settles case by case.",
   None,None,
   cx="Whether existing liability rules stretch to agents' actions or need new ones.",
   tk="Both sides accept that the deploying company is first in line. They differ on whether that is enough when the person who granted the agent access is an individual rather than a company.",
   kind="prediction"),
]
t={"id":"agents","area":"everyday","open":"question","name":"Should AI agents be allowed to act on their own?","sides":["Critic","Defender"],"lenses":[],"nodes":nodes}
json.dump(t,open('data/threads/agents.json','w'),indent=1,ensure_ascii=False)
o=json.load(open('data/order.json'))
if 'agents' not in o: o.insert(o.index('trust')+1,'agents')
json.dump(o,open('data/order.json','w'),indent=1)
def add_xr(tid,nid,to,note):
    f=f'data/threads/{tid}.json'; d=json.load(open(f))
    for n in d['nodes']:
        if n['id']==nid: n.setdefault('xr',[]).append({"to":to,"note":note})
    json.dump(d,open(f,'w'),indent=1,ensure_ascii=False)
add_xr('trust','tr0','aq1a','What happens when the AI is allowed to act, not just answer')
add_xr('responsible','rs0','aq2','The case of AI agents that take actions')
p=json.load(open('data/perspectives.json'))
for x in p:
    if x['id'] in('builders','pragmatists','companycritics') and 'agents' not in x['threads']: x['threads'].append('agents')
json.dump(p,open('data/perspectives.json','w'),indent=1,ensure_ascii=False)
