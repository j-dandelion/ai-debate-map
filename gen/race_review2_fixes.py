# One-time edit (2026-11-28): review fixes for rc3a1a, rc6, rc6a. Already applied; do not re-run.
import json
p='data/threads/race.json'; raw=open(p).read(); T=json.loads(raw); N={n['id']:n for n in T['nodes']}
N['rc3a1a'].update(t="Models that spread widely set the defaults abroad",
 x="Speed matters because the model that spreads widest sets the defaults. Microsoft, a US company, reported in January 2026 that DeepSeek, an open-source Chinese model, is gaining popularity in Africa, helped by partnerships with firms such as Huawei, and has its strongest adoption in China, Russia, Iran, Cuba and Belarus. Supporters of the race argument say countries tend to adopt models that are cheap, capable and easy to get, so the makers of those models shape the defaults, including rules on speech and data.")
N['rc6'].update(by="Critics of the two-country framing; analysts of AI adoption",
 x="The argument pictures a US-China contest, but many other countries use and buy AI. In Microsoft's data the United Arab Emirates had the highest adoption at the end of 2025, with 64.0% of working-age people using AI, ahead of Singapore at 60.9% and well above the US at 28.3%. On this view, those buyers' choices help decide which models spread.")
N['rc6a'].update(t="Computing power and the best models sit mostly in two countries",
 x="Microsoft's November 2025 report said the US and China together host 86% of the world's data-center capacity, and that the US remains at the frontier with China trailing by less than six months. The article does not state how either figure was measured. On this view many countries use AI, but few can build the most capable systems, so the terms are set in two places.",
 kind="values")
json.dump(T,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
