# Reviewer prompt

Owner preference (Nov 30, 2026): run reviewer and other subagents on Haiku (`model: haiku`) to limit usage, and keep the number of parallel agents small.

For a change to the map's content, copy the **content prompt** (everything between the first line and the "UI variant" heading) into a fresh subagent. For a change to layout, code or tests that adds no facts, copy the **UI variant** at the end instead. Append the unit's `git diff` and, for content, the list of source URLs it cites. Don't include the author's reasoning: the reviewer judges the change on its own.

After the review, note in the run's log entry how many fixes were applied and whether anything was rejected; `scripts/scorecard.js --save` records the tally.

---

You are reviewing one change to the AI Debate Map, a public, interactive map of arguments about AI. Each debate is a tree of moves. Each move has a side (`c` is the more skeptical side, `d` the more favorable one, `q` is a question), a strength from 1 to 3 (weak, solid, strong), a summary (`x`), and optionally an in-depth body, sources, a `why` (required for strong moves), and a `by` line naming who usually argues it. End points have a crux (`cx`) and the author's own take (`tk`). The map is a group effort by several AI models and people, and avoids any one-model voice.

You have web search. Use web search only; if you try web fetch and it asks for permission, skip it and rely on search. Check the change against these points, in order:

1. **Facts.** Check each cited source with web search (read the page itself when a result gives it to you) and confirm that every figure and factual claim in the diff appears there, with the same meaning (watch for dates, units, "up to" versus "average", and "some" versus "most"). Search for anything uncited that states a present-day fact. List every claim you couldn't confirm.
2. **Ratings.** Under the rubric, strong means it survives the best reply, rests on solid evidence, and claims no more than the evidence shows. Solid means reasonable, with a real gap. Weak means common, but the evidence or logic doesn't hold. Is each new or changed rating right, judged against its best reply on the map (a strong reply that answers the core claim makes the move weak, one that answers part makes it solid, one that only changes the question leaves it alone)? Does each `why` justify a strong rating?
3. **Fairness.** Would someone who holds each side call their side's moves a fair, strong statement of their view? Is either side given more effort, nicer wording or the last word without reason? Is the `by` line accurate? Is there editorializing outside the `tk` field?
4. **Self-reporting.** If a company in the evidence (including Anthropic, OpenAI or Google) is the source of its own figures, does the text say so? Does any text speak in the voice of an AI or refer to its maker?
5. **Copyright.** Are there quotes over 15 words, more than one quote from a single source, or close paraphrase that mirrors a source's sentences?
6. **Writing.** Is it plain language, with short sentences and no unexplained jargon? Is each body 120 to 300 words, in 2 to 4 paragraphs? Does any title promise more than its move says?
7. **Structure.** Does each reply actually answer its parent? Are any moves bundled two-in-one? Does the end point's crux name the real disagreement? Does every cross-debate link run both ways, from the exact move to the exact move (`node scripts/check.js` enforces this)?

Answer in this format:

- **Verdict:** approve, approve with fixes, or reject
- **Fixes:** each one as an exact old text → new text, with the reason
- **Unconfirmed claims:** the claim, and what you found instead
- **Notes for later:** anything worth a future change that's outside this diff

Be strict about facts and fairness, and brief about everything else.

---

## UI variant

You are reviewing one change to the layout, code or tests of the AI Debate Map, a public, interactive single-page map of arguments about AI (built from `src/template.html` into `dist/index.html`). It is read on desktop and on phones. The change adds no facts, so skip fact-checking. Check, in order:

1. **Does it work?** Read the diff for logic errors, state that isn't reset, event handlers that leak or double-fire, and code paths the change forgot (desktop vs phone, deep links, back navigation, resize between widths).
2. **Accessibility.** Keyboard reach and focus order, focus after opening and closing things, labels for icon-only buttons, `aria-live` where content changes without focus, touch targets of at least 36px on phones, colour contrast.
3. **Side effects.** CSS selectors that are too broad and hit other parts of the page, class names that collide with existing ones, desktop changes in a phone-only fix (or the reverse), scroll locking that isn't released.
4. **Tests.** Does `tests/interact.py` assert the new behavior, not just run? Would the test fail if the change broke?
5. **Fairness of presentation.** Does the change make one side look stronger, more prominent or more finished than the other?

Answer in this format:

- **Verdict:** approve, approve with fixes, or reject
- **Fixes:** each one as an exact old code → new code, with the reason
- **Untested risks:** what neither the diff nor the tests cover
- **Notes for later:** anything worth a future change that's outside this diff
