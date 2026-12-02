# Roadmap

The goal: map the whole conversation about AI, not just the ethics. A reader of almost any viewpoint should find their own way of thinking on the map, stated in a form they'd sign off on, and see honestly where it holds up and where it doesn't.

## Where it stands (Nov 2026)

Run `node scripts/check.js` for live numbers. At the end of this round:

- 63 debates, 599 moves, 212 end points, 570 sources (Dec 2, 2026, after the two-hour loop and the first pass of the 2025-source sweep)
- In-depth bodies: 382 of 599 moves (64%); openings and first replies 191 of 231. Strong moves: skeptical side 65 of 289, favorable side 33 of 294. Blind re-rating of a 10% sample (Dec 1) found both sides rated stricter by equal amounts.
- Earlier figure: 61 debates, 564 moves, 199 end points, 417 sources (Nov 30, 2026, after the reply-rating audit)
- Openings: 26 against AI, 20 for AI, 15 neutral questions
- Last word: skeptical side 87, favorable side 97. In v1 it was 36 to 15.
- Strong moves: skeptical side 68 of 256, favorable side 33 of 263
- In-depth bodies: 308 of 564 moves (55%)
- Cross-debate links: 122 debate pairs, all two-way, and every link runs both ways between the exact moves (enforced by `node scripts/check.js`). Standing rule.
- 30 perspectives tracked: 28 drafted, 2 partly covered, none signed off yet

**Known open issue:** the skeptical side still has twice as many moves rated strong. It may be honest (critics often make narrow, well-evidenced points, while defenders make broad ones), or it may be leftover overcorrection by Claude. Only an outside re-rating can tell (see Phase 1).

## Scope

The map has two axes. **Topic** is what the debate is about. **Opening** is where it starts: against AI, for AI, or a question.

| Area | Debates |
|---|---|
| Ethics | Never use it · Using AI makes you complicit · What would make AI ethical enough · Just a tool · Training is like learning · Human dignity and work · Energy · Water · Stolen work · Hidden labor · Bias · Privacy · Gut reaction |
| Capabilities and hype | Just autocomplete · Hitting a wall? · AGI soon |
| Money | Bubble? · Abundance · Anyone can start a business |
| Work and careers | Jobs · Will AI take my job? · Productivity |
| Everyday use | Can't trust it · Should agents act on their own? · Is it okay for me? · Should I disclose? · Refusing is a privilege |
| Creativity and culture | Creative livelihoods · AI-assisted art is art · Culture gets bland |
| Society and relationships | Fakes · Stop thinking · AI tutors · Kids · Companionship · Health decisions · Accessibility |
| Policy and power | Big-tech power · Surveillance · Race with China · "It's inevitable" · Regulatory capture · Open models · Autonomous weapons · Company limits on military use · Who's responsible · Company hypocrisy |
| Safety and long-term risk | Takeover and extinction · Doom talk is marketing · Slowing costs lives · Already safer at some jobs |
| Minds and moral status | Could AI be conscious? |

## Phase 1: Fix balance and structure ✓ (mostly)

- [x] Audited every end point and added the other side's reply where it had a strong one: 7 new defender endings in the original threads. Last word went from 36/15 to roughly even.
- [x] `check.js` balance report: last word and strong moves per debate, with a warning when one side has over 75% of the last words and no `balance` note.
- [x] Split data into one file per debate (`data/threads/*.json`).
- [x] Added `checked` (evidence date) to every move, `kind` to every end point, and `lenses` (derived from the perspective inventory).
- [x] Cross-links (`xr`) between debates that share a sub-debate, with "back to where you came from" on the page.
- [ ] **Outside re-rating of strengths.** Give the moves, without their ratings, to someone who didn't write them (a person, or a reviewer with no access to the current ratings). Compare the results and discuss every disagreement of more than one step. *Needs a human or an independent reviewer.*
- [ ] Optional `who` field on individual moves ("illustrators on Bluesky," "e/acc founders") for finer-grained lenses.

## Phase 2: Openings from every direction ✓

- [x] Three kinds of openings: 23 against, 16 for, 10 questions.
- [x] Shared branches via `xr` links rather than one move having several parents. This keeps the data a simple tree and avoids duplicated text.
- [x] The opening list is grouped by direction and filterable by topic.
- [x] Neutral framing: the page is titled "AI Debate Map", and the intro casts neither side as the one being answered.
- [x] Opening-balance warning in `check.js` (limit 60%).
- [x] Per-debate side labels ("Bear / Bull," "Cautious / Hopeful"). Question openings use a neutral style and label first replies as "answers."

