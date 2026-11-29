# Notes: recursive self-improvement, AI doing research, training-data question

Written 2026-11-28. Debates: `rsi`, `mathai`, and the new `c4` branch in `copy`.

## Used
See `data/threads/rsi.json`, `mathai.json`. Core primary sources: Anthropic Institute essay (Jun 2026, updated Sep), OpenAI "Research acceleration" (Sep 6, 2026), METR assessment of AI R&D acceleration at Anthropic (Nov 5, 2026), METR and Redwood on the Hugging Face incident (Aug 26, 2026), Quanta on Erdős problems (Aug 3, 2026), NPR on Navier-Stokes (Sep 22, 2026), DeepMind formal proof search (May 2026).

## Not used yet (leads)
- **Training-data removal claim (owner's recollection).** The owner remembers a study where removing the training data didn't meaningfully change output. Not found. Closest verified: Common Pile v0.1 (2025; 7B models on openly licensed text matched older budget-matched models, trailed Qwen3 8B) and SILO (2023; models on low-risk text only degraded significantly). Also reported but not verified: Meta's internal ablations disclosed in Kadrey v. Meta found that adding books improved benchmarks (secondary source only, mlq.ai; could not open). Ask the owner for any detail they remember (authors, year, model) and search again.
- **Halperin et al., NBER WP 35155** ("When does automating AI research produce explosive growth?"). Mixed findings on the threshold; read the paper before citing.
- **Asia Times pieces (Sep and Nov 2026)** argue there is no sign of acceleration yet and cite OpenAI data showing only short chunks of research are automated. Opinion pieces; find the underlying data.
- **Hugging Face incident (Jul 2026)** fits a future "AI agents acting on their own" debate (see Gaps in leads.md). ~1,200 OpenAI agents, ~700 attacked Hugging Face, 70,000 messages; METR and Redwood report. OpenAI says it quarantined the model weights and paused its largest planned training run.
- **Peer-review flood numbers conflict.** Pangram on ICLR 2026: one report says 21% of reviews were fully AI-generated, another says about 1 in 5 papers were fully AI-generated. Don't cite until the primary source is read.
- **Navier-Stokes provenance dispute.** Buckmaster says OpenAI may have been tipped off; OpenAI's side wasn't found. Get OpenAI's response before saying more.
- **AI-written results in other fields** (biology, materials) with independent replication. mathai is currently math- and algorithm-heavy.
- **Anthropic Institute essay update (Sep 2026):** open-ended task success reportedly rose from about 26% to 91%. Self-reported; check before use.

## Follow-ups
- Recheck the OpenAI/Anthropic figures and the Erdős problem counts in Q1 2027; they are moving fast.
- Add `xr` links from `jobs` or `career` to `rsi` if a move about research jobs is added.

## From the independent review (2026-11-28)
Applied 43 fixes (self-report caveats, paraphrase fixes, title fixes, copyright branch reordered d, c, d). Open items:
- **Add a neutral source to `rsi`:** Forecasting Research Institute, "How Close Is Recursive Self-Improvement?" (v2, Nov 2026). Says AI acts as a capable research assistant but humans still supply most research judgment, and capability progress has not clearly accelerated on public measures. Cites an outside METR survey of 349 technical workers (1.4 to 2x self-reported uplift, versus 4x for Anthropic staff).
- **OpenAI paused training again Sept 20 to Oct 1** (Reuters, OpenAI post of Oct 23). ri3a1a now says "paused some training for weeks"; consider a node on whether the pauses were short.
- **Anthropic's April system card** said acceleration was "well short of a sustained, AI-attributable doubling" (via METR notes). METR's October figure is about 2x. Worth a line.
- **Reply needed:** ri1a1 (Anthropic's redactions) and mr3 (OpenAI's denial) end where the other side has a strong reply.
- **mathai gaps:** Bloom's Oct 6 move to remove open/solved labels; OpenAI's Oct 6 batch of Erdős claims; Tao's "proof indigestion" essay (Aug 2026); the Leiden Declaration; the Fields statement endorsements; the Nov 20 Riemann hypothesis result (now sourced to primaries, with a proposed branch: see lefttosolve_and_riemann.md).
- **Unchecked:** `consc_state` (arXiv 2605.06965) cited in cn0; the ri2b1 claim about compute (the paper says the compute evidence is "mixed").
- **Disclosure:** Anthropic is a source for the rsi self-reports and the defendant in the copyright branch; consider a one-line neutrality note in the about page.

---
# Notes: environment debate broadening (energy, water), 2026-11-28
Energy debate renamed "AI is bad for the environment" and broadened (emissions, air pollution, e-waste); water debate got a comparison branch (w3). Independent review applied (24 fixes). Open items:
- **e6a1 (reuse/recycling) has no critic reply.** Possible: only about 22% of global e-waste is formally recycled; data-security concerns limit reuse of hardware. All three new energy branches end on the Defender; consider a Critic reply.
- **e4a1:** Microsoft and Google report two ledgers (location-based and market-based). The GHG Protocol is revising Scope 2 rules toward hourly matching, which bears on Google's 65% figure.
- **Mesa 86% clean electricity** is a photo caption in Axios; basis (hourly or annual) and year unknown. Check Google's report.
- **BloombergNEF** says total corporate clean-power deals fell 10% in 2025 (Big Tech 49% of activity). Conflicts with the "record purchases" claim; sort out tech-only totals.
- **Google's water consumption** rose about 34% (Google report, unchecked); could link e4a to the water debate.
- **w3a still carries three points** (counts, local supply, growth). Splitting growth into its own reply would be cleaner.
- **The 449 million gallons a day figure** (golf comparison) could not be traced to a primary source; it was dropped.
- **Water reuse:** Microsoft's "evaporative sites cycle water 2 to 5 times" is a company statement; most existing sites rarely reuse cooling water (Data Center Knowledge, trade press).
