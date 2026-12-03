# Scheduled runs: a drafted option (OFF)

**Status: off.** The owner decided on Nov 28, 2026 that runs are not scheduled: the owner starts each run and sets its length. Nothing in this file is switched on. It is written so the owner can turn a schedule on later in one step, and so whoever sets it up doesn't have to design it.

## What it would do

Once a week, a fresh session follows `LOOP.md` for a fixed time budget, ships what passes review, and posts a short summary for the owner to read when convenient. Between runs, nothing happens.

## Proposed settings (the owner picks)

| Setting | Proposal | Why |
|---|---|---|
| How often | Weekly | Enough to keep evidence fresh and depth rising; little enough that the owner can read every summary. |
| When | A fixed day and time the owner picks | Summaries arrive when they'll be read. |
| Length | 60 minutes | The length of past runs that worked well. |
| Mode | Rotate by week of the month: 1 `depth`, 2 `evidence` (including the watch-list sweep), 3 `depth`, 4 `audit` if `node scripts/scorecard.js` lists any pass as DUE, otherwise `gaps` | Keeps any one queue from being ignored. See "Modes" in `LOOP.md`. |
| Shipping | Same as a manual run: reviewed units go straight to `main` and the page | Matches the owner's standing rule; every unit stays revertible. A cautious alternative is to push to a `loop/weekly-YYYY-MM-DD` branch for the owner to merge. |
| Summary | A short post to the owner, in the place the owner names when switching the schedule on | Where the owner already follows the project. |

## The prompt for each run

The scheduled task's whole prompt, so the run doesn't depend on anything outside the repo:

```
Run the AI Debate Map improvement loop, unattended.
Repo: j-dandelion/ai-debate-map. Read LOOP.md and follow it exactly, in mode <MODE> for 60 minutes by the clock.
Nobody is available to answer questions during this run. Anything that needs the owner (a decision listed as pending,
a sign-in, an approval a tool asks for, a change involving a company whose model contributes to the map that has no
independent reviewer) is parked in research/leads.md under Next, not done.
Follow the stop rules in LOOP.md. If check.js or the browser tests fail and can't be fixed inside the unit, ship nothing
from that unit.
At the end, post a summary of at most 120 words: units shipped (with commits), the scorecard rows that changed,
anything parked for the owner, and the next run's top lead.
```

Replace `<MODE>` per the rotation, or use `mixed`.

## Brakes

- **Two bad runs pause the schedule.** If two runs in a row ship nothing, or both trigger a stop rule (the scorecard rows record `units` and `stopped`), the next run only posts "Paused: <reason>" and does no work until the owner says to resume. Record the pause in `docs/loop-log.md`.
- **Scorecard drift.** If a better/worse row in `node scripts/scorecard.js` gets worse two runs in a row without an explanation in the log, the summary says so first.
- **Cost.** Subagents run on the smallest capable model, few at a time (owner preference, Nov 30, 2026).
- **No new schedules from inside a run.** A run never creates, changes or deletes a schedule; only the owner does.

## Turning it on, and off

To turn it on, the owner tells Claude (in a chat or in the AI Debate Map project) something like: "Turn on the weekly loop run from loop/schedule.md, <day> at <time>, shipping straight to main." The settings the owner gives are then recorded under "Owner decisions" in `docs/loop-log.md`, and this file's status line changes to on.

To turn it off, the owner says so in the same way. The schedule is removed, the decision is logged, and the status line goes back to off.