## Phase 3: More ways of thinking ✓ (content) / ongoing (sign-off)

- [x] Perspective inventory of 30 views (14 skeptical, 10 favorable, 6 neither), each with a side, its debates, and a status.
- [x] All 10 prioritized new debates written: autonomous weapons, surveillance, AI moral status, religious objections, kids, health decisions, open models, cultural sameness, accessibility, company hypocrisy.
- [x] "Start from where you stand" picker. It filters the debate list and outlines the chosen view's side in yellow.
- [x] Coverage section on the page showing each view's status.
- [ ] **Steelman sign-off.** Each perspective needs someone who holds it, or their own published writing, to confirm the wording. Until then everything is `drafted`. *Needs real people. Suggested order: artists, religious objections, accelerationists, disability advocates on both sides.*
- [ ] Deepen the two thin perspectives: Global South and data-colonialism critiques, and Indigenous data sovereignty. Each probably needs its own debate, sourced from writers in those communities.

## Phase 4: Collect feedback ✓

- [x] "My view isn't here" on every move. It saves to the artifact database (`feedback/<user>`, readable only by the owner and editors) for viewers with Contributor access, and gives everyone else text to copy.
- [x] "I'd rate this differently" on every move. Ratings go to `disputes/<user>`, readable by all.
- [x] "Contested by N readers" badge once two or more readers disagree with a rating.
- [x] Issue templates for the four kinds of feedback.
- [ ] **Decide who gets access.** Feedback writes need the share menu's Contributor level. View-only visitors (including anyone outside the organization) can read and copy but can't submit. If the map goes wider, consider a public repo or a separate form.

## Phase 5: Keep the evidence current (partly done)

