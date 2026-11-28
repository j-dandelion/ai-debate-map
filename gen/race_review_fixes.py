# One-time edit (2026-11-28): apply independent-review fixes to the race expansion. Already applied; do not re-run.
import json
def load(p):
    raw=open(p).read(); return json.loads(raw),raw
def save(p,o,raw):
    json.dump(o,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n" if raw.endswith("\n") else "")
S,sr=load('data/sources.json')
S['brennan_dhs']={"title":"Brennan Center (civil-liberties research group): DHS's AI inventory reveals the limits of federal AI transparency law (Oct 2026)","url":"https://www.brennancenter.org/our-work/analysis-opinion/dhss-ai-inventory-reveals-limits-federal-ai-transparency-law"}
S['beraja_yang']={"title":"Beraja, Yang and Yuchtman: Data-intensive innovation and the state, evidence from AI firms in China (Review of Economic Studies, 2023)","url":"https://doi.org/10.1093/restud/rdac056"}
save('data/sources.json',S,sr)
T,tr=load('data/threads/race.json'); N={n['id']:n for n in T['nodes']}
def setn(i,**kw):
    for k,v in kw.items(): N[i][k]=v
setn('rc3',x="The argument sets democratic governments against authoritarian ones. But the leading US models come from private companies, and the US government is itself adopting AI surveillance. The Brennan Center, a civil-liberties research group, reports that immigration agents use a face-recognition app on people they stop, and that a 2025 White House budget-office memo, otherwise similar to a 2024 one, cut some protections such as requiring agencies to measure and mitigate bias. A 2025 legal study argues that China's state is usually a non-controlling investor in its AI firms and that limits on data sharing apply in practice.",
     src=["brennan_dhs","cheng_lim"])
setn('rc3a',t="The differences are real: censorship rules, required cooperation and independent courts",
     x="Beijing requires generative AI to follow \"core socialist values\", and the Financial Times reported in 2024 that regulators test models on politics and Xi Jinping, and that popular chatbots decline topics such as Tiananmen. Testimony to a US commission argues that China's National Intelligence Law obliges companies to cooperate with intelligence work with no independent court limiting state access, while US firms face warrants, court orders and independent judicial review and publish transparency reports. It notes that Jeremy Daum of China Law Translate reads that law more narrowly. A peer-reviewed study found that Chinese facial-recognition firms gain from government surveillance data through public-security contracts. In the US, the ACLU has sued over immigration-enforcement practices that include facial scans.",
     src=["techcrunch_cn_genai","euronews_cac","cory_uscc","beraja_yang","techpolicy_dhs"])
setn('rc3a1',x="Grant that the systems differ. It still has to be shown that moving first is what keeps democratic values ahead. Mathew Burrows of the Stimson Center argues that the race will be decided by trusted deployment, with safety evaluation, transparent governance and worker protections, and says Western governments should resist simply copying China's model. On that view, trust and careful use matter more than speed.")
setn('rc4',x="The argument says falling behind means China sets the terms, but it never says what winning is: the best single model, the widest everyday use, or military advantage. Estimates of the lead also differ. After the September 2026 summit, Trump said the US leads by \"at least a year, maybe a year and a half\", while the case for racing says Chinese models are only months behind. These measure different things, and neither says what winning would mean. A lead of months may not hold.")
setn('rc4a',by="Analysts who see the frontier as decisive",src=["jpm_cfg","takeoff_2026"],
     x="JPMorgan's Center for Geopolitics said in May 2026 that the US remains ahead in frontier models and advanced compute. It describes the US bet as turning that lead into a lasting advantage, and China's as betting on adoption instead. Some supporters add that if AI starts to speed up AI research, an early lead could widen; the self-improvement debate covers whether that is happening.")
setn('rc4a1',by="Analysts who stress adoption over frontier models; CSIS's own reading is mixed",src=["stimson_burrows","csis_hedged","jpm_cfg"],
     x="Some analysts, such as Stimson's Mathew Burrows, argue the lasting advantage comes from how widely AI is used, and that China may be years ahead on that. CSIS found the data mixed. A 2024 survey by the software firm SAS had 83% of Chinese organizations using generative AI against 65% of US ones, though the US was marginally ahead in full implementation, and Microsoft's estimate had 15.4% of working-age people in China using AI against 26.3% in the US. CSIS concluded that it is unclear China has an advantage in adoption.")
setn('rc5',x="The argument sets building faster against falling behind. But in September 2026 the two governments agreed to set up a channel for AI incidents and a dialogue on AI risks, and in 2024 Biden and Xi affirmed that humans, not AI, should decide on using nuclear weapons. Trump said the US would not slow its AI work. Such channels have precedent: a 1963 US-Soviet hotline was followed in 1987 by Nuclear Risk Reduction Centers, set up while the rivals kept competing.")
setn('rc5a',by="Some arms-control analysts; defenders of the race argument",
     x="The September channel is for incident reporting and risk discussion, not limits on development. China's readout of the summit was one page and light on details, and no method for verification has been published. Brookings commentators say the dialogue should stay a modest exchange of technical practices rather than an arms-control deal. Trump said the US would rather not integrate while it leads.")
# pre-existing first-person takes
N['rc1a1']['tk']="They can, but only with deliberate effort. Framing it as a race tends to make every safety step look like a gift to rivals."
N['rc2a']['tk']="One reasonable position is that democracies should lead, and that leading should include safety and rights too."
save('data/threads/race.json',T,tr)
