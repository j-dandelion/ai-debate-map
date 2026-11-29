import json
S=json.load(open('data/sources.json'))
S.update({
 "tc_pentagon":{"title":"TechCrunch: Anthropic vs. the Pentagon, what's actually at stake (Feb 27, 2026)","url":"https://techcrunch.com/2026/02/27/anthropic-vs-the-pentagon-whats-actually-at-stake"},
 "rosen_ox":{"title":"Brianna Rosen, University of Oxford (opinion): the Pentagon and Anthropic dispute (Mar 2026)","url":"https://www.ox.ac.uk/node/8796230"},
 "npr_lin_aug":{"title":"NPR: Judge says Pentagon's measures against Anthropic were illegal and baseless (Aug 28, 2026)","url":"https://npr.org/2026/08/28/nx-s1-5947761/judge-pentagon-anthropic-illegal"},
 "taft_lin":{"title":"Taft: Federal court rules the Anthropic supply chain designation was unlawful retaliation (Aug 2026)","url":"https://www.taftlaw.com/news-events/law-bulletins/federal-court-rules-governments-anthropic-supply-chain-designation-was-unlawful-retaliation-what-government-contractors-need-to-know/"},
 "fastco_dc":{"title":"Fast Company: Federal court allows the US government to label Anthropic a supply chain risk (Sep 2026)","url":"https://fastcompany.com/91613459/anthropic-supply-chain-risk-lawsuit-pentagon"},
 "techspot_lin":{"title":"TechSpot: Judge strikes down Anthropic blacklist (Aug 2026)","url":"https://www.techspot.com/news/113655-judge-strikes-down-anthropic-blacklist-government-retaliated-over.html"},
})
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
CK="2026-11"
def N(id,w,s,t,x,src=None,n=None,**k):
    d={"id":id,"w":w,"t":t,"x":x}
    if s: d["s"]=s
    if src: d["src"]=src
    d["n"]=n or []; d.update(k); d["checked"]=CK; return d
nodes=[
 N("mc0","q",None,"Should AI companies be able to limit how the military uses their models?",
   "In early 2026 Anthropic refused to let the US military use its Claude models for mass surveillance of Americans or for fully autonomous weapons, and the Pentagon wanted 'any lawful use'. Behind the dispute is a general question: who decides what AI may be used for in war, the company that built it or the government that buys it?",
   None,["mc1","mc2"]),
 N("mc1","c",2,"Makers know the limits of what they built",
   "Anthropic said its models aren't yet capable enough to support mass surveillance or fully autonomous weapons safely, citing the risk of misidentifying a target, escalating a conflict or making a lethal decision that can't be reversed. It said these were not permanent limits. (Anthropic is a party to this dispute; see the note on this debate.)",
   ["tc_pentagon"],["mc1a"],
   xr=[{"to":"ml0","note":"The wider debate on machines deciding to kill"}]),
 N("mc1a","d",2,"Elected officials, not vendors, decide how the military operates",
   "Defense Secretary Hegseth argued the Pentagon shouldn't be limited by a vendor's rules and should be able to use the technology for any lawful use. A Pentagon spokesperson said the department had no interest in mass domestic surveillance or autonomous weapons, and that it would not let any company dictate how it makes operational decisions.",
   ["tc_pentagon"],["mc1a1"]),
 N("mc1a1","c",2,"If those uses are off the table anyway, writing it down costs nothing",
   "If the department doesn't intend them, a contract clause says so at no cost. An Oxford researcher argues, in an opinion piece, that company usage policies are a weak substitute for law, but that the main rule now, a 2023 Pentagon directive, is internal policy rather than statute and so can be changed by the department itself.",
   ["rosen_ox"],["mc1a1a"]),
 N("mc1a1a","d",2,"A supplier that can set conditions mid-operation is a dependency",
   "Military planners need to know a tool will be available when it matters, and each vendor would set different limits. The same Oxford piece notes that a January 2026 Pentagon strategy memo directed 'any lawful use' language into AI contracts, and quotes the memo's view that the risks of not moving fast enough outweigh the risks of imperfect alignment.",
   ["rosen_ox"],None,
   cx="Whether limits on military AI should come from companies' contracts or from law.",
   tk="Both sides are partly pointing at the same gap: there is little statute on military AI, so someone's policy fills it. They disagree about whose, and about whether a written limit is a safeguard or a dependency.",
   kind="values"),
 N("mc2","c",2,"Punishing a company for its limits warns every lab",
   "In early 2026 the Pentagon declared Anthropic a supply chain risk, a designation historically aimed at vendors tied to adversaries such as Huawei, and President Trump ordered federal agencies to stop using it. In August 2026 a federal judge in California ruled the designation illegal retaliation that violated the First Amendment, and the government was expected to appeal.",
   ["rosen_ox","npr_lin_aug"],["mc2a"]),
 N("mc2a","d",2,"Not buying from a vendor is an ordinary procurement choice",
   "A government can decline to buy from a supplier whose terms it rejects, and Hegseth said the department would move away from Anthropic within six months. The legal fight is over the further step of branding the company a risk and barring military contractors from dealing with it. On a separate statute, a federal appeals court in Washington ruled 2-1 for the government in September 2026.",
   ["rosen_ox","fastco_dc"],["mc2a1"]),
 N("mc2a1","c",2,"The judge found the stated reason slim",
   "The California judge called the evidence that Anthropic was a national-security risk 'slim', and the record showed its public statements were a substantial motivating factor in the designation. She also noted the government's continued use of the technology undercut the claimed risk. The company's objections concerned how its models would be used, not any security flaw.",
   ["npr_lin_aug","taft_lin","techspot_lin"],None,
   cx="Whether a government can brand a domestic supplier a security risk because of the limits it sets.",
   tk="The courts have so far split by statute: one judge found the designation illegal retaliation, and a divided appeals panel allowed it under a broader provision. Who sets limits on military AI remains unsettled, and appeals may still change the picture.",
   kind="facts"),
]
t={"id":"milcos","area":"policy","open":"question","name":"Should AI companies be able to limit how the military uses their models?","sides":["Critic","Defender"],"lenses":[],"nodes":nodes,
 "balance":"Anthropic, maker of Claude, is a party to this dispute, and Claude models helped draft this map. Every claim here comes from third-party reporting or court records and was fact-checked by a reviewer who did not write it. Each branch ends with one side's reply and the other's last word, and the take stays neutral on who should set the limits."}
json.dump(t,open('data/threads/milcos.json','w'),indent=1,ensure_ascii=False)
o=json.load(open('data/order.json'))
if 'milcos' not in o: o.insert(o.index('military')+1,'milcos')
json.dump(o,open('data/order.json','w'),indent=1)
def add_xr(tid,nid,to,note):
    f=f'data/threads/{tid}.json'; d=json.load(open(f))
    for n in d['nodes']:
        if n['id']==nid: n.setdefault('xr',[]).append({"to":to,"note":note})
    json.dump(d,open(f,'w'),indent=1,ensure_ascii=False)
add_xr('military','ml2a','mc1a1','Who sets the rules when treaties and statute are missing')
add_xr('race','rc5','mc2','A concrete case of how racing and company limits collide')
p=json.load(open('data/perspectives.json'))
for x in p:
    if x['id'] in('natsec','companycritics','civlib') and 'milcos' not in x['threads']: x['threads'].append('milcos')
json.dump(p,open('data/perspectives.json','w'),indent=1,ensure_ascii=False)
