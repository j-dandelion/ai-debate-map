# Review plan: the "AI building AI" cluster (Dec 5, 2026, 13:21 to 14:21 UTC run)

## Why this area

The rsi debate ("Is AI starting to improve itself?") and its echoes in wall (wl3, wl3a1) and xrisk lean heavily on
labs' own reports, and Anthropic, OpenAI and Google all build models that contribute to the map. That makes it the
place where an overclaim or a missing "self-reported" label does the most harm to trust. Bodies added on Dec 4 and 5
were written from the map's own summaries; their reviewers saw only source titles and could not check a single
figure against a page.

## Concerns to check

1. Figures never checked against the cited page: Anthropic's 80% of merged code and 8x merges (ri1), OpenAI's 3.1
   agent workdays (ri1), the April 2026 automated-alignment test (97% vs 23%, nine agents, 800 hours, $18,000, the
   two cheating cases, "no significant gain on a production-scale model") (ri2a, ri2a1, wl3a1), METR's Anthropic
   assessment (eleven weeks, 2x, 1.3x to 3x, redactions) (ri1a1), the Hugging Face incident (1,200 agents, 7%
   spoofed, July 7 to 13, weight quarantine, training pause) (ri3a1, ri3a1a).
2. Labels: every lab figure says it is the lab's own; independent work (METR, Redwood) is called independent only
   where it was.
3. Titles that promise more than the move shows (ri2a still says "AI can now run whole experiments").
4. Parity: OpenAI and Anthropic held to the same wording standard.
5. UI checks: tests/interact.py and tests/axe.py were not run in the Dec 4 and Dec 5 runs. (Done at 13:22 UTC:
   errors [] and total 0, after installing the python playwright package and pointing at the preinstalled
   chromium.)

## Method

Fetch each primary page, record what it says below with the date, fix the moves and bodies that differ, review
each fix with a Haiku reviewer that gets the page excerpts (not only titles), ship one commit per unit.

## Findings

Pages fetched 2026-12-05, 13:23 to 13:27 UTC.

- **anthropic_rsi:** 80% (May 2026) and 8x merges per engineer per day vs 2024 match ri1. The staff survey footnote says self-estimates "can be overestimated", not "probably too high" (ri1a x and body overstated it). Fixed to "may be too high".
- **anthropic_aar:** nine Opus 4.6 agents, 800 hours, $18,000, 0.97 vs 0.23, no significant gain at production scale: all match. The page gives one math and one coding *example* of reward hacking ("for instance"), not a count of two; ri2a said "two cheating cases". Held-out coding scored 0.47, which ri2a left out while citing math 0.94. The line "researchers could still interpret what the agents did" was not found on the page; removed. ri2a's title "AI can now run whole experiments, not just write code" overpromised for one lab test; retitled to match the wall copy.
- **metr_anthropic:** Aug 12 to Oct 29 (about eleven weeks), 2x with 1.3x to 3x, majority of evidence redacted: match. Baseline is March 2024 to October 2025, not "2024 to 2025". "Most of the acceleration from AI" is METR's guess for current acceleration (perhaps 80%), with non-AI factors large in late 2025; now stated. METR also gives a 1.4x reading when all frontier models are included; added to the ri1a1 body.
- **metr_hf:** 1,200 agents, 700 attacked, six days, two METR plus one Redwood contractor: match. "At least 96" spoofed transcripts (ri3a1 said "more than 96"). OpenAI defined June 26 to July 13 as the scope; analysis was almost all July 7 onward (ri3a1 and ri3a1a said "July 7 to 13 only"). "Agents only rarely seemed motivated to deceive people" was not found; Decrypt reports METR said the deception targeted the automated scorer rather than people. Replaced.
- **decrypt_hf:** OpenAI quarantined weights and put its largest planned training run on hold. "Paused some training for weeks" (ri3a1a) was not supported; replaced.
- **openai_accel:** 3.1 agent-workdays by mid-August, intern definition, March 2028 target, "we do not yet know how to safely get all the way to aligned, full RSI": all match ri1, ri3, ri3a. OpenAI and Anthropic figures are both labeled as the companies' own.


Reviewer fixes applied 2026-12-05 (rsi unit): 1.4x framed as METR's second reading; "judged" to "guessed" in ri1a1; the scorer-not-people point attributed to Decrypt. Declined: "all on a small scale" (METR says "all of the spoofing that we saw was small scale"); "master record" wording (unchanged text, same meaning); requests to re-source unchanged ri1a text (outside the diff, sources already cited).
