# Loop log

One entry per run, newest at the bottom. Use the entry template below (see `LOOP.md`, step 7).

## Owner decisions that runs must respect

- Ship without waiting for approval; one commit per unit; never rewrite history (Nov 28, 2026).
- The owner says when to run and for how long; there are no scheduled tasks (Nov 28, 2026).
- Always republish the public page when `data/` or `src/` changes.
- Layout: map and card share the page's section margins; the card is about 46% of the map frame (design A).
- Both "Starts against AI" and "Starts for AI" open with an equally extreme position.
- Group effort: other agents will join and every contributing model and person is credited at the final polish, so no single-AI voice and no "my maker" lines (Nov 28, 2026).
- Mobile starting cards show 3 examples; desktop shows 5 (Nov 28, 2026).
- Cross-debate links run both ways, from the exact move to the exact move; `check.js` enforces it (Nov 2026).
- Run reviewer and other subagents on Haiku and keep few running at once, to limit usage (Nov 30, 2026).
- The second phrasing pass ("rather than" / "instead of" thinning) was reverted at the owner's request; don't redo bulk rewording unasked (Nov 30, 2026).
- Take lines (`tk`) and other map text are written in plain third person; the owner approved the rewrite of the first-person takes (Dec 1, 2026). New text stays out of the first person, except in quotes.
- A separate AI agent may do the blind re-rating of strengths (Dec 1, 2026).
- No weekly schedule yet; `loop/schedule.md` stays off (Dec 1, 2026).

## Entry template (from Dec 1, 2026)

Copy this for each run. Earlier entries predate it.

```
## YYYY-MM-DD: <what the run was>, HH:MM to HH:MM (clock times, owner's time zone)
- **Request:** the owner's words, or the mode for a scheduled run.
- **Agent:** assistant and maker, for the credits.
- **Shipped:** each unit with its commit, and the artifact version after republishing (or "republish pending").
- **Review:** verdicts, fixes applied, anything rejected and why.
- **Dropped or parked:** what, and why.
- **Scorecard:** the rows of `node scripts/scorecard.js` that changed.
- **Lessons:** anything a future run should know; lasting ones also go under "Known pitfalls" in LOOP.md.
- **Needs the owner:** decisions or checks only the owner can make.
```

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

