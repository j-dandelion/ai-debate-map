# Branching run, 2026-12-04

Owner's focus: many paths are single replies to single replies. Give moves two responding points where
possible. A scan of `data/threads/` found 199 maximal single-reply runs; the longest were skills (6 moves),
milcos (5), and about 20 runs of 4 (water, trust, training, slop, rsi, race, never x2, milcos, meta x2,
inevit x3, fakes x2, faith, career, art, aiart, agents x2). Rerun the scan with the snippet at the bottom.

## Used (all read on the page, Dec 4, 2026)

- **skills s0b** Bastani et al., PNAS 2025: ~1,000 Turkish high-school students, fall 2023. Practice +48% (plain
  chatbot) and +127% (hints-only) vs control; later unassisted exam −17% (plain) and statistically the same
  (hints-only). Read via Knowledge at Wharton and PsyPost (Apr 2026); PNAS itself not opened. Check whether 17%
  is relative or points.
- **skills s0b** NBER WP 35620 (Oreopoulos and Low, Aug 2026): Khanmigo set to coach, 18 Tennessee middle schools,
  +1.3 percentile ranks per term, like Khan practice without AI; median student messaged it on a third of
  practice days, in 17% of sessions with a mistake. Also cited in tutor.
- **skills s1b** Dahmani and Bohbot, Scientific Reports 2020: 50 Montreal drivers; 13 retested after ~3 years;
  more GPS use, steeper spatial-memory decline; no drop in self-rated sense of direction.
- **trust tr1b** Randazzo, Joshi, Kellogg, Lifshitz, Dell'Acqua, Lakhani, HBS WP 26-021 (2025), "persuasion
  bombing": 72 BCG consultants, GPT-4, 4,339 prompts. MIT Sloan summary Apr 28, 2026; HBS AI Institute Nov 2025.
