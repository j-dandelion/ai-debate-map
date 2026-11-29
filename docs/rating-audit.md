# Rating audit, November 2026

Every move rated **strong** was checked against the rubric below, along with every sourced **solid** move that no strong reply beats (so the audit could raise ratings as well as lower them). The same three tests were applied to both sides.

## Rubric

A move is **strong** only if all three hold:

1. **Evidence:** it rests on sourced facts, or on reasoning that doesn't need facts (like "where a belief comes from doesn't decide whether it's true").
2. **Scope:** it claims no more than its evidence shows.
3. **Survives:** no reply on the map answers it at full strength. A reply that changes the question doesn't count against it.

**Solid** means reasonable, with a real gap in one of those. **Weak** means common, but the evidence or the logic doesn't hold.

Every strong move now has a `why` note giving the reason, which appears on the page under "Why this rating." `check.js` fails if a strong move has no note.

## Changes

Lowered from strong to solid (7):

| Move | Side | Reason |
|---|---|---|
| n3a "It's a picket line, not a philosophy" | skeptical | No evidence. The reply about demands and end dates is a real gap. |
| m2 "AI really is unlike most nuanced issues" | skeptical | The four-factor explanation is speculative, and the reply (cars had all four too) is strong. |
| hl0 "AI shouldn't make health decisions" | skeptical | Draws a broad rule from one alleged case, and the reply (cancer screening trial) is strong. |
| o2a1 "So use the levers that actually work" | favorable | Makes an unsourced comparison of what shifts outcomes. |
| gs3a "Then build AI on the community's terms" | favorable | One small example can't support "the answer is ownership" in general. |
| pv0 "Refusing AI is a privilege" | favorable | The rise in self-represented filings is a correlation the text leans on as if it were a cause. |
| s1a1 "It depends how you use it" | favorable | Rests on a subgroup of one small study. |

Raised from solid to strong (13):

| Move | Side |
|---|---|
| n1a1 "Even generative AI has uses that are hard to call wrong" | favorable |
| d2a1a "Then go after the abuse with law" | favorable |
| j1a1a1 "The cause isn't settled" | favorable |
| sf1a "Independent checks agree" | favorable |
| sm3a "Listeners mostly ignore it" | favorable |
| op1a "Openness lets the world test and check" | favorable |
| cn1a "'Almost certainly' isn't 'certainly'" | favorable |
| sv2 "Fix how police use it, not the tool" | favorable |
| tn1a1 "Only for copies obtained legally" | skeptical |
| c1a1a "They paid after getting caught, and it sets no precedent" | skeptical |
| x1a1a2a "'Visible' is the key word" | skeptical |
| p1a "Defaults decide what most people do" | skeptical |
| hl1a "Supporting doctors isn't deciding for them" | skeptical |

## Result

Strong moves: skeptical side 57 of 177 (32%), favorable side 27 of 176 (15%). Before the audit, including the three new debates, the counts were 55 and 23.

The gap narrowed but didn't close. One explanation is that critics on this map more often make narrow claims backed by a specific study or case, while defenders more often make broad claims ("it'll work out," "fix it with policy") that are harder to rate strong under a scope test. That pattern may be real, or it may come from how Claude worded the moves. A blind re-rating by someone who didn't write them is still the real test (ROADMAP Phase 8).

## Reader feedback, November 28, 2026

The first two reader disputes came from the map's owner.

- **fa1 "The Church isn't rejecting AI": lowered from solid to weak.** The move is accurate, but it doesn't answer the dignity concern: whether the Church wants a ban has no bearing on whether AI makes work less human. The reader also pointed out that the dignity debate leaned on one religious authority. It now opens with the secular and religious case together, and adds three lines of argument: meaning beyond pay, care, and skill loss.
- **ab0 "AI will create abundance for everyone": kept at solid.** The reader rated it strong. The benefits trend holds up, but "for everyone" is a prediction that the strong reply "Abundance for whom?" isn't yet answered on. The reader's reason did expose a missing view, which is now on the map as "Abundance breaks up power instead of feeding it," with replies on both sides.

## Extinction debate restructure, November 28, 2026

A reader pointed out that "It's science fiction, and today's AI is autocomplete" merged two dismissals from opposite camps, and that labeling the worried side "Critic" made "Capabilities are moving fast" read like a typical anti-AI point. In this debate, it's the worried side that believes AI is very capable.

- Sides are now "Worried" and "Not worried", and every move says who usually argues it (the new `by` field).
- "Today's AI is just autocomplete" (AI-hype skeptics) and "Being capable isn't the same as wanting things" (AI optimists) are now separate moves.
- New branch from the most common real-world form of the objection, "There's no realistic path from smart AI to killing everyone", with replies on gradual disempowerment, cyber and bio routes, and misuse versus autonomy.
- x5b1 "Those are people misusing AI, not AI taking over" is rated strong (see its why-note).
- Reader follow-up: "AI isn't one actor" added as a reply to the gradual-disempowerment move. That move was retitled "Humans could lose control without any AI taking over", because the old title implied handing power to a single AI, which the paper doesn't claim. The answering move "The worry doesn't need AI to act as one" is rated strong, since it states the paper's own assumption.

## Depth pass, November 28, 2026

- pv0 "Refusing AI is a privilege": raised from solid back to strong. The audit had lowered it because its summary used the rise in self-represented filings as if AI caused it. The new in-depth body states that the data can't show cause, and it rests on four independent lines of evidence. Writing full bodies can change a rating in either direction, so each one gets a fresh rating check.

## Unsourced strong moves, November 28, 2026

Eleven strong moves had no source. Result:

- **Sourced (6):** ne2 (EEA "Late lessons" on leaded petrol and tobacco), hy1a (Stanford transparency index: company transparency fell in 2025), d1a1a (FTC warning on voice-clone scams, via NPR), d2a1 (study of downloadable deepfake models; preprint), a1a (training-data lawsuits, freelance-market studies), m1a1 (hiring, pirated-books, deepfake and health-cost sources already on the map).
- **Marked reasoning-only, `lg` (4):** n2, n4a1, n5a, m3. Their strength comes from logic that needs no facts (the rubric's first test), so the queue no longer lists them. Each `why` already says so.
- **Lowered from strong to solid (1):** m2a "Accepted technologies had all four too". The Smithsonian source supports the road-death and regulation parts of the cars parallel, but nothing here sources the other features (displaced trades, a few dominant firms), so "strong" claimed more than the evidence shows. Raise it again if those are sourced.