## 2026-11-28: hour-long loop run, 18:21 to 19:21 (summary)
- **Time spent:** about one hour, from the owner's request at 18:21 (checked with the time tool throughout). Wrap-up started at 18:55 because the queue of reviewed units was done.
- **Units shipped (commit, artifact version):**
  1. Race follow-ups plus atlas link counts and a pinned "what this connects to" panel (6fd9ce4, v1795915727-a369).
  2. New debate `inevit` ("AI is inevitable, so resisting it is pointless", 12 moves incl. one added reply) plus 11 reverse cross-links (ae3ef7c, v1795916226-78fe). One independent review; 13 findings, all applied (WGA terms overstated, "refusal" equivocation, Fisher and Severini misused, loaded "only", unsourced claim in leaf's own voice).
  3. New debate `agents` ("Should AI agents be allowed to act on their own?", 10 moves); one review applied (causal overreach on survey data, missing sourced counterpoint on insurers, vendor caveats) (9976d9e, v1795916504-1feb).
  4. New debate `milcos` ("Should AI companies be able to limit how the military uses their models?", 10 moves), from the Anthropic and Pentagon dispute. **Conflict of interest:** Anthropic is a party and Claude drafted parts of the map, so the debate carries a disclosure in its `balance` note and went through two independent reviews (first: 13 findings; second: 11) (d415bb0, v1795917207-00e9). Also in-depth bodies for `never` n0, n1, n2 and `inevit` in0, in2.
- **Metrics before to after:** about 500 to 531 moves; 58 to 61 debates; 112 to 121 linked debate pairs, two-way pairs 58 to 74; about 51 to 58 moves with in-depth bodies; sources about 337 to 365. Checks at each publish: `check.js` OK, `interact.py` errors [], `axe.py` total 0.
- **Lessons:** reviewers caught overstated wording in every new debate (a sourced fact stretched into a bigger claim); survey correlations needed "association, not tested" wording; a court or contract description needs the actual terms, not the headline. A reviewer's claim that couldn't be verified (the judge's "slim" word) was checked against a second source before keeping it.
- **Open follow-ups:** see research/leads.md (milcos appeals status, OpenAI reply, agents benefit evidence, inevit bodies, Collingridge move).

### Addendum, same run (18:55 to 19:21)
- **Time spent:** continued until the one-hour mark (deadline 19:21:46), checking the clock with the time tool before each publish; the earlier entry's 18:55 wrap-up was an early checkpoint, not the end.
- **Further units shipped (commit, artifact version):**
  1. `agents`: prompt-injection branch (aq3 to aq3a1) and a METR task-length point in aq1, independently reviewed (8 findings applied, incl. NCSC wording, an OpenAI primary source and a fairer leaf take) (7446155, v1795917438-06d6).
  2. 17 more reverse cross-links; two-way pairs 74 to 91 (af5f017, v1795917504-8111). The generator rewrote every thread file, so trailing newlines were restored before committing; next time edit only the touched files.
  3. `inevit`: Collingridge dilemma exchange (in1b, in1b1), sourced from the UCLA Law Review abstract and an arXiv position paper, plus bodies for in1, in1a, in2a, in3a (339c174, v1795917570-386c).
  4. `never` bodies n3 to n6 (2239aa3), `milcos` appeals update: government's Ninth Circuit notice of appeal (Oct 26) and Anthropic's pending rehearing petition (f0c7487), `meta` bodies m0 to m4 (235840c, 846f9d1), `jobs` bodies j0, j1, j1a, j2a, j3 (4faea91, 568fc7d, aca7237, c396afd), `copy` bodies c0, c1, c3 (3d2be73, v1795918097-08bf).
- **Metrics, whole run (18:21 to 19:21):** moves about 510 to 536; debates 59 to 61; sources about 337 to 376; two-way cross-debate pairs 58 to 91 (of 121); in-depth bodies 58 to 79 (15%). `check.js` OK, `interact.py` errors [], `axe.py` total 0 at every publish.
- **Lessons:** (1) Fetch the cited page before writing a body; two sources (USDA ERS, the moralization study summary) carried no figures, so those bodies say so instead of filling in. (2) Where a node's own text outruns its source (jobs j0), say so in the body or fix the node. (3) A debate that involves the project's own maker (Anthropic) needs the party named wherever it appears, including copyright (Bartz). (4) Check one date's year from the page's own date, not the abbreviation (settlement approval, July 20, 2026).
- **Late additions (19:10 to 19:21):** reviewer's 12 findings on the first 15 bodies applied (d2ff2f0), including the Third Circuit's Sept 29, 2026 affirmance in Thomson Reuters v. Ross (verified against law-firm and court-news reports before adding); jobs j0 node text now matches its sources (9584391); bodies for copy c2/c4, xrisk x2, wealth wr1a, wr1b, wr1b1, wr5a, wr2a (commits 40effa9 to 2fdf442; latest artifact v1795918577-d7e3). An independent reviewer then checked xrisk x2, wealth wr1a/wr1b1/wr5a/wr2a and copy c4 (fixes in 99b0032, including a corrected x2 title that had claimed 'most say it won't happen' beyond the survey); not reviewed: copy c2, wealth wr1b and the Startup Fortune claims in never n6, and two claims inside wr1b1 flagged as unrechecked. Final run totals: 536 moves, 87 bodies (16%), two-way link pairs 91 of 121.

## 2026-11-29: coherence and depth run, 02:30 to 03:30 (summary)
- **Request:** "continue working on the project for an hour. Focus on adding depth and making sure debate moves actually follow from the last." Times below come from the tool clock.
- **Coherence (every reply should answer the move directly above it):** the first audit of all 536 moves flagged about 85 replies that sat on their parent's own side or answered something else. Applied: 14 re-parented, about 65 retitled or given a new opener, one off-topic pair (connect h2, h2a) dropped, and two replies rewritten (w2a; meta m3, whose reply now answers the parent's "hard line is emotion" claim). Second full audit flagged 12 of about 485 (fixed), and a re-audit of the 14 moved subtrees was applied. Commits 8c0667a, 79d9371, bc876ca, 6e4326f; the reusable dump is `scripts/coherence_dump.py` (59a5f10).
- **Depth:** in-depth bodies rose from 87 to 279 of 534 moves (16% to 52%). Every new body only restates what the parent, the move and its replies say (no new claims), was checked by an independent subagent, and had every finding applied. Commits 59a5f10, f9160e2, 64bd908, then 3871840 onward (about 17 batches of 7 to 9 bodies each, each reviewed by a separate subagent). Four drafts that stayed under 80 words were removed and logged in research/leads.md.
- **Publish:** latest artifact version 1795949948-f488. `check.js` OK, `interact.py` errors [], `axe.py` total 0 at every publish.
- **Metrics:** 536 to 534 moves, 186 to 184 end points, 61 threads, 377 sources, cross-debate pairs 121 to 120 (91 two-way, 29 one-way).
- **Lessons:** (1) Reviewers keep catching the same things in bodies: the reply's or child's claim stated in the body's own voice (write "it says..."), a parent's title paraphrased as its claim, and unexplained terms (APIs, residuals, FERC, AGI). (2) Time the narration from the tool clock, not from memory. (3) Generators must write with `indent=1` and keep the trailing newline, and touch only the files they change. (4) When a reply is re-parented, remove cx/tk/kind from the new non-leaf parent.
- **Not done / needs the owner:** about 90 `tk` lines are written in first person ("I"), which conflicts with the no-single-AI-voice rule; the owner hasn't been asked (leads.md). WebFetch of two arXiv pages (2401.02843, 2602.21012) for the xrisk x0 body asked for approval that was not granted. Claims reviewers doubted and the structural fixes skipped are listed under "Coherence audit follow-ups (Nov 29)" in research/leads.md.

## 2026-11-29: Riemann hypothesis branch for `mathai` (03:40 to about 04:30)
- **Request:** investigate lefttosolve.com's /status page and the Riemann hypothesis result, then add what is useful to the map (owner: "just update the main repo", so changes went straight to main).
- **Research:** the site is a lead, not a source (operator unnamed, counts disagree, "Solved" mixes evidence; its SIC-POVM "Solved" rests on an AI-mediated Palomar review and an unrefereed, mostly LM-written manuscript). The Riemann result was sourced to primaries: Alpöge's note, the Lean FRO and Mathlib joint statement, Sutherland's and Rubinstein's verification pages, Sernau's shorter proof, Tao's Polymath post, Vakil's post, the Association for Human Mathematics statement, Clay's rules. Notes in `research/notes/lefttosolve_and_riemann.md`.
- **Added to `mathai` (9 moves):** `mr5` (Riemann announcement, strong) with `mr5a`/`mr5a1` (understanding), `mr5b`/`mr5b1` (a passing Lean check can mislead, and the reply), `mr5c` (the announcer is a party); `mr1a2` (AI-assisted vetting, one case); `mr1b`/`mr1b1` (DeepMind success rates). New thread `balance` note disclosing that Anthropic employs the author, Claude is credited and Claude helped draft the map. Cross-links to `mr2`, `mr2a`, `mr3` and `k0`. Overview body of `mr0` gained one sentence. 18 new sources.
- **Review:** one independent reviewer (approve with fixes, 13 items). Applied: added the Loeffler and Stoll statement-flaw evidence to the skeptical side, qualifiers on the checkers ("relative to set theory", "hypothetical"), DeepMind's own cost caveat and selection effects, Anthropic ties of the shorter proof's author, un-bundled `mr5c`, retitled three overstated titles, corrected the balance note. Not applied: the claim that the density and simpler-agent details are missing from the cited DeepMind v1 (they are in it); Litt's and Bloom's later comments and the BBC timing detail (could not verify). Left for later: the Science refereed version of the DeepMind paper.
- **Metrics:** 534 to 543 moves, 184 to 189 end points, 377 to 395 sources, in-depth bodies 279 to 288 of 543 (53%), cross-debate pairs 120 to 121.
- **Open:** check whether Clay or the Polymath project has published anything since Nov 29; whether Masullo's reported problems were resolved; Alpöge/Buckmaster unforced Navier-Stokes claim (not yet a move).
- **Publish:** artifact version 1795949948-f488. `check.js` OK, `interact.py` errors [], `axe.py` total 0.

## 2026-11-29: Summary wording fixes (about 04:10)
- **Request:** (1) "Your own enthusiasm" in the pro-AI "most exposed" list sat oddly beside the "Larger studies do show real gains" reply (`m4a1a`, which answers it); (2) the verdict sentence "Neither side's slogan survives..." may miss the mark for someone with an extreme view on one part of AI, such as generative AI.
- **Changed:** replaced the `m4a1` entry with `sm1a` ("More alike as a group": the study showing AI helps individual writers also found their stories more similar), which ends its branch unanswered and rests on the pro-AI side's own source. Rewrote the verdict opening to name the two blanket claims (no AI of any kind; the critics have nothing) and say that positions aimed at one part of AI, such as generative AI, are tested debate by debate.
- **Review:** small text fix, careful self-review instead of a reviewer subagent. Checked that `sm1a` is a strong move with no reply and that its text matches its node.
- **Open:** the verdict still says "I rated", which is first person (owner decision on first-person text still pending, leads.md).
- **Publish:** artifact version 1795950553-9293. `check.js` OK, `interact.py` errors [], `axe.py` total 0.

## 2026-11-29: Verdict opening removed (about 04:20)
- **Request:** delete the two opening sentences of the "Stress-testing both sides" verdict (the blanket-claims lines) and keep the generated counts.
- **Changed:** `src/template.html` verdict now starts "Across N debates...". The counts are generated from the data and match the owner's figures: 61 debates (26 against, 20 for, 15 open), 68 of 260 and 34 of 268 strong moves, 88 and 101 last words, 189 end points (98 values, 27 facts, 64 predictions).
- **Review:** small text removal, careful self-review instead of a reviewer subagent. Checked the counts against the data.
- **Open:** the generated sentence still says "I rated", which is first person (owner decision on first-person text still pending, leads.md).
- **Publish:** artifact version 1795950940-21f5. `check.js` OK, `interact.py` errors [], `axe.py` total 0.

## 2026-11-29: Reordered and reworded the "most exposed" anti-AI list (about 04:20)
- **Request:** move "The upside you'd give up" to the top of the anti-AI "most exposed" list; narrow "How much energy and water AI really uses" to water; move "The election apocalypse" to the bottom; rename "Never, for everyone".
- **Changed (`data/summary.json`, weak list):** order is now upside, water, personal rule, refusing as privilege, accessibility, norms that misfire, election apocalypse. The water entry is now "How much water AI really uses" (on-site use vs golf and lawns, power-plant water at about 211 billion gallons in 2023, both from node `w3`). "Never, for everyone" is now "A personal rule, not a universal one", matching the title of node `n4a1`.
- **Review:** small text change, careful self-review instead of a reviewer subagent. Checked each entry's node id and its figures against the node text.
- **Publish:** artifact version 1795951090-dfcb. `check.js` OK, `interact.py` errors [], `axe.py` total 0.

## 2026-11-29: Removed "More alike as a group" from the pro-AI "most exposed" list (about 04:22)
- **Request:** remove "More alike as a group" (`sm1a`) from the pro-AI "most exposed" list, so both lists have the same number of entries.
- **Changed (`data/summary.json`, exposed list):** removed the entry. Both lists now have 7 entries.
- **Review:** small removal, careful self-review instead of a reviewer subagent. Counts checked before and after.
- **Publish:** artifact version 1795951222-de3b. `check.js` OK, `interact.py` errors [], `axe.py` total 0.

## 2026-11-29: Phone reader and whole-debate outline (about 04:30 to 05:00)
- **Request:** "make a plan to implement [the mobile option 2] and then execute it": each move fills the phone screen as a reader, sources sit at the end of the body, replies are pinned at the bottom, and "Whole debate" opens a full-screen outline.
- **Changed (`src/template.html`, phone only):** on phones the map is hidden. A move's header has a back button (to the parent, or All debates) and a Whole debate button, with a progress line. The body holds the full text, or a note where none is written, and sources come last. End points show "Where it bottoms out" (kind, crux, take). The footer lists up to three replies, with Show all, and "Back to where you came from" after a cross-debate jump. The outline has expand and collapse toggles, reply counts, Strong and Last word tags, and "You are here". Inline SVG icons replace an icon font the page never loads. Desktop is pixel-identical at 1440px in three states.
- **Review:** one independent reviewer subagent (the UI variant of `loop/review.md`; the content checks did not apply, and the change adds no facts). Verdict: approve with fixes. All eight applied: the outline resets its state on open, so "You are here" returns; focus stays on toggles, Show all and Back to reading; the page no longer scrolls under the reader (`overscroll-behavior: contain`); a hidden "Back to:" label names the back button; the depth label reads "Opening" or "Reply N" to match the map; the reader keeps its scroll position when a live update re-renders it; README and ROADMAP say the body is full text only where one is written. Open items moved to `research/leads.md` ("Phone reader follow-ups"): touch devices, screen-reader order, dead peek code, 36px targets.
- **Tests:** `interact.py` now asserts the reader, the depth label, no sideways scroll, "You are here" (also after collapse and reopen), focus on open, and the cross-debate back button. Playwright at 1440, 1024 and 390px: errors []. `axe.py` total 0.
- **Metrics:** unchanged (543 moves, 189 end points, 61 debates, no data changes).
- **Publish:** artifact version 1795953264-5f8d (patch mode, `index.html` only). The publish warns that the page has no custom thumbnail. That was already true before this change (the artifact has only ever had `index.html`), and the desktop look didn't change, so no new `thumb.png`.

## 2026-11-29: Phone reader as a full-screen overlay (about 08:05)
- **Request:** nested scrolling on phones (page plus reader). Make it a dedicated page or drawer.
- **Changed (`src/template.html`, phone only):** the reader is now a fixed full-screen overlay (`#stage.rdr`) that opens when a debate or move is chosen. The page behind is locked (`html.lock`), so only the move's text scrolls. A close X, "All debates" at the opening, and Escape close it and restore the page scroll position. The map section is hidden on phones. Deep links open the reader directly. Desktop unchanged (pixel-compared at 1440px).
- **Review:** small, behaviour-focused change to the already-reviewed reader; self-review plus asserted tests (full-screen box, page does not scroll under wheel input, Escape restores scroll and lock). No independent reviewer. Playwright errors [], axe total 0.

## 2026-11-29: Map mode in the phone Whole debate screen (about 08:45)
- **Request:** fit the actual graph into the phone "Whole debate" screen (mockup approved).
- **Changed (`src/template.html`, phone only):** the outline screen has an Outline | Map toggle. In Map mode the existing map is moved into the outline, pannable by touch, with +, - and Fit buttons. Tapping a node selects it (no navigation); a bottom bar offers "Read this move" and "Show my place". The map returns to the stage when the outline closes or the viewport becomes desktop. Map mode persists across opens. Pinch is intentionally not supported (it would zoom the page); the zoom buttons cover it.
- **Review:** one independent reviewer subagent (UI variant). Verdict approve with fixes; all five applied: zoom glyphs centred, the map reserves room beside the zoom buttons, focus after Show my place and Read this move, and the selection bar announces changes (`aria-live`). Open notes moved here: Fit floors at 0.4 so large debates stay small; no aria-selected on nodes; resize re-runs drawTree and drops node focus; off-path nodes look dim.
- **Tests:** `interact.py` asserts the toggle, tree location, tap-selects, zoom, Read this move, persistence, and return to Outline. Errors [], axe total 0, desktop pixel-identical (3 states).

## 2026-11-29: Phone Whole debate is map-only (about 09:00)
- **Request:** make the map the only view in Whole debate on phones (drop the Outline | Map toggle), and fix margin and border-radius problems on the map's nodes.
- **Changed (`src/template.html`, phone only):** the phone outline list, its expand/collapse state and the toggle are removed. The header is one row (Back, title, subtitle), the map is top-aligned, and the selection bar buttons are centred.
- **Root cause of the node problems:** the map now lives inside `#outline`, and the desktop rule `.outline button{border:0;padding:2px 0}` stripped the node cards' border and padding. A scoped `#outline .nd` rule restores them (1.5px border, dashed for end points, 8/11/7px padding), and phone radius is 14px. The selection bar's own `.row` class collided with a global `.row` stats-table rule (stray rule, left-aligned buttons); renamed to `.osb`. The selection ring is now a box-shadow, so it follows the radius.
- **Review:** self-review (mostly removal plus CSS; the map code itself was independently reviewed in the previous unit). Tests: `interact.py` asserts map screen, current node marked, no toggle, tree returns to the stage, tap selects, Read this move. Playwright errors [], axe total 0 (now also audits the 390 map screen), desktop pixel-identical (3 states).

## 2026-11-29: Map dots on phones, fainter dots (about 09:10)
- **Request:** the phone map lacked the desktop map's background dots; make the dots a little more transparent on both.
- **Changed (`src/template.html`):** new `--dot` colour (`--hl-med` at 50%) used by the desktop stage and by the phone map body (`#olmain`), which had a solid fill. Small CSS change, self-reviewed. Tests: errors [], axe total 0.

## 2026-11-29: "Fancy autocomplete" debate, three changes (about 09:35)
- **Request:** soften au1's wording ("can" is right, the summary said "have to"); add a point after "It's just fancy autocomplete" that the label is reductive and undersells capabilities; add a point after "Planning a rhyme isn't understanding the world" that it's not zero understanding and complete understanding isn't needed.
- **Changed (`data/threads/auto.json`, `data/sources.json`):** au1 summary and body now say predicting well "often means" keeping track of what's going on. New au3 (d, solid): "Autocomplete" describes only the first stage of training (InstructGPT paper and the DeepSeek-R1 Nature paper, both developers' own results, disclosed). New au3a (c, solid, end point): more training changes behavior, not what it is. New au1a2 (d, solid, end point): partial understanding still counts (Anthropic's rhyme-planning research, disclosed as the company's own, one model, partial method). Two sources added.
- **Review:** one independent reviewer subagent per batch of moves (loop/review.md). Both approved with fixes; applied: the DeepSeek claim reworded to match the paper (reasoning emerged from RL without human-written examples, outperforming models trained on human demonstrations), summary softened, a gloss for human feedback, a neutral take for au3a, au1a2's rhyme claim restated with the one-model and partial-method caveats and a more distinct summary, a hedged take. Open items in `research/leads.md`.
- **Metrics:** 546 moves, 191 end points, 61 debates, 397 sources. Strong skeptical 68 of 261, strong favorable 34 of 270. Check script OK; Playwright errors []; axe total 0.

- Phone map vertical centring: the map was top-aligned on phones and drew before the overlay had its final height. It now centres like desktop and redraws once layout settles. Small fix, self-reviewed (tests, axe and a measured 127px/133px gap).

- Rhyme evidence refresh (au1, au1a, au1a2): the 2025 Claude 3.5 Haiku study was the only evidence for the planning claim. au1 now cites some open-model studies (Hanna & Ameisen 2026, Gurnee & Tegmark 2024) with a caveat on model size and an Anthropic-affiliated author. au1a2 adds mixed replications by other groups (Nainani et al. 2025, Ma & Rui 2026). au1a retitled "Internal representations aren't understanding the world". Independent reviewer: approved with fixes, all applied. Also reworded the n1a1a context line, which read as an either-or.

- Understanding senses (au1a1, au1a3, au1a3a): au1a1's context line now separates what a system does, what it represents inside and whether it has experience, with a cross-link to the consciousness debate (cn0). New believer move au1a3 "Capability doesn't need human-like understanding" (cites Mitchell & Krakauer) with skeptic end point au1a3a "Different mechanisms can fail differently" (cites GSM-Symbolic, 2024-era models, caveated). Independent reviewer: approved with fixes, applied (softened "every model", stated the era and spread of results).

- au3a retagged from values to facts (whether post-training changes internals is checkable by interpretability work) and its context line reworded. au1a1 and au1a2 stay values: they are definitional, and the page defines values as "more evidence alone won't settle it". Small text fix, self-reviewed.

- "It's just fancy autocomplete" revised as a whole. The skeptic side had no strong arguments of its own and the evidence was thin or old. Added: skeptic "Text alone can't teach what words mean" (Bender & Koller) with believer reply on Othello/space-time world models and a skeptic caveat; skeptic "Training still rewards plausible answers over true ones" (OpenAI's own paper) with a believer reply that the incentives can change; believer "The best systems now complete multi-hour tasks about half the time" (METR, May 2026) with skeptic reply on reliability. Opening sharpened and hedged. First-person tk lines in this debate removed. Independent reviewer: approved with fixes, all applied.

- "Is AI progress hitting a wall?" refreshed. Opening now separates three kinds of wall (capability, reliability, inputs). Believer answer rewritten around outside trackers (Epoch's capability index, METR's task-length measure) with the saturation and ARC-AGI-3 caveats; new supplemental "no slowdown yet" move (METR's Nov 5 assessment of Anthropic, 1.9x, with disclosure of Anthropic's redactions) with a skeptic reply on saturating instruments and a believer reply on METR's robustness check; new skeptic move "The limit may be money, not physics" (Epoch, International AI Safety Report). Stale math move replaced: "A few headline results" became "Checkable math says little about messy fields", and the math move now includes the Nov 20 Riemann result with the Anthropic disclosure. Rumors and viral estimates (a 240-hour METR chart point, P vs NP talk) were deliberately left out. First-person take lines removed. Independent reviewer: approved with fixes, all applied.

- Standing rule: cross-debate links run both ways, move to move. Added 77 back-links (notes name the linking move and debate; hand-polish later) and made `node scripts/check.js` fail on any one-way link; added to loop/review.md. Phone reader now shows "Related debate" links after the "Where it bottoms out" block. Fixed the links-map hint text splitting across two columns. "Whose views are on the map" is now a pop-out drawer opened from the nav links instead of a page section.

- "Work a human directs still counts" expanded (film-director comparison, Copyright Office January 2025 report) with a critic reply on prompt control, a defender reply on revising and combining, and a separate point on whether credit needs every step by hand, with a reply about film contributors being named and paid. "AI can now run whole experiments" (rsi and wall) now says the agents proposed their own research ideas, with Anthropic's own caveats (two cheating cases, no significant gain at production scale, single objective score). Reviewer: approve with fixes, all applied (Office's line includes prompting alone; film credit stated as convention not law; unsupported sweeping claims softened). "Whose views" is now a full-page overlay.

- Reply-rating audit (owner question: should a move be solid, or even strong, when the reply that answers it is strong?). Rule added to the rubric, the page and review.md: a move is rated against its best reply on the map (strong reply answers the core claim: weak; answers part: solid; only changes the question: unchanged). All 80 pairs of a move and a strong opposite-side reply were checked. Changes: bn5, j1a1a, m4a1 strong to solid; m0 and sm3 solid to weak; sf1 split with a new move sf1b; hl1 retitled. Reviewer reversed two of my first-pass changes (sf1, sp1) and added m0; all applied. Details in docs/rating-audit.md.

- Contrast-phrasing pass ("A, not B", "not that X, but Y", "isn't X; it's Y"). 256 sentences flagged across all debates; 244 rewritten (12 kept because the contrast is the point, e.g. the "picket line, not a philosophy" slogan and the "snapshot, not a trajectory" line). Seven agents each drafted three versions per sentence and picked one; a Haiku reviewer then checked all 244 pairs for meaning drift and a handful of fixes were applied (restored dropped halves, "rather than closing", "rather than to learn", grammar). The remaining ", not" count went from about 230 to 12. Page text rewritten too ("rather than settled fact"). check.js now warns when a body uses "X, not Y" more than twice. Known leftover: "rather than" and "instead of" now appear about 80 times each, which is a new tic to thin out later. Also renamed "Why this is so messy" to "Why the subject is so messy".

- The second phrasing pass ("rather than" / "instead of" thinning) was reverted at the owner's request. The first pass stays.

## 2026-12-01: loop upgrade, 01:30 to 01:41 (owner's time)
- **Request:** "Let's refine and expand on that loop concept" (after a proposal for a run, a hand-off kit, a scorecard and a schedule option). Process only: no map content changed, so no republish.
- **Agent:** Claude (Anthropic).
- **Shipped:** 001250e scorecard (`scripts/scorecard.js`, `loop/scorecard.json` with the Nov 28 baseline, `loop/periodic.json` for recurring passes); c2b818b runbook tightened (`LOOP.md`, UI variant in `loop/review.md`); 6c23efd hand-off guide (`loop/HANDOFF.md`); 3925685 weekly schedule drafted and left off (`loop/schedule.md`); 3c314d0 CI runs the scorecard. This entry also adds owner decisions that were only in older entries, an entry template, and removes finished items from **Next** in `research/leads.md`.
- **Review:** one independent reviewer (Haiku). Approve with fixes: 13 text fixes and 6 script findings. Applied: all text fixes except one adapted (step 6 keeps `git pull --rebase`, which only replays unpushed commits, and now says to abort and stop on a conflict); script usage errors, dates in the owner's time zone, a `--stopped` field for the schedule's pause brake, and a link row that could never move replaced with a plain count. Left as is: repeated saves count as runs (the runbook now says save once per run); baseline cells the Nov 28 log never recorded stay n/a.
- **Scorecard:** first saved row after the baseline. 564 moves (418 at baseline), 61 debates (54), bodies 54.6% of moves (3.6%), last word 47.7% skeptical (48%), stale 0, unsourced strong 0, check warnings 0. Watch-list sweep is due (never done); blind re-rating waits on the owner.
- **Lessons:** the runbook had drifted behind the log (it still said `git add -A`); lasting lessons now go under "Known pitfalls" in `LOOP.md` as well as the log.
- **Needs the owner:** (1) first-person take lines: keep as the shared voice or rewrite (79 by the scorecard's count); (2) OK to use a separate AI agent for the blind re-rating; (3) whether and when to switch on the weekly schedule in `loop/schedule.md`.

## 2026-12-01: first-person takes rewritten, 01:55 to 02:30 (owner's time)
- **Request:** owner's answer "Try a rewrite but present it to me after", then "Looks good" on the side-by-side review.
- **Agent:** Claude (Anthropic).
- **Shipped:** ea62f48 (drafted on branch `tk-rewrite`, fast-forwarded into main after the owner's approval): 78 `tk` lines in plain third person, and the stress-test verdict now says "the map rates" instead of "I rated". m3a1a kept as is (its "I" is a quote). Artifact version 1796116923-673a. The live page matched the previous main exactly before republishing.
- **Review:** one independent reviewer (Haiku) checked all 78 pairs for meaning drift; 13 fixes applied (dropped hedges restored, "our bodies" made "human bodies", "most people land here" instead of claiming a consensus, and similar).
- **Dropped or parked:** the page's preview image (`thumb.png`) did not carry over in this republish, and Playwright isn't available here to regenerate it. Next run with Playwright: `python3 scripts/thumb.py`, then republish with it.
- **Scorecard:** take lines in the first person 79 to 1 (the quote); the row now counts as better when lower. Everything else unchanged.
- **Lessons:** for wording passes that touch the whole map, a side-by-side doc for the owner worked well before shipping.
- **Needs the owner:** nothing.

## 2026-12-01: nine Reddit-check additions, 05:00 to 06:00 (owner's time)
- **Request:** the owner answered "All nine" to the proposals from the Reddit check (1a41299).
- **Agent:** Claude (Anthropic).
- **Shipped:** e6cd3c1. 35 new moves: two new debates ("AI is being pushed on people who didn't ask for it" and "Should a town welcome a new data center?"), and moves in jobs (AI-blamed layoffs, the horses question, "demand needs money"), connect (supplement, loneliness, sycophancy), productivity (code review), career (beginners to experts), skills (teachers' AI use, detectors), aiart (licensed-model payments), wealth (stakes in capital) and xrisk (Bostrom's timing argument, warning shots). Six new two-way cross-links. Sources were read on their own pages; Reddit only through search excerpts. Artifact version 1796127213-8961; the live page matched the previous main before republishing.
- **Review:** four independent reviewers (Haiku), one per batch. Verdicts: three approve with fixes, one reject-and-resubmit (the `forced` batch). 15 fixes applied (wording of the Bostrom threshold and his 2003 point, exact Trump Account figures and the election step, self-report labels, two uncited sentences cut, softer takes). Not applied: flagged figures the reviewers couldn't see in search snippets but that the fetched pages support (Pew's six in ten, Google's 2.5 billion for AI Overviews, ACCC's 45%, Gartner's rehiring figures, Common Sense's 80%); the page reads are in research/notes/reddit-check-2026-12-01.md.
- **Dropped or parked:** proposal 10 (optional) not added. Browser tests not run (no Playwright here). The preview image is still missing.
- **Scorecard:** saved. Body share fell to 51.4% because the new moves have no bodies yet.
- **Lessons:** reviewers without web fetch flag many true figures as unconfirmed; next time paste the fetched excerpts into the review input.
- **Needs the owner:** nothing.

## 2026-12-01: two-hour improvement loop, 23:35 to 00:35 and 04:31 to 05:31 (owner's time)
- **Request:** "Run our improvement loop for AI Debate Map for 2 hours." The run stopped at 00:35 when a usage limit hit; at 04:31 the owner said to continue for another hour. Mid-run (00:22) the owner noted that AI is moving fast, 2026 has been a huge year, and 2025 sources may be out of date. That note became the run's main thread.
- **Agent:** Claude (Anthropic), with Haiku reviewers.
- **Shipped:** about 64 reviewed units, one commit each (5563612 through 5e2a88e, plus the METR follow-up unit). First stretch: watch-list sweep (CCW outcome), blind re-rating of a 10% sample (x2a and pd0 strong to solid), depth units in military, surveillance, water, wealth, productivity, training, copy, jobs, power, skills, AGI, energy and ethical; check.js now warns on duplicate source URLs. Openings and first replies got bodies: xrisk x0 and x1, art a0 (voice actors dropped from the summary until sourced), abundance ab0 (the three lab heads labeled evenly), okay ok0, bubble bb0, jobs j4 (2026 AI-cited layoff counts), and METR's GPT-5.6 Sol result was placed in auto au4a and wall wl1b1. The 2025-source sweep (owner's note) brought 2026 evidence into energy (IEA Apr 2026; 2026 e-waste estimates), benefits (2026 math results, Google threat reports, Fed productivity evidence), xrisk (METR on Sol's detected misbehavior), agents (CSA prompt-injection note, the PocketOS incident involving Anthropic's model), slop (Pew web sample, Chartbeat with Similarweb's counterpoint), health (APA and KFF 2026, nH Predict case status), wall wl1 (Penn plateau preprint), tutor tu0 (2026 tutor trials), fakes d2a1a (TAKE IT DOWN in force), skills s2a1 (title softened to fit 2026 data), mathai mr4/mr4a (AI Scientist in Nature) and productivity/meta (METR's Feb 2026 follow-up). Artifact versions 1796195572-010c through the last publish of the run.
- **Review:** every content unit had an independent Haiku review. Roughly 200 fixes applied across the run (163 counted in commit messages that give numbers). One draft was rejected (mathai mr4: a "higher bar" framing and misattributed limits) and passed a second review after fixes. Fixes not applied were recorded in each gen script, mostly diff-display artifacts that reviewers read as broken JSON, and places where the reviewer lacked a source the page had.
- **Dropped or parked:** pd0 re-checked and kept at solid. The 23 one-step blind-rating differences are still open. Sweep candidates left are listed in research/notes/stale-2025-sweep.md. Voice actors for art a0 need a source.
- **Incidents:** a reviewer subagent created a one-time placeholder reminder (it fired at 07:17 UTC and switched itself off) and another made a stray end-conversation call that it didn't confirm. Reviewer prompts now say not to use scheduling, reminder or conversation-ending tools. WebFetch hit a usage limit at about 00:33; a few units after that were sourced from search excerpts and say so in their commits.
- **After the first wrap-up (04:43 to 05:20):** eighteen more reviewed units: art a0 (voice actors restored with NAVA's 2026 survey), energy e0 (IEA 2026 figures), xrisk x5b (Anthropic 2025 and Google 2026 threat reports), xrisk x0 and x2a (AI Impacts' December 2024 survey, published Sept 2026: mean 18%), tutor tu2 (chatbot-vs-tutor trial via IZA, Oct 2026), productivity pd1 and meta m4a1 (METR's Feb 2026 follow-up), xrisk x2 (trimmed, 2024 survey), bubble bb3a1a (2026 GPU rental prices), benefits bn3 (IZA West Africa trials), productivity pd1a1 (Faros AI's 2026 vendor report: review waits up sharply), skills s1a1 (caveat on the MIT 'Your Brain on ChatGPT' preprint: 18 people in the write-first session, plus a Dec 2025 outside comment) xrisk x1a1a1a (new body: 2025 and May 2026 evidence that models voice test suspicion and refuse more when they do) xrisk x3a (new body: September 2026's 'A Call for Control of Frontier AI Models', signed by 22 leaders but not by the US or China), xrisk x3a1 (the call's October follow-up), xrisk x1a1a1 (new body: Anthropic's own caveats and Hopman et al., ICML 2026) xrisk x2a1a2/x2a1a2a (new bodies: the July 2026 OpenAI and Hugging Face incident as a test of 'warning shots') and hype hp0 (Amodei's Sept 2026 'We Must Pace the Frontier', which the map had missed, with OpenAI's matching pledge, Musk's endorsement and the White House's response) and rsi ri3 (the same essay and OpenAI's matching evaluator pledge). Browser tests and the accessibility check pass (errors [], axe total 0). A second reviewer created a stray one-time reminder (11:49 UTC, "unused"); it was left to fire and expire. Near the end, two fetches of URLs taken from sources.json (not from a search result) needed approval that nobody was there to give, so those two sources were reached through a web search first, as LOOP.md says.
- **Third stretch (05:28 to about 06:28, owner's go-ahead "continue work for another hour"):** reviewed units, one commit each: slowing sl1 (July 2026 'Pacing the Frontier' staff statement and its critics), sl0 (opening: MASAI full results, rentosertib Phase III), sl1a (Project Glasswing with CSA's patch count); inevit in2a1a (US and China outside the Call for Control), in2a1 (Epoch AI and Stanford compute concentration); rsi ri3a (OpenAI's Sept 2026 research-acceleration post, self-reported) and ri3a1 (METR and Redwood's investigation; summary count corrected to about 1,200 agents); agents aq3a and aq3a1 (2026 prompt-injection disclosures from Anthropic, OpenAI, Google and Meta), aq2a1 (Ninth Circuit's Amazon v. Perplexity); skills s2a1a (Gallup 2025-26); agi ag2 (OpenAI's milestone, the pacing essay); slop sp2a1a (model collapse) and sp3a (Graphite 2026); art a2a (bias against AI art); aiart ar2 (UK and US Getty v. Stability rulings); safer sf0, sf1, sf1b (Waymo through June 2026, IIHS July 2026, NHTSA's July letter); trust tr0 (court hallucination counts) and tr1a (how rarely people check); fakes d0 and d1a1a (Surfshark's Nov 2026 counts, Consumer Reports voice cloning); power k0 (2026 capex, summary updated); hype hp1a (Birhane et al., summary corrected). Several openings that had no body now have one (sl0, sf0, tr0, d0, k0). Two more reviewers tried `send_later` with no arguments (it failed; nothing was scheduled); LOOP.md now says to name it. WebFetch hit its usage limit again near 05:46; later units used search excerpts and say so.
- **Scorecard:** saved (at the first wrap-up; the later units aren't in that row).
- **Lessons:** date older capability evidence and look for 2026 first; reviewers catch close copying in nearly every unit, so reword before review; build only from a clean tree; fetch only URLs from search results; tell reviewers which tools not to use. Added to LOOP.md known pitfalls.
- **Needs the owner:** nothing required.