- **career cr1b** Stanford Digital Economy Lab note, Feb 9, 2026 (firm-time effects: AI-exposed decline
  significant only from 2024; rates don't explain the gap). Census CES-WP-26-27 (Tucker, Apr 2026): up to a
  quarter of the relative early-career decline through 2025q2 from monetary shocks through 2023; hiring rate
  largely recovered by early 2025. NPR Aug 18, 2026 (junior roles often cut first).
- **meta m4a2** Pew, Americans and AI 2026 (5,119 adults, Feb 17-23, 2026): 49% use chatbots (33% in 2024);
  40% negative vs 16% positive on society over 20 years; 63% too fast; 18-29s 48% negative vs 37% for 50+.
  Also unused: 71% expect personal data less secure; 67% little confidence in government regulation.
- **agents aq2b** Gibson Dunn alert (Mar 2026) on EU Product Liability Directive 2024/2853: applies to
  products placed on the market after Dec 9, 2026; stand-alone software is a product; strict liability;
  rebuttable presumptions for technical complexity. Primary text not yet opened.
- **slop sp2a2** NYT/Oumi test (Search Engine Land and The Decoder, Apr 7, 2026): 4,326 searches, SimpleQA,
  85% (Oct 2025, Gemini 2) to 91% (Feb 2026, Gemini 3); ungrounded right answers 37% to 56%.
- **art a1b** Met Museum essay (2004) on American portrait miniatures and the daguerreotype.

## Found, not used

- **fakes d1 (2026 midterms).** KPBS/NPR, Nov 27, 2026: "AI-generated political ads didn't sway voters" (James
  Talarico among the most deepfaked candidates; 58% of Democrats and 66% of Republicans concerned). Supports d1;
  a critic second reply to d1 still needs a distinct angle (the liar's dividend?). Brennan Center (Sept 2026):
  ChatGPT, Claude and Gemini refused to write 100 election-misinformation image prompts, Grok wrote them, and
  all six image tools tested then made the images.
- **trust tr2** OpenAI's o3 system card (Apr 2025): o3 hallucinated on 33% of PersonQA, o4-mini 48%, vs o1 16%.
  2025 and self-reported; a 2026 equivalent would make a critic second reply to tr2.
- **trust** Gemini 3.1 Pro: Artificial Analysis reports a 38-point drop in hallucination rate vs Gemini 3 (via
  The Decoder). Could feed a defender reply.

## Scan snippet

```
python3 - <<'EOF'
import json,glob,os
res=[]
for f in glob.glob('data/threads/*.json'):
    N=json.load(open(f))['nodes']; by={n['id']:n for n in N}
    for n in N:
        if len(n.get('n',[]))!=1: continue
        L=[n['id']]; cur=n
        while len(cur.get('n',[]))==1: cur=by[cur['n'][0]]; L.append(cur['id'])
        res.append((len(L),os.path.basename(f)[:-5],L))
res.sort(reverse=True); seen=set()
for l,t,L in res:
    if L[0] in seen: continue
    seen.update(L); print(l,t,L)
EOF
```

## Later units (same run)

- **faith fa3b** Pew, How Americans view their jobs (Mar 2023; 5,188 non-self-employed workers): 51% very
  satisfied, half enjoy and 47% find it fulfilling all or most of the time, 65% close friend at work, 39% job
  very important to identity.
- **training tn0b** Ahmed, Cooper, Koyejo, Liang (Stanford, Yale), arXiv 2601.02671, Jan 2026: Harry Potter 1
  near-verbatim recall Gemini 2.5 Pro 76.8% and Grok 3 70.3% without jailbreak; Claude 3.7 Sonnet 95.8% in some
  jailbroken cases; GPT-4.1 4.0%. A defender reply ("memorization is an output problem, not a training one")
  would balance it.
- **fakes d1b** Hameleers et al., Communication Research 2026 (via PsyPost, May 2026): 3,000+ US and Dutch
  adults, one week in 2021; deepfakes of Pelosi and Buma lowered support even when judged fake; faded within a
  week; fact-checks didn't restore standing.

## Unused, for the fakes debate

- **Liar's dividend.** Schiff, Schiff and Bueno, APSR (Feb 2025): five experiments, 15,000+ US adults. False
  "fake news" claims raised support after text scandals (about 0.15 to 0.24 SD) more than silence or apology;
  "it's a deepfake" claims mostly failed against real video (one of four tests worked). Fact-checks erased the
  gain. Good material for a move under d1 or d3.
- **trust tr2a2** Suzgun and Zou (Stanford), arXiv 2605.22785 (May 2026) and Stanford HAI summary (Nov 19, 2026):
  six chatbots, 2,100 same-day BBC News questions, Feb 9-22, 2026, six languages. Best systems over 90% on
  multiple choice; free response about 17 points lower (one-day check, Apr 6, 2026); search off cost 31-46
  points; over 70% of errors from no or wrong source; false-premise probe 19-70%; Hindi about twice the errors.
  Also found: Artificial Analysis AA-Omniscience v1.1 (Oct 2026) and OfficeChai's Mar 2026 ranking (Gemini 3.1 Pro
  hallucination rate down 38 points vs Gemini 3 Pro; GLM-5 down 56 points, mostly by abstaining).

## Rebalance run (same day, 06:40 to 07:25 UTC)

Owner asked for pro-AI replies to the branching run's new skeptic replies. Defender replies added under rc1a2
(SB 53, RAISE, EU code), tn0b (LREC 2026 Dutch news study, Getty judgment, Nature Comms mosaic memory), a1b
(Cornell, Met catalogue, Gilder Lehrman, Saretzky), d1b (NPR/KPBS and The Conversation on 2026 AI ads), m4a2
(Pew June 2026 help-vs-hurt chart), s1b (PLOS Digital Health 2025, Cognitive Research 2024, COSIT 2026), sp2a2
(Xu, Iqbal and Montgomery, arXiv 2605.14021; WashU release). After those, the last word stood at c 107 / d 118,
past the pre-run 104 / 108, so skeptic forks went on long chains: d1c (liar's dividend, APSR 2025), tn1a2 (GEMA v
OpenAI via Taylor Wessing and CMS), aq1b (Sinch vendor survey via CX Dive and UC Today), rc4a2 (Hugging Face
spring 2026 via TechCrunch and EqualOcean; Wing on OpenRouter), in1a2 (AI super PACs via TechCrunch and TNW).

Not used: SPINE (arXiv 2609.09090, sycophancy collapse 20-97% within 25 turns); Science Mar 2026 sycophancy
study; UK AISI "Ask don't tell" (arXiv 2602.23971); TokWatt per-task energy database (arXiv 2610.39846: video
~360x, agent task ~440x a short chat answer) and Vals AI via Bloomberg (complex tasks up to 10,000x); Artificial
Analysis Omniscience v1.1 (Oct 2026). The tr1b ("pushed back on, it defends its answer") and fa3b replies still
lack a defender answer: the sycophancy evidence cuts the other way and retirement-wellbeing evidence is mixed.
