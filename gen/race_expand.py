# One-time edit (2026-11-28): expand the race debate (three new critic branches). Already applied; do not re-run.
import json
def load(p):
    raw=open(p).read(); return json.loads(raw),raw
def save(p,o,raw):
    json.dump(o,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n" if raw.endswith("\n") else "")

S,sraw=load('data/sources.json')
NEWSRC={
"brennan_dhs":("Brennan Center: DHS's AI surveillance tools and weakened oversight (Oct 2026)","https://www.brennancenter.org/es/node/12560"),
"cheng_lim":("ECGI: Cheng and Lim, state and private AI firms in China (2025)","https://www.ecgi.global/sites/default/files/2025-09/ai-development-path.pdf"),
"techcrunch_cn_genai":("TechCrunch: China's provisional rules for generative AI (Jul 2023)","https://techcrunch.com/2023/07/13/china-unveils-provisional-rules-for-generative-ai-services"),
"euronews_cac":("Euronews, citing the Financial Times: China tests AI models (Jul 2024)","https://www.euronews.com/2024/07/18/communist-ai-china-using-censors-to-test-if-ai-models-embody-core-socialist-values-report"),
"cory_uscc":("Nigel Cory, testimony to the US-China Economic and Security Review Commission (Apr 2026)","https://www.uscc.gov/sites/default/files/2026-04/Nigel_Cory_Testimony.pdf"),
"techpolicy_dhs":("Tech Policy Press: DHS AI surveillance arsenal grows (Feb 2026)","https://techpolicy.press/dhs-ai-surveillance-arsenal-grows-as-agency-defies-courts"),
"stimson_burrows":("Stimson Center: America is running the wrong AI race (Jan 2026)","https://stimson.org/2026/america-is-running-the-wrong-ai-race"),
"pbs_summit":("AP via PBS: US and China agree to set up an AI safety channel (Sep 2026)","https://www.pbs.org/newshour/world/china-and-u-s-agree-to-establish-ai-safety-channel-and-continue-trade-and-military-talks"),
"jpm_cfg":("JPMorgan Chase Center for Geopolitics: Beyond the benchmarks (May 2026)","https://www.jpmorganchase.com/center-for-geopolitics/insights/cfg-us-china-report"),
"csis_hedged":("CSIS: Hedged bets on the US-China AI race (Jan 2026)","https://www.csis.org/blogs/charting-geoeconomics/hedged-bets-us-china-ai-race"),
"brookings_uschina":("Brookings: How the US and China can cooperate to reduce urgent AI risks (Jul 2026)","https://brookings.edu/articles/how-the-us-and-china-can-cooperate-to-reduce-urgent-ai-risks"),
"warrocks_aihotline":("War on Rocks: Can Washington and China build confidence around AI and stability?","https://warontherocks.com/can-washington-and-china-build-confidence-around-ai-and-stability/"),
}
for k,(t,u) in NEWSRC.items():
    assert k not in S,k
    S[k]={"title":t,"url":u}
save('data/sources.json',S,sraw)

T,traw=load('data/threads/race.json')
N={n['id']:n for n in T['nodes']}
def mv(i,w,t,x,by,src,n,xr=None,leaf=None):
    d={"id":i,"w":w,"s":2,"t":t,"x":x,"by":by,"src":src,"n":n}
    if xr: d["xr"]=xr
    if leaf: d.update({"cx":leaf[0],"tk":leaf[1],"kind":leaf[2]})
    d["checked"]="2026-11"; return d
new=[
mv("rc3","c","The democracy-versus-dictatorship split is messier than the slogan",
 "The argument treats US labs as the democratic side and Chinese labs as the regime's. But the leading US models are built by private companies, and the US government is itself adopting AI surveillance. The Brennan Center reports that immigration agents use a face-recognition app to check people they stop, and that a 2025 memo from the White House budget office dropped protections, such as bias testing, that a 2024 memo had required. A 2025 legal study of Chinese AI firms argues that the Chinese state is usually a non-controlling investor and that legal limits on data sharing apply in practice.",
 "Critics of the 'AI race' framing; civil-liberties groups; some scholars of Chinese governance",["brennan_dhs","cheng_lim"],["rc3a"],
 xr=[{"to":"sv2a","note":"Safeguards on AI surveillance can be removed when priorities change."}]),
mv("rc3a","d","The differences are real: censorship rules, required cooperation and courts",
 "Beijing's rules require generative AI to follow \"core socialist values\", and services need a licence. The Financial Times reported in 2024 that regulators test models on questions about politics and Xi Jinping, and that popular Chinese chatbots decline topics such as Tiananmen. Testimony to a US commission in April 2026 argues that China's National Intelligence Law obliges companies to cooperate with intelligence work, with no independent court or disclosure rule limiting state access, while US firms answer to courts, subpoenas and public transparency reports. Some legal scholars read that law more narrowly. In the US, the ACLU has sued over immigration agents' use of face recognition.",
 "US-China policy analysts; defenders of the race argument",["techcrunch_cn_genai","euronews_cac","cory_uscc","techpolicy_dhs"],["rc3a1"]),
mv("rc3a1","c","The gap in values doesn't settle whether speed is what protects them",
 "Grant that the systems differ. It still has to be shown that moving first is what keeps democratic values ahead. Mathew Burrows of the Stimson Center argues the West should focus on careful deployment, with outside evaluation, red-teaming and worker protections, and he rejects copying China's approach to privacy and civil liberties. On that view the values argument supports building carefully more than building first.",
 "Some strategy analysts",["stimson_burrows"],[],
 leaf=("Whether democratic values are better protected by being first or by how carefully AI is built and used.","Both sides can agree the political systems differ. They disagree about whether speed or careful deployment does more to protect democratic values.","values")),
mv("rc4","c","'Winning' has no clear finish line",
 "The argument says falling behind means China sets the terms, but it never says what winning is: the best single model, the widest everyday use, or military advantage. Estimates of the lead also differ. After the September 2026 summit, Trump said the US was ahead by about a year to a year and a half, while the case for racing says Chinese models are only months behind. A gap that short is hard to call a win.",
 "Strategy analysts who doubt the 'race' framing",["pbs_summit","csis_china"],["rc4a"]),
mv("rc4a","d","The frontier is where a lasting lead would come from",
 "JPMorgan's Center for Geopolitics said in May 2026 that the US remains ahead in frontier models and advanced computing chips. It describes the US strategy as a bet that this lead turns into a lasting strategic advantage. Supporters add that if AI starts to speed up AI research, an early lead could widen instead of shrinking.",
 "Supporters of a frontier-first strategy",["jpm_cfg"],["rc4a1"],
 xr=[{"to":"ri0","note":"Whether AI is speeding up AI research, which would decide if a lead widens."}]),
mv("rc4a1","c","A lead in everyday use may matter more than a lead in models",
 "Some analysts argue the lasting advantage comes from how widely AI is used across the economy, and a January 2026 Stimson piece says China may be years ahead on that. The evidence is mixed. CSIS found that surveys disagree: one had 83% of Chinese organisations using generative AI against 65% of US enterprises, while a Microsoft study found 15.4% of working-age people in China using AI against 26.3% in the US. CSIS concluded that it is unclear China has an advantage in adoption.",
 "Analysts who stress adoption over frontier models",["stimson_burrows","csis_hedged"],[],
 leaf=("Whether the lasting advantage will come from the best model or from how widely AI is used.","The two ways of measuring a lead can point in opposite directions, and today's adoption data doesn't settle which one matters.","prediction")),
mv("rc5","c","Racing and slowing down aren't the only choices",
 "The argument sets building faster against falling behind. But the two governments are already talking. After a September 2026 summit, the US and China agreed to set up a channel for AI incidents and a dialogue on AI risks, and in 2024 Biden and Xi affirmed that humans, not AI, should decide on using nuclear weapons. Neither side slowed down: Trump said the US would not. Incident channels also have precedent, since the 1963 US-Soviet hotline preceded the 1987 risk-reduction centers.",
 "Arms-control and AI-policy analysts",["pbs_summit","brookings_uschina","warrocks_aihotline"],["rc5a"],
 xr=[{"to":"ml2a","note":"The case for a treaty on military AI."},{"to":"x3a1","note":"Whether coordination between rivals is realistic."}]),
mv("rc5a","d","Talks about incidents don't change what each side builds",
 "The September channel covers incident reporting and risk discussion, not limits on development. China's one-page statement was described as light on details, and the reports say nothing about verification. Brookings analysts say the dialogue should stay a modest exchange of technical practices rather than an arms-control deal. Without a way to check, neither side can count on the other slowing down.",
 "Defenders of the race argument; some arms-control analysts",["pbs_summit","brookings_uschina"],[],
 leaf=("Whether a channel for incidents can grow into limits that each side can check.","The talks exist, and the nuclear hotline shows such channels can grow, but today's channel carries no limits on building AI and no announced way to check them.","prediction")),
]
for n in new:
    assert n['id'] not in N
    T['nodes'].append(n)
N={n['id']:n for n in T['nodes']}
N['rc0']['n']=['rc1','rc2','rc3','rc4','rc5']
save('data/threads/race.json',T,traw)

# reciprocal links
for f,nid,to,note in [("military","ml2a","rc5","US-China talks on AI incidents and nuclear command decisions."),("xrisk","x3a1","rc5","The US-China AI channel, a first step and its limits.")]:
    p=f'data/threads/{f}.json'; o,raw=load(p)
    for n in o['nodes']:
        if n['id']==nid: n.setdefault('xr',[]).append({"to":to,"note":note})
    save(p,o,raw)
