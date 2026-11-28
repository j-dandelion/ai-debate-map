# Roadmap

The goal: map the whole conversation about AI, not just the ethics. A reader of almost any viewpoint should find their own way of thinking on the map, stated in a form they'd sign off on, and see honestly where it holds up and where it doesn't.

## Scope: the whole conversation

The map has two axes. **Topic** is what the debate is about. **Opening** is where the debate starts: against AI, for AI, or with a question (see Phase 2).

| Area | Example debates |
|---|---|
| Ethics *(v1, built)* | Never use it? Stolen work, labor, bias, privacy, environment |
| Capabilities and hype | "It's just autocomplete." Is progress hitting a wall? How near is AGI? Do benchmarks mean anything? |
| Money | Is AI a bubble? Where are the productivity gains? Who captures the value? Will it be free or expensive? |
| Work and careers | Will it take my job? Should I learn to code? Does it make people worse at their jobs? |
| Everyday use | Is it worth paying for? Can I trust its answers? Should I use it for school, health or legal questions? |
| Creativity and culture | Is AI art art? Will everything look the same? What happens to the internet? |
| Safety and long-term risk | Doom vs. "it's hype." Timelines. Can it be controlled? |
| Policy and power | Regulate now or later? Open vs. closed models. The US–China race. Big-tech concentration |
| Minds and moral status | Does it understand anything? Could it be conscious? Would that matter? |
| Society and relationships | Companions, kids, loneliness, education, trust in information |

**Sides across all topics:** the two colors keep one meaning everywhere. Pink is the side more skeptical of AI, blue the side more favorable to it. Each thread names its own sides in plain words, for example "bear / bull" for the bubble debate, so that "critic vs. defender" isn't forced onto debates where it doesn't fit.

**Kinds of end point:** besides values disagreements, many debates in the newer areas bottom out in a factual prediction, like "whether scaling keeps working." End points should be tagged as values, facts, or prediction, so readers know whether evidence could settle the question.

## Where v1 stands (Nov 2026)

- 157 moves, 16 threads, 51 end points, 71 sources
- Strong ratings: critic 34 of 83, defender 10 of 74
- Last word in a branch: critic 36, defender 15

**The first problem to fix is balance.** The map was written by Claude, which has a stake in AI being seen as ethical. Claude tried to compensate by putting each critique in its strongest form, and probably overcorrected. A pro-AI reader will notice that the critic almost always gets the last word. That isn't necessarily wrong, since some debates really do end on the critic's point, but every branch should earn its ending. It shouldn't just stop where the writer did.

## Phase 1: Fix balance and structure

- [ ] **Audit every end point.** For each one, ask: would the other side really have nothing left to say here? If they would, add their best reply and keep going until both sides are out of strong moves.
- [ ] **Re-rate the defender side** with a fresh reviewer who hasn't seen the current ratings. Compare the results and discuss every disagreement of more than one step.
- [ ] **Add a balance report to `check.js`** with last-word and strength ratios per thread, and make CI warn when a thread is lopsided without a written reason.
- [ ] **Split `data.js` into one file per thread** (JSON or YAML) so threads can be edited and reviewed independently.
- [ ] **Add fields to each move:**
  - `checked`: the date the evidence was last verified
  - `lenses`: the worldviews that typically make this move (see Phase 2)
  - `who`: a short description of who actually says this, e.g. "illustrators on Bluesky" or "e/acc founders"
- [ ] **Allow cross-links.** An end point can say "this continues in the Copyright thread" instead of duplicating it.

## Phase 2: Openings from every direction

Right now 15 of 16 threads open with an objection to AI, and the page is titled "The case against AI." That puts the burden of proof on critics and treats using AI as the default. The map should cover the whole conversation, with no side setting the frame.

### Three kinds of openings

**Starts against AI** (the current threads), e.g. "AI should never be used," "AI is built on stolen work"

