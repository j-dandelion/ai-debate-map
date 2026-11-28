# Contributing

## Adding a move

1. Find the move you're replying to in `src/data.js` and add your move's `id` to its `n` list.
2. Add your move. Ids follow the path: a reply to `n3a` is `n3a1`, its sibling is `n3a2`, and a reply to `n3a1` is `n3a1a`.
3. If your move ends the branch, include `cx` (the underlying disagreement) and `tk` (the take). If you're extending a branch, move the parent's `cx` and `tk` down to the new end point.
4. Add any new sources to `SRC`.
5. Run `node scripts/check.js` and `python3 scripts/build.py`, then preview `dist/index.html`.

## Standards for a move

- **Recognizable:** someone who holds this view would say "yes, that's what I mean."
- **Short:** 1–3 sentences in the main text. Put detail in `dp`.
- **Sourced:** any figure or event needs a source, and figures carry their date.
- **Rated honestly:** 3 means it holds up well against the best reply. 2 means it's reasonable but has real gaps. 1 means it's common but weak.
- **Plain language:** no jargon without a short explanation.

## Adding a missing perspective

Open a "Missing perspective" issue first. Say:
- who holds the view
- what they would say first
- what the strongest reply to it is
- where it fits on the map (a new thread, or a branch of an existing one)

Mark it covered in `ROADMAP.md` only after someone who holds the view, or their own writing, confirms the wording is fair.

## Disputing a rating

Open a "Rating dispute" issue with the move id, the rating you'd give, and why.
