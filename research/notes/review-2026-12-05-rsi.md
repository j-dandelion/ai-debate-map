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