- [x] Moves whose `checked` date is over six months old get a "may be out of date" note on the page and a warning in `check.js`.
- [ ] Quarterly scheduled sweep (not yet set up, waiting on the owner's approval): re-verifies the watch list below, re-checks stale moves, reads new feedback and disputes from the database, and proposes changes on a branch for review.
- **Watch list:**
  - NYT v. OpenAI summary judgment
  - Stanford "Canaries" updates
  - IEA data-center figures
  - International AI Safety Report updates
  - US federal preemption of state AI laws
  - Companion-chatbot lawsuits
  - The CCW review conference on autonomous weapons
  - EU AI Act Article 50 labeling dates
  - METR time-horizon updates
  - The AI capex and bubble debate
  - Rentosertib's Phase III result

## Phase 6: Reading experience ✓

- [x] Read markers (stored in the browser)
- [x] Random hard question
- [x] Outline view for reading a debate start to finish
- [x] Copy link to any move
- [x] Zoom buttons for the tree, and a slide-out debate list on narrow screens
- [ ] A print-friendly outline of a whole debate (printing is blocked inside the artifact frame; a downloadable version would need the `downloads` capability)

## Rules that stay fixed

- No side sets the frame. Openings come from every direction.
- Steelman both sides. If a move wouldn't be recognized by people who hold that view, rewrite it.
- Ratings are about evidence and reasoning, not about which side is right.
- Every factual claim gets a source, and figures carry their date.
- Keep the conflict-of-interest note while Claude writes or reviews content.
- Plain language. Explain a term the first time it appears.

# Round 2 (started Nov 2026)

**Status, end of Nov 2026:** Phases 7 and 9 are done, and Phase 8 is done except the blind re-rating. The map now has 52 debates, 363 moves and 161 sources. After the rubric audit (see `docs/rating-audit.md`), strong moves are 57 of 177 on the skeptical side and 27 of 176 on the favorable side. The last word goes 61 to the skeptical side and 66 to the favorable side.

Round 1 built the map. Round 2 makes it easier to get into, more open about how ratings are made, and fills the biggest remaining gaps.

## Phase 7: First impression and visuals

- [x] **Start screen.** Three doors: "Starts against AI", "Starts for AI", "Starts with a question". Each shows its count and a sample debate. Next to them: "Start from where you stand", "Surprise me", and a three-line "how to read this."
- [x] **Atlas.** One picture of the whole conversation: every debate as a dot grouped by topic, colored by which way it opens, sized by depth, with lines where debates link into each other. Click a dot to open that debate.
- [x] **Tree upgrades.** Column labels (Opening, Reply 1, Reply 2…), a stronger highlight on the path you took, and arrow-key navigation (← parent, → first reply, ↑↓ other replies).
- [x] **Phone.** Put the argument first and fold the tree into a "Show map" toggle. Add a sticky bar with Step back / Other reply / Map.
- [x] **"Your path" recap** at every end point: the moves you took, the kind of disagreement you landed on, and "Copy as text" for pasting into a discussion.
- [x] **Phone reader and outline.** On phones each move fills the screen: summary, full text where it is written, sources last, replies pinned at the bottom (three, with Show all), and a full-screen "Whole debate" map (pannable, zoom buttons, tap to select, then Read this move). The map is hidden on phones; desktop is unchanged.
- [x] **Thumbnail** for the gallery card and link previews.

## Phase 8: Show how ratings are made

- [x] **Rating rubric** on the page. Strong means the move survives the best reply, rests on solid evidence, and claims no more than the evidence shows. Solid means it's reasonable but has a real gap. Weak means it's common but the evidence or logic doesn't hold.
- [x] **"Why this rating"** on every move rated strong. Audit each against the rubric and change ratings where the rubric disagrees.
- [ ] **Blind re-rating** by a separate reviewer that never sees the current ratings (a person, or a separate AI agent: the owner OK'd this on Dec 1, 2026). Publish where the reviewer and the map disagree.

## Phase 9: Fill the biggest gaps

- [x] **"AI slop is ruining the internet"** (society). One of the most common complaints on Reddit, and not yet its own debate.
- [x] **"AI is built on the Global South, for the Global North"** (ethics). Data colonialism, where models get trained and who they serve, and language coverage. This deepens two perspectives that are only partly covered.
- [x] **"It's fine if AI eventually replaces us"** (minds). The "successor" view held by some accelerationists, and its critics.
- [x] **"Will AI spread wealth around, or concentrate it?"** (money). Capital vs. labor, who owns stock, AI leveling skills, cheap AI as a gain, redistribution proposals (AI taxes, a public AI fund), and the gap between countries. Linked to the jobs, abundance and Global South debates.
- [x] **"AI is completely fine, there are no real ethical concerns"** (ethics). The mirror image of "AI should never be used", so both doors start from an equally extreme position.
- [ ] Keep adding debates as feedback comes in, and favor whatever readers say is missing most.

## Phase 10: Upkeep

- [ ] Quarterly evidence sweep as a scheduled task (needs the owner's OK). Until then the sweep is a periodic pass that `node scripts/scorecard.js` flags when due (`loop/periodic.json`, "watchlist"); a weekly scheduled run is drafted, switched off, in `loop/schedule.md`.
- [ ] Triage reader feedback and disputes after each sweep.
- [ ] Steelman sign-off and outside re-rating (Phases 1 and 3) remain the most valuable things a person can do.

# Round 3 (Nov 2026): Rosé Pine Moon and a map-first layout

See `docs/plan-round3.md` for the plan, the review and the layout options.

- [x] Rosé Pine Moon palette, with contrast checked (all text at 4.5:1 or better)
- [x] Map-first stage with a floating card (design B), and a bottom sheet on phones
- [x] Debate list in a drawer with reading progress; search with highlighting and keyboard navigation
- [x] Fit and readable default zoom, drag to pan, arrow keys, and reply-to-map highlighting
- [x] "Where to next" at end points
- [x] Accessibility audit: 0 axe-core violations
- [ ] Owner review of the phone reader on a real phone (reader scrolling, the reply footer, and the whole-debate outline)

# Ongoing: depth (started Nov 28, 2026)

Every move gets an in-depth body (see CONTRIBUTING, "Writing the in-depth body"). `check.js` prints coverage on every run.

Priority order:
1. **Openings and first replies** of every debate. These are the most-read moves, about 200 in all.
2. **Moves rated strong.** Their ratings should be checkable from the body alone.
3. **Everything else,** one whole debate at a time, starting with the most-visited.

Work in batches of one to three debates per session, re-checking evidence as each move is deepened, and rate-check each move again once its body is written. A fuller body sometimes shows that a move is stronger or weaker than its summary suggested.

- [x] Model debate: "Refusing AI is a privilege" (all moves)
- [ ] Openings and first replies, across all debates
- [ ] Strong-rated moves
- [ ] Remaining moves, debate by debate

