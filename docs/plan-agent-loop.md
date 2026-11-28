# Plan: a continuous-improvement agent loop

Status: **built** (Nov 28, 2026). The runbook is `LOOP.md`. The owner's decisions below replace the approval tiers and schedule in this proposal.

## Goal

Keep the map improving without a human starting each session: deepen moves, keep evidence current, act on reader feedback, and fill gaps. The loop must not degrade what makes the map worth reading. That means its fairness, its honest ratings, its sourcing and its flagged conflict of interest.

## How it runs

The loop is a set of **scheduled tasks**. Each run starts a fresh session with no memory of earlier chats, so everything it needs lives in the repo:

- `LOOP.md` is the runbook. Each scheduled task's prompt is only "Follow LOOP.md, mode X."
- `docs/loop-log.md` is the run log: one dated entry per run, saying what changed, what was skipped and why, and the metrics before and after.
- `ROADMAP.md`, `CONTRIBUTING.md` and `docs/rating-audit.md` are the standing rules the loop already follows.

### One run, step by step

1. **Orient.** Pull `main`. Read `LOOP.md`, the latest log entries and `ROADMAP.md`. Run `check.js` for the current metrics.
2. **Pick work.** `scripts/queue.js` (new) ranks candidate tasks from five queues (below) and returns the top batch for this mode. The batch is small: one to three debates, or about ten moves.
3. **Research.** Web search for every figure. Record sources in `data/sources.json`. Follow the copyright rules (paraphrase; short quotes only).
4. **Edit data.** Only files in `data/` and docs, unless the mode is `ui`.
5. **Self-check.** Run `check.js` (no errors, and no new balance or lopsidedness warnings), build, run the Playwright interaction test at three widths, and run axe (0 violations).
6. **Independent review.** A separate review agent sees only the diff and the cited sources, never the reasoning that produced them. It checks:
   - each claim against its source
   - each rating against the rubric
   - neutrality: equal effort for both sides and no editorializing
   - copyright
   - plain language

   It returns *approve*, *approve with fixes*, or *reject* with reasons. Rejected items are reverted and logged, not argued with.
7. **Ship by risk tier** (see "Approval tiers").
8. **Log and notify.** Append to `docs/loop-log.md`, tick `ROADMAP.md` and send a short notification: what changed, plus anything waiting for the owner.

### Stopping rules

- If tests fail, nothing is published. The run logs the failure and stops.
- Two failed or rejected runs in a row pause the loop, and the owner gets notified.
- No run deletes a debate, removes a perspective, or rewrites the rubric or the "Rules that stay fixed" section of `ROADMAP.md`.

## The five work queues

| Queue | What it picks | Source of truth |
|---|---|---|
| **Depth** | Moves without an in-depth body, in roadmap priority order: openings and first replies, then strong moves, then the rest | `check.js` depth report |
| **Evidence** | Moves whose `checked` date is older than 6 months, and fast-moving topics (jobs, bubble, energy, law) older than 3 | `checked` field |
| **Feedback** | New reader submissions: "My view isn't here" and "I'd rate this differently" | Artifact database (`feedback/`, `disputes/`) |
| **Gaps** | New debates or replies that major news, or repeated reader requests, show are missing | Search plus feedback |
| **Polish** | Accessibility regressions, broken links, layout issues at the tested widths | axe, link check, screenshots |

Rating disputes are triaged, not auto-applied. The loop re-checks the move against the rubric and logs the outcome in `docs/rating-audit.md`. A rating change follows the approval tiers like any other change.

## Approval tiers

| Tier | Examples | What happens |
|---|---|---|
| **Low** | New in-depth bodies; refreshed figures with the same meaning; new sources; fixing a broken link | Auto-published if the review agent approves |
| **Medium** | New replies inside an existing debate; reworded summaries; triaged rating disputes with no change | Auto-published if approved, and flagged in the notification so the owner can skim it |
| **High** | Any rating change; new debates; new perspectives; any `src/` or layout change; anything about Anthropic or Claude (conflict of interest) | Goes to a branch and a pull request. The owner merges. The loop republishes after the merge |

The standing rule still holds: every merge to `main` that changes `data/` or `src/` is followed by a rebuild and a republish of the public page.

## Schedule (proposed)

| Mode | When | Batch |
|---|---|---|
| `depth` | Every other day | 1 to 3 debates |
| `evidence` | Weekly | Up to 15 stale moves, fast-moving topics first |
| `feedback` | Weekly, after `evidence` | All new submissions |
| `gaps` | Monthly | One proposal at most (high tier, so a pull request) |
| `audit` | Quarterly | Blind re-rating of a 10% sample by a reviewer that never sees the current ratings; disagreements are logged |

## Metrics the log tracks

- Depth coverage: overall, and for openings and first replies
- Stale moves (older than 6 months)
- Open reader feedback, and the median days to triage
- Balance: strong moves and last words per side, and openings by direction
- Review-agent rejection rate (if it climbs, the loop is getting sloppy)
- How often a blind re-rating agrees with the map

## Build steps

1. Write `LOOP.md` (runbook and modes), `scripts/queue.js` (picks the work), the review-agent prompt and `docs/loop-log.md`.
2. Add a fast-topic list and a link checker to `check.js`.
3. Do one **dry run** of each mode by hand: produce the diff and the review, without publishing.
4. Owner reviews the dry runs.
5. Create the scheduled tasks. Start with `depth` and `evidence` only. Add `feedback`, `gaps` and `audit` after two weeks without problems.

## Owner decisions needed

1. **How much runs without you:** the tiers above (recommended), pull requests for everything, or auto-publish everything that passes review.
2. **Cadence:** as proposed, or slower (weekly depth).
3. **Reading reader submissions:** the loop needs to read the feedback and disputes database. Reasons on disputes are currently visible to anyone with the public link, so this may be the moment to make them private.
4. **Notifications:** a phone push after each run, only when something needs you, or email.

## Owner decisions (Nov 28, 2026)

- **No approval gate.** Every change that passes self-review or a reviewer subagent ships right away. The owner reviews the live results later. The approval tiers above are dropped.
- **History is the undo button.** One commit per unit, never rewritten, so any change can be reverted.
- **No scheduled tasks for now.** The owner starts runs and says how long to work.
- **Persistent research.** Findings and leads are saved in `research/` for the next run.
- **Listen to real arguments** on Reddit, X and elsewhere (see `research/listening.md`).
