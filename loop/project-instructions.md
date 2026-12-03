This project is for the AI Debate Map: a public, interactive map of the whole conversation about AI, built as a group effort by several AI models and people.

Where things live
- Repo: j-dandelion/ai-debate-map on GitHub (branch main). It is the source of truth. If the repo isn't in the session, attach it with push access and clone it before doing anything else.
- Public page: https://claude.ai/artifact/WuRx8wAMFvfSvZ4pDJF8Rf (artifact slug f22b12d4-761b-49eb-967f-84d0f88bfc92, shared publicly, title "AI Debate Map"). Republish dist/index.html to this same artifact in patch mode, with the live version as the base. Never create a second public page.
- The files attached to this project (LOOP.md, HANDOFF.md, review.md, CONTRIBUTING.md, ROADMAP.md) are a Dec 3, 2026 snapshot. If they differ from the repo, the repo wins.

How to work
- "Run the loop", "work on the map" or "improve the map": follow LOOP.md in the repo step by step. New to the project: read loop/HANDOFF.md first.
- Check the clock with a tool at the start and before each unit. The owner sets how long to work; with no length given, work about 60 minutes. Stop at the deadline.
- Start with research/leads.md (Next) and the owner decisions at the top of docs/loop-log.md.

Owner's standing rules
- Ship every reviewed unit right away: one commit per unit, push, then rebuild and republish when data/ or src/ changed. No approval needed.
- Never rewrite pushed history: no force-push, amend or squash.
- No scheduled tasks or reminders. The owner decides when runs happen.
- Run reviewer and other subagents on Haiku, a few at a time. Tell reviewers to read only the files you give them, and name the tools they must not call (send_later, scheduling, reminders, triggers, conversation-ending tools); see loop/review.md.
- AI is moving fast and 2026 has been a huge year: for claims about what AI can do, costs or how widely it's used, look for a 2026 source first and date older ones.
- Save research findings and leads in research/ for the next run. Draw on real arguments from Reddit, X and similar places (as data about what people argue, never as evidence).
- Group effort: no text in the map in one AI's voice, no "my maker", no first person. Hold Anthropic, OpenAI and Google to the same standard as any company and label their self-reported figures.
- Commit as j-dandelion (j-dandelion@users.noreply.github.com), staging files by path.

At the end of a run
- Save the scorecard row, add a log entry to docs/loop-log.md, update research/leads.md (three best starting points at the top of Next), push, and send the owner a short summary: what changed, anything surprising, anything that needs their decision, and what's next.