**Starts for AI**: the critic answers these. They need the same steelmanning and the same honest ratings:
- "AI is just a tool. What matters is how people use it."
- "Slowing AI down costs lives" (lost medical and scientific progress)
- "Refusing AI is a privilege" (it helps most the people who can't afford lawyers, tutors or designers)
- "We have to build it before authoritarian countries do"
- "Training on public work is no different from a human learning"
- "AI-assisted art is real art"
- "AI is already safer than people at some jobs" (driving, reading scans)
- "AI will create abundance and make everyone richer"
- "Regulation now would lock in the big companies"

**Starts with a question**: no side opens, and the first replies come from both directions:
- "Is it okay for me to use AI for school / work / my art?"
- "Should I tell people when I've used AI?"
- "Who's responsible when AI causes harm: the user, the company, or no one?"
- "Should kids use AI?"
- "Is AI conscious, and would it matter?"
- "What would make an AI product ethical enough to use?" (this turns the critics' demands into a checklist)

### What has to change

- [ ] **Shared branches.** Many openings lead to the same sub-debates. For example, "Training is like human learning" and "AI is built on stolen work" both end up at fair use and market harm. Moves need to allow more than one parent, or a "continues in…" link, so the content isn't duplicated and doesn't drift apart. This is the biggest data-model change.
- [ ] **Opening picker.** Replace the topic chips with three groups (against, for, questions), each listing its openings, and keep topic as a filter.
- [ ] **Neutral framing.** Retitle the page "AI Debate Map" and rewrite the intro so neither side is cast as the one being answered.
- [ ] **Balance check.** `check.js` reports how many openings each side has and warns if one side has more than 60%.
- [ ] **Data model for sides and end points.** Each thread gets its own side labels (for example "bear / bull"), and each end point gets a `kind`: values, facts or prediction.
- [ ] **Labels for question openings.** For a question opening, the first replies are labeled by stance ("Leans yes," "Leans no," "It depends") rather than critic or defender.

## Phase 3: Represent more ways of thinking

The fix for "my view isn't here" has three parts: an inventory of whose views are covered, new threads for the gaps, and a "lens" feature so readers can find their own starting point.

### 2a. Perspective inventory

Keep a grid of perspectives against threads, marking each cell as covered, partly covered or missing. Starting list:

**Common starting points against AI**
- Working artists and illustrators who refuse it as a picket line (covered)
- Writers, translators and voice actors (partly covered)
- Labor and union perspectives, including Marxist critiques of automation and capital (partly covered)
- Environmentalists, including degrowth (partly covered)
- Religious and spiritual objections: human dignity, the meaning of work and creation, the human soul (missing)
- Traditionalist and conservative concerns: children, family, culture, effects on community (missing)
- Teachers and educators (partly covered)
- Disability advocates worried about care being automated away (missing)
- Global South and data-colonialism critiques; minority languages being left out (missing)
- Indigenous data sovereignty (missing)
- Privacy and civil-liberties advocates; surveillance and policing (partly covered)
- People who have been harmed personally by AI, for example as deepfake targets (partly covered)
- AI-safety and x-risk people who use AI but want development slowed (covered)

**Common starting points for AI**
- Accelerationists (e/acc) (missing as a named view)
- Free-market libertarians: pro-AI and anti-regulation, but also wary of big tech (missing)
- Open-source advocates: pro-AI but against closed labs (missing)
- Disability advocates for whom AI is an accessibility tool (missing)
- People who don't write fluently in English, small businesses, people who can't afford professionals (partly covered)
- Scientists and doctors who see the research benefits (partly covered)
- Artists who use AI in their own work (missing)
- Pragmatists who use it and figure the ethics belong to policy (covered)

**Neither side**
- People who think AI may itself deserve moral consideration (missing; see below)
- People who are simply undecided or don't care
- Critics of the companies but not of the technology

### 2b. New threads, in priority order

1. **Military uses and autonomous weapons.** A big gap, and one of the most common "never" arguments.
2. **Surveillance, policing and state power.**
3. **AI's own moral status.** Is it wrong to use AI if it might have experiences? Is it wrong to build it to serve? This is a real and growing position. Claude has an obvious stake here, so get outside review.
4. **Religious and meaning-of-work objections.**
5. **Children and teenagers:** development, companions, schools.
6. **Healthcare decisions:** diagnosis, insurance denials, mental-health chatbots.
7. **Open vs. closed models:** safety against concentrated power.
8. **Culture becoming more uniform:** one style, one voice, minority languages left out.
9. **Accessibility.** The strongest "never" counterexamples, made into a full thread.
10. **"Hypocrisy of AI companies":** safety talk versus racing.

### 2c. Lens feature

- A "Start from where you stand" picker at the top: "I'm an artist," "I'm worried about jobs," "I think it's all hype," "I'm pro-AI," "I'm religious," and so on.
- Each lens opens the thread where that view usually starts, and highlights the moves people with that view typically make.
- A "steelman sign-off" standard: a new perspective isn't marked covered until someone who holds it, or their own published writing, confirms the wording is fair.

## Phase 4: Collect feedback

- [ ] **"My view isn't here" button** on every move and end point. It opens a short form: what's missing, where it belongs, and a source if possible.
- **Where submissions go:**
  - While the repo is private, outside readers can't open GitHub issues. Options are a form on the page that stores submissions (needs a check on whether the artifact can store data), an external form, or making the repo public later.
  - When submissions arrive, sort them into: new move, new thread, wording fix, rating dispute, or evidence update. The issue templates in `.github/ISSUE_TEMPLATE` match these categories.
- [ ] **Show contested ratings.** A rating that many readers dispute could display "contested" next to it, with a link to the dispute.

## Phase 5: Keep the evidence current

- [ ] **Quarterly evidence sweep.** Re-check every move whose `checked` date is more than six months old. Prioritize jobs data, copyright cases, energy figures and the AI-safety research.
- [ ] **Open items to watch:**
  - The ruling in NYT v. OpenAI
  - New versions of Stanford's "Canaries" paper
  - IEA data-center updates
  - Updates to the International AI Safety Report
  - Federal preemption of state AI laws
  - Outcomes of the companion-chatbot lawsuits
- [ ] **Flag stale moves** on the page with a small "evidence from 2025" note.

## Phase 6: Reading experience

- [ ] Mark which branches a reader has already explored, using local storage
- [ ] A "random hard question" button
- [ ] An outline view for printing or reading start to finish
- [ ] Copyable link to any move (the hash links already work)
- [ ] Better mobile tree navigation: pinch to zoom or a mini-map

## Rules that stay fixed

- No side sets the frame. Openings come from every direction.
- Steelman both sides. If a move wouldn't be recognized by people who hold that view, rewrite it.
- Ratings are about evidence and reasoning, not about which side is right.
- Every factual claim gets a source, and figures carry their date.
- Keep the conflict-of-interest note while Claude writes or reviews content.
- Plain language. Explain a term the first time it appears.
