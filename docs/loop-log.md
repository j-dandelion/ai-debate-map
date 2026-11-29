# Loop log

One entry per run, newest at the bottom. The format is described in `LOOP.md`, step 7.

## Owner decisions that runs must respect

- Ship without waiting for approval; one commit per unit; never rewrite history (Nov 28, 2026).
- The owner says when to run and for how long; there are no scheduled tasks (Nov 28, 2026).
- Always republish the public page when `data/` or `src/` changes.
- Layout: map and card share the page's section margins; the card is about 46% of the map frame (design A).
- Both "Starts against AI" and "Starts for AI" open with an equally extreme position.

## 2026-11-28: setup

- Built the loop: `LOOP.md`, `scripts/queue.js`, `loop/review.md`, `tests/interact.py`, `tests/axe.py`, and `research/`.
- Starting metrics: 418 moves, 54 debates, 15 moves with in-depth bodies; strong moves 65 skeptical and 30 favorable; last word 71 skeptical and 77 favorable; 0 stale.
- First listening pass: leads recorded in `research/leads.md` and `research/listening.md`.

## 2026-11-28: first unit (owner request)

- **Shipped:** a1a3108, a new debate "AI could be one of the most beneficial technologies ever" (15 moves). The complicity debate's o1 was retitled and now links to it, and the stress-test card points to it. Artifact version 1795872414-52ab.
- **Review:** subagent, approved with 8 fixes, all applied. The main catches: Glasswing's 10,000 figure covers partner software and is self-assessed; the Nigeria English effect is 0.23 SD, not 0.3; zasocitinib came from physics-based modeling, not AI.
- **Owner decision:** the benefits case gets its own debate instead of living only as a reply about complicity.
- **Metrics after:** 433 moves, 55 debates; 22 moves with in-depth bodies (20 of 195 openings and first replies).
- **Open from review:** optimists have the last word in 4 of 6 benefits branches (acceptable while ratings stay balanced; revisit when deepening). Recheck Glasswing and the FDA status in Q1 2027.

## 2026-11-28: second stretch (owner request, one hour)

- **Shipped:** ef5cb8f psychosis debate (new, 8 moves; reviewer fixes in 6e59f54, including the Aarhus usage gap, the sycophancy ranking source, and dropping claims the sources don't support); 9fe1ee4 tractor move in `never`; 90a542d noethics depth (all 9 moves).
- **Benefits depth:** bodies for 8 moves, plus a new `bn5a1` reply on the "next electricity" history. Committed in 9b4f5fa by mistake, alongside the mobile change. A re-review is in progress; any fixes ship as a follow-up commit.
- **Mobile:** 9b4f5fa. Hero and starting cards are more compact. Every navigation path (doors, atlas pills, messy buttons, stress items, perspectives, menu, search, in-sheet replies) now brings the map into view below the top bar. Checked at 390px: `errors []`, axe `total 0`.
- **Process note:** `git add -A` swept an unrelated, unreviewed change into a commit. Stage by path from now on, and run the review before committing a unit.
- **Benefits re-review (done):** independent reviewer with web search only. Verdict: approve with fixes. All 27 fixes applied in 4ed5803, including a corrected Pew measure, the drug timeline, the zasocitinib AI label, the Glasswing description, the new bn5a1 body, and new sources. Two URLs were corrected. `gen/depth_benefits.js` is now marked superseded because re-running it would restore the pre-review text. Artifact version 1795874646-9967.
- **Open from review, not yet done:** the bn1 "why" calls the forecaster's own checks "outside bodies"; the bn2 "peer-reviewed" label on the BCG source needs checking; the bn2 early-trial figure rests on about 10 trials, so the strong rating may be too high; the bn5 "measured gains" line is a model projection; bn1a1 should give GNoME's best defense (736 structures reproduced).

## 2026-11-28: owner direction (10:16)

- **Owner decisions:** treat the project as a group effort (other agents will join; all models credited at final polish), so no single-AI voice or "my maker" lines. Keep takes that don't refer to the author. Mobile starting cards show 3 examples (desktop 5).
- **Done:** 8f1ac3d (framing and mobile cards). 20 takes rewritten, 84 restored; bias note and take label reworded.
- **New content, pending review:** `rsi` (recursive self-improvement, 13 moves), `mathai` (AI doing real research, 9 moves), a training-data branch in `copy` (c4, c4a, c4b), and an in-depth section for the consciousness opening. Cross-links added from `wall`, `agi`, `xrisk`, `slowing`, `race`, `hype`, `benefits`.
- **Note:** the training-data study the owner remembered was not found. The closest verified results are in the `copy` branch and in research/notes/rsi_math.md.
- **Shipped 2026-11-28 (03a173c):** independent review applied (43 fixes). `wall` now has moves on AI helping build AI (wl3, wl3a, wl3a1) and AI producing new math (wl4, wl4a), linked to `rsi` and `mathai`. The copyright branch runs defender, critic, defender (c4, c4b, c4a). Remaining items are in research/notes/rsi_math.md.

## 2026-11-28: cross-debate link audit
- **Why:** lines in "The whole conversation" came from hand-typed `xr` links only: 6 debates had none, 51 of 63 pairs rested on one link, 54 ran one way, and 37 of 81 links had no note.
- **Done:** all 81 links reviewed. Four re-pointed (accessibility care, hype incentives, hype regulation, "costs land on others"). Every link now has a note, shown in the "Related debate" box. 83 new links added (including all six unlinked debates: bias, bubble, military, privacy, surveil, tutor). Now 114 debate pairs (28 two-way).
- **Checker:** `check.js` errors on a link without a note and warns on a debate with no links; it also prints the two-way count.
- **Not done:** no independent review of the new links yet; atlas hover shows no notes; thickness does not reflect link count. Quarterly: re-read the list for links that no longer hold.

## 2026-11-28: race debate expanded
- **Why:** owner pointed out that "We must build it before authoritarian rivals do" assumes a clean democracy/authoritarian split and an undefined "winning".
- **Done:** three branches (8 moves) under rc0: the split is messier; what "winning" means; racing versus slowing down is not the only choice. Each has a defender reply. 12 sources added; 6 cross-links (4 out, 2 back). Notes in research/notes/race_expand.md. Generated by gen/race_expand.py (do not re-run).

## 2026-11-28: link review applied (loop run, 18:21 start)
- **Independent review of the 83 new links:** 8 removed (misleading or redundant: fa4>hl0, hl0>tr0, sl2>ri3, x1a1a>ri3, rc1>ri3, p0>sv0, rc2>sv0, ab2>wr1), 5 re-pointed to better moves (bn3a>tu1, cn2>ps0, wr5>gs1a, op2>k1, wr2>j2a1), 26 notes rewritten. 33 reverse links added. Now 111 debate pairs, 58 two-way (was 29).
- **Strong moves with no source:** 11 handled (6 sourced, 4 marked reasoning-only with `lg`, 1 lowered); see docs/rating-audit.md.

## 2026-11-28: race follow-ups and atlas links panel (loop run)
- **Race debate:** rc3a1a (defender reply on which models spread), rc6 and rc6a (other countries versus capacity in two). Independent review applied (title and wording fixes; the reviewer could not open the Microsoft pages, so the figures were checked against the fetched pages by the author). 2 sources added. Race now has 17 moves; last words 4 defender, 2 critic.
- **Atlas:** line thickness now shows how many moves link two debates (key added), and pointing at a debate lists what it connects to and why in a panel pinned to the bottom of the screen (hidden on phones and touch screens). Checked at 1280, 1000 and 390px: `errors []`, axe 0.
