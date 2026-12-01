# Reddit debate check (Dec 1, 2026)

The owner asked for ten AI debates from Reddit comment threads. For each one, this note checks whether its back-and-forth path is on the map. Proposals for the gaps are below. **Update (Dec 1): the owner picked all nine proposals, and they are now on the map, sourced and reviewed (see the loop log). Proposal 10 (optional) was not added.**

## Method and limits

- Reddit pages are blocked from this environment (the proxy returns 403). Per the coordinator's instruction, there was no workaround: no caches, archives, mirrors or third-party readers. The threads were read **only through web-search excerpts** (`site:reddit.com` queries), which often quote long comment chains. Reply order is inferred from those excerpts and may be incomplete. Thread ages come from search snippets and are approximate (seen Dec 1, 2026).
- The posts are evidence of what people argue, never of what's true. Any new move still needs primary sources before it goes on the map.
- No usernames were recorded. Paths are paraphrased.
- Coverage verdicts were checked against node titles, summaries and bodies (outline plus grep over `data/threads/*.json`).

## Tally

**1 fully covered, 8 partly covered, 1 missing.**

| # | Debate | Verdict | Closest moves |
|---|---|---|---|
| 1 | Will AI replace software engineers / jobs? | Partly | `jobs` j1, j2, j1a1a1; `never` n6 |
| 2 | If AI art used consented, paid data, would the objection die? | Partly | `ethical` et1/et1a; `copy` c3/c3a; `aiart` ar2a |
| 3 | Data-center water use | **Fully** | `water` w1a, w2, w3/w3a, w3a1 |
| 4 | Data centers in my town / power bills | Partly | `bubble` bb3c/bb3c1; `energy` e1b/e1b1; `water` w1a1, w2 |
| 5 | Students cheating with AI | Partly | `skills` s2/s2a; `tutor` tu1/tu1a; `okay` ok1a |
| 6 | ChatGPT as therapist or companion | Partly | `health` hl2/hl2a; `connect` h1/h1a; `psychosis` ps2a |
| 7 | AI-written code at work | Partly | `productivity` pd1/pd2; `meta` m4a1/m4a1a; `career` cr1 |
| 8 | AI forced into every product | **Missing** | only `privacy` p1/p1a (data opt-out) |
| 9 | How seriously to take extinction risk | Partly | `xrisk` x4/x4a, x2a1a1, x5b1; `hype` hp0 |
| 10 | Who gets paid if AGI does all the work? | Partly | `wealth` wr3/wr3a, wr4/wr4a; `jobs` j2; `abundance` ab2 |

## The ten threads

### 1. Will AI replace software engineers? (Partly)
Source: https://www.reddit.com/r/AskProgrammers/comments/1xjobfy/why_is_everyone_saying_that_ai_will_replace/ ; related: https://www.reddit.com/r/singularity/comments/1wu3daw/ai_and_jobs

Path: Someone still has to build and run the systems → decision-makers don't understand AI and only look to the next earnings call → AI is already replacing jobs → several firms that cut staff for AI hired people back months later → if 10 people can do the work of 100, 90 jobs go → (excavator analogy) firms grow output instead of cutting. In the related thread: the new jobs will be done by AI too, so "how many horses have jobs now?" → reply: farm work fell from a large share of jobs in 1900 and people found other work; the losses were short-term for the blacksmiths.

On the map: "tech creates jobs" (j1), "productivity creates demand" (j2), "the cause isn't settled" (j1a1a1), tractors (n6).
Missing: (a) **cuts made because bosses believe AI can do the job, even when it can't**, and the rehiring that follows (AI-washing of layoffs); (b) **the horse analogy**: what if the new jobs are automated too? Only `ri3a` touches it.

### 2. Consent, pay and contracts for AI art (Partly)
Source: https://www.reddit.com/r/aiwars/comments/1ny489k/consent_pay_and_contracts_does_that_kill_the_ai/

Path: If models were trained only on consented, paid work, the theft argument would die → critics would just move to jobs and the environment → licensed models (an Adobe image model is named) already exist and critics ignore them → for many the objection is about values, not the data → companies would pay once, then never again, and lock artists out of future income.

On the map: consent and payment (et1) and its reply about big firms (et1a), deals go to big rights-holders (c3a), "fix the training" (ar2a), and `meta` on shifting objections.
Missing: **"licensed models exist; does the objection survive?"** as a test, with the reply that **a one-time buyout isn't a fair deal for artists**. The map says licensed models exist (ar2a) but never asks whether critics accept them.

### 3. Data-center water (Fully covered)
Source: https://www.reddit.com/r/environment/comments/1rgdii2/google_data_centers_expected_water_use_made_public/ ; related: https://www.reddit.com/r/IsItBullshit/comments/1wblq32/

Path: millions of gallons of drinking water; towns trade away their water security → the estimates leave out water at the power plant → not if it's wind or solar → a million gallons is a rounding error next to rivers and farm irrigation; eat less meat → why not closed loops? Evaporative cooling is cheaper → it's consumptive use that needs permits, which are rare in dry places.

On the map: w1a (power-plant water), w3/w3a (golf, farms, what's counted), w3a1 (closed loops), w1a1 (siting), w2 (local pushback).
Small optional edit: the related thread turns on **water withdrawn vs water consumed**. A clause in w3a could make that distinction explicit.

### 4. A data center in my town (Partly)
Source: https://www.reddit.com/r/moderatepolitics/comments/1vnazhf/computing_facilities_can_save_big_and_keep_cool/

Path: don't build data centers only the wealthy want → they're necessary; this is NIMBYism → the objection is water and energy → people can't even tell whether data centers raised their bill, and the water is tiny → one commenter ranks their reasons: AI isn't useful first, then power and labor imbalance, then bills, with the environment last ("smaller than I thought") → make them pay for their own infrastructure.

On the map: ratepayer protections (bb3c/bb3c1), "fix energy policy" (e1b1), siting and pushback (w1a1, w2/w2a).
Missing: (a) the **local trade-off as a question**: few permanent jobs per site, tax breaks, bills, noise, land (one Reddit thread claims about 92 jobs per site on average; needs a primary source); (b) the point that **stated environmental reasons can stand in for "AI isn't worth it"**. This may fit `meta`.

### 5. Students cheating with AI (Partly)
Sources: https://www.reddit.com/r/Teachers/comments/1qitl09/is_anyone_actually_managing_ai_in_your_schools_or/ ; https://www.reddit.com/r/teaching/comments/1xea7dy/ai_cheating_is_rampant

Path: back to pen and paper, with zeros for AI work → our board tells teachers to use AI, even for grading → oral exams make AI useless for marks → kids reliant since Covid scramble. In the second thread: design AI-allowed assignments or use oral exams; AI is the future.

On the map: "students use it as a substitute" (s2) → "change how they test" (s2a); tu1/tu1a; ok1a.
Missing: (a) **teachers grading with AI while students are barred from it** (a fairness reply); (b) **AI detectors are unreliable and false accusations damage trust**. Detectors are only named in passing elsewhere.

### 6. ChatGPT for therapy and company (Partly)
Sources: https://www.reddit.com/r/Anxiety/comments/1lg2g1g/do_not_use_chatgpt_for_therapy/ ; https://www.reddit.com/r/ChatGPT/comments/1w8bqv0/ ; https://www.reddit.com/r/loneliness/comments/1p3x2r3/

Path: a social worker says don't; they've seen it go badly → treat it like an actor playing a therapist → when no one else listens, kind words feel human → hearing my own words reflected back helps → it tells you what you want to hear, and guardrails were added after the fact → fine for small things when you're broke or traveling; see a therapist for the big things. Also: therapists cost money, have waitlists and aren't there at 2 a.m. In the loneliness thread: it made me lonelier within a week → it gave me confidence for a real relationship → it contradicted me → it's built to please.

On the map: harm and the no-therapist reply (hl2/hl2a), helps lonely people / hooks the vulnerable (h1/h1a), agreeable chatbots in `psychosis` (ps2a).
Missing: (a) **"it tells you what you want to hear"** as a general critic move outside psychosis, with the defender reply that it can push back or be asked to challenge you; (b) **"a supplement, not a replacement"** as a defender reply under `connect` h0. This matches the existing coherence-audit lead.

### 7. AI-written code at work (Partly)
Sources: https://www.reddit.com/r/ExperiencedDevs/comments/1s9pkif/experienced_teams_that_went_hard_on_ai_did_you/ ; https://www.reddit.com/r/ExperiencedDevs/comments/1pem6eg/ ; https://www.reddit.com/r/ExperiencedDevs/comments/1s5ra5c/

Path: AI code is worse than top engineers' code → you own the code however it was written → trust drops and reviews slow down → if AI made you faster, the quality bar should rise → it depends on the engineer; strong engineers get equal or better results → you can still tell in review. In the other threads: AI cuts the cost of writing code, not of reviewing it; juniors can't debug what the tool wrote, so how do juniors become seniors?

On the map: gains vary / pilots don't pay off (pd1, pd2), users overrate it (m4a1/m4a1a), entry-level jobs shrinking (cr1).
Missing: (a) **the work moves to reviewers**; (b) **the junior-to-senior pipeline**: if juniors don't learn by writing code, where do seniors come from? (`skills` covers students, not new workers.)

### 8. AI forced into everything (Missing)
Sources: https://www.reddit.com/r/ArtificialInteligence/comments/1xu2cv9/ai_fatigue_isnt_about_ai_itself_its_about_how/ ; https://www.reddit.com/r/antiai/comments/1q8tlyh/ ; https://www.reddit.com/r/customerexperience/comments/1xrpftn/

Path: AI is useful, but it's shoved into everything (search summaries, even toothbrushes) → it's the look of progress without results → too many features, and nobody checks which ones helped → like the blockchain craze, except it now sits between you and search or support; give us a toggle. In another thread: it's hype and fear of missing out → many customers do want it; it's the fastest-adopted consumer tech, and shareholders expect it. On support bots: they're built to deflect, a confident wrong answer is worse than no bot, and a good bot hands off to a human.

On the map: only data-training opt-outs (p1/p1a). No move about AI features pushed on users, about choice, or about support bots.

### 9. How seriously to take extinction risk (Partly)
Sources: https://www.reddit.com/r/ArtificialInteligence/comments/1xh3zuo/how_seriously_are_taking_the_risks/ ; related: https://www.reddit.com/r/singularity/comments/1bogrys/

Path: some Nobel laureates put the odds at 10 to 20% → like an asteroid, present harms matter more → they make it sound scary for money → without AI we're doomed anyway by pollution and war, so roll the dice → the odds are tiny → extremists using it is the real danger → maybe it will take a disaster short of extinction to wake people up. Related: critics say AI is both useless and too dangerous; the reply is that those are different camps.

On the map: speculative vs visible harms (x4/x4a), doom as marketing (hp0), caution costs lives (x2a1a1), misuse not takeover (x5b1).
Missing: (a) **"we're in trouble without it, so the gamble is worth it"** (a stronger version of x2a1a1); (b) **the "warning shot"**: a smaller disaster may come first and prompt action. The "useless and dangerous at once" point could deepen `meta` or `hype`.

### 10. Who gets paid if AGI does all the work? (Partly)
Sources: https://www.reddit.com/r/AskEconomics/comments/1y0ug2c/if_agi_gives_an_unlimited_supply_of_work_wouldnt/ ; https://www.reddit.com/r/AskReddit/comments/1qzfhdo/ ; https://www.reddit.com/r/PostAIHumanity/comments/1oligii/

Path: AGI does all the work, the top 1% get richer, and basic income becomes mass charity → (economist's reply) you can't supply everything and leave people poor; unmet wants create demand for work → AGI meets the needs of people who hire, not of people who get hired → the two are linked. Other threads: the elite would rather we starve; basic income beats the welfare cliff but could push up prices; give people a stake in capital instead (universal basic capital).

On the map: cheap AI spreads gains / cheaper help isn't a bigger share (wr3/wr3a), governments can share gains (wr4…), productivity creates demand (j2), abundance for whom (ab2).
Missing: (a) **"demand needs money, not just need"** as a reply under j2; (b) a **basic-income debate thread**: does it work, and does it cause inflation?; (c) **universal basic capital / citizen stakes**, which would use the unused leads facts (Trump accounts, a sovereign wealth fund, Norway's fund).

## Extra lead (not in the ten): AI music
Sources: https://www.reddit.com/r/SunoAI/comments/1uvc3p4/ ; https://www.reddit.com/r/truespotify/comments/1u38jkn/ ; https://www.reddit.com/r/aiMusic/comments/1wbp2fm/

Paths: AI lets songwriters who can't afford recording make finished songs; "learn production software" is gatekeeping, and production-as-musicianship is a recent idea. Against: streaming apps don't let you filter or block AI tracks, so label them; some submission services ban AI because listeners don't want it. The map has music only inside copyright moves. Possible new branch: **labeling and flooding on streaming platforms**.

## Proposals (owner picked 1 to 9 on Dec 1; added)

Each new move still needs primary sources before it goes in.

1. **New debate: "AI is being pushed on people who didn't ask for it."** Opening: features forced into search, phones and support, with no off switch. Defender: adoption is fast and many people use the features; firms test what works. Critic reply: usage isn't consent when there's no toggle. Second branch: support bots built to deflect vs bots that hand off to a human. Cross-links to `privacy` p1a ("defaults decide") and `hype`.
2. **`jobs`: two branches.** (a) Under j1a: "Firms cut on what bosses believe AI can do, then rehire," with a reply that some cuts stick. (b) Under j1: "What if the new jobs get automated too?" (horses vs farmers), with a cross-link to `never` n6.
3. **`connect`: two moves.** A defender reply under h0, "a supplement, not a replacement," which fills the existing audit lead. A critic branch, "it tells you what you want to hear," with the reply that it can be set up to push back. Cross-link to `psychosis` ps2a and `health` hl2a.
4. **Local data centers.** A new branch under `energy` or `bubble`, or a small new debate: "Should a town accept a data center?" It covers few permanent jobs, tax breaks, bills and noise against tax revenue and grid upgrades.
5. **`productivity` or `career`: two moves.** "The work moves to code review," under pd1. "How do juniors become seniors?", under cr1, with a reply about AI as a teaching tool.
6. **`skills`: two replies under s2a.** "Teachers grade with AI while students can't use it." "Detectors give false accusations, which hurts trust."
7. **`ethical` or `aiart`: a branch under et1.** "Licensed models exist, so does the objection survive?" The reply is that a one-time buyout locks artists out.
8. **`wealth`: a branch.** Universal basic capital / citizen stakes. Plus a reply under `jobs` j2: "demand needs money, not just need."
9. **`xrisk`: two moves.** "Without AI we face other disasters, so the gamble is worth it." "A warning shot may come first."
10. **Optional:** the withdrawal-vs-consumption clause in `water` w3a, and an AI-music labeling branch.

## Facts gathered for the nine additions (Dec 1, 2026; pages opened unless marked)

Forced AI:
- ACCC sued Microsoft (Oct 27, 2025): about 2.7M Australian subscribers allegedly told to accept Copilot and higher prices or cancel; a cheaper "Classic" plan without Copilot shown only in the cancellation flow. Personal plan rose 45% (A$109 to A$159), Family 29%. https://www.accc.gov.au/media-release/microsoft-in-court-for-allegedly-misleading-millions-of-australians-over-microsoft-365-subscriptions (used)
- Microsoft apologized by email (Nov 2025), said it "could have been clearer," offered refunds to those switching to Classic. https://tech.yahoo.com/ai/copilot/articles/microsoft-apologizes-australian-365-users-044449290.html (used)
- Google: AI Overviews over 2.5B monthly users (I/O, May 19, 2026, company figure). https://blog.google/innovation-and-ai/sundar-pichai-io-2026 (used). Google's Search Help calls them a core feature that can't be turned off (via webtrafficnews and Keywords Everywhere explainers; Help page itself not opened).
- Pew (Jun 9-15, 2025, 5,023 adults): about six in ten want more control over how AI is used in their lives; 17% comfortable. https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/ (used)
- Firefox 148 (Feb 24, 2026) added "Block AI enhancements," one switch for current and future AI features. https://blog.mozilla.org/en/firefox/ai-controls (used). DuckDuckGo offers noai.duckduckgo.com. https://duckduckgo.com/duckduckgo-help-pages/results/how-to-filter-out-ai-images-in-duckduckgo-search-results (used)
- Gartner survey (2024): 64% of customers would prefer companies didn't use AI in service; 53% would consider switching. https://www.gartner.com/en/newsroom/press-releases/2024-07-09-gartner-survey-finds-64-percent-of-customers-would-prefer-that-companies-didnt-use-ai-for-customer-service (used)
- Moffatt v. Air Canada (Feb 14, 2024, BC Civil Resolution Tribunal): airline liable for its chatbot's wrong bereavement-fare answer. https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/ (used)
- Klarna: AI assistant took two-thirds of chats (2.3M) in its first month (Feb 2024, company figure); May 2025 resumed hiring humans so customers can always reach one. https://www.customerexperiencedive.com/news/klarna-reinvests-human-talent-customer-service-AI/747586/ ; CEO told Bloomberg the AI approach gave "lower quality": https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396 (used)

Jobs:
- Challenger: AI cited in 54,836 announced US job cuts in 2025; 71,825 since 2023. https://www.challengergray.com/blog/2025-year-end-challenger-report-highest-q4-layoffs-since-2008-lowest-ytd-hiring-since-2010/ (used)
- Oxford Economics (Jan 2026, via Fortune): AI-cited cuts were about 4.5% of reported job cuts in Jan-Nov 2025; suggests AI is cover. https://fortune.com/2026/01/07/ai-layoffs-convenient-corporate-fiction-true-false-oxford-economics-productivity/ (used)
- Forrester Predictions 2026: half of AI-attributed layoffs quietly reversed, jobs returning offshore or at lower wages. https://www.forrester.com/blogs/future-of-work-predictions-2026-whats-coming-for-work-and-the-workforce (used)
- Gartner (Nov 5, 2026; 275 service leaders, Jul-Aug 2026): 21% cut agents because of AI (avg 16.7%); 7% already rehired, 11% plan to; "cut fast, rehire later." https://www.gartner.com/en/newsroom/press-releases/2026-11-05-gartner-survey-finds-21-percent-of-service-and-support-leaders-have-reduced-human-agent-headcount-because-of-ai (used)
- Leontief (1983): humans could go the way of horses. Fortune Jan 13, 2026 (Goldman: about 25% of work hours could be automated). https://fortune.com/2026/01/13/humans-could-go-the-way-of-horses-goldman-ai-job-apocalypse-unemployment/ ; WEF reply. https://www.weforum.org/stories/2024/08/why-ai-will-not-lead-to-a-world-without-work/ (used)

Connect:
- Common Sense Media (Jul 16, 2025): 72% of teens 13-17 have used AI companions; 80% prioritize real friendships; about one in three find AI talks as satisfying as or more than with friends. https://www.commonsensemedia.org/press-releases/nearly-3-in-4-teens-have-used-ai-companions-new-national-survey-finds (used)
- MIT Media Lab and OpenAI (Mar 21, 2025): RCT, nearly 1,000 people, four weeks; extended daily use associated with worse outcomes incl. loneliness; authors say not causal; not yet peer reviewed. https://www.media.mit.edu/posts/openai-mit-research-collaboration-affective-use-and-emotional-wellbeing-in-chatgpt/ (used)
- Cheng et al., Science (Mar 2026): 11 models endorsed users 49% more often than humans; 2,000 prompts from r/AmITheAsshole; 2,400+ participants grew more convinced they were right, less likely to apologize, trusted the flattering AI more. https://news.stanford.edu/stories/2026/03/ai-advice-sycophantic-models-research (used)

Local data centers:
- Loudoun County, VA (county page): real property rate fell from $1.145 (tax year 2016) to $0.805 per $100 (2026); the county credits data-center revenue for this and for cutting the vehicle tax rate; expects that revenue to plateau within 5 to 10 years. No dollar total given. https://www.loudoun.gov/6409/Data-Centers-Tax-Revenues-County-Budget (used)
- Good Jobs First (via Bloomberg Government, Apr 24, 2025): states lose more than $3B a year to data-center tax exemptions; at least 10 states forgo over $100M each. https://news.bgov.com/esg/state-losses-from-data-center-tax-breaks-top-3-billion-annually (used, partly paywalled)
- Virginia forfeited $1.6B in fiscal 2025 through data-center exemptions, up 118% (state financial report, via The Register, Jan 7, 2026); the state cites JLARC: 74,000 jobs and $9.1B of GDP supported. https://www.theregister.com/2026/01/07/datacenter_tax_breaks_virginia/ (used)
- Bahar and Wright (Brookings, May 2026, updated Aug 2026): ~1,500 facilities vs 52 canceled projects; first large data center raises county data-processing jobs 56% over a decade; roughly 100 to 200 jobs at a typical county; wages unchanged; home prices up 2 to 5%. https://www.brookings.edu/articles/new-evidence-on-data-center-employment-effects/ (used)

Code review and juniors:
- Faros AI (Jul 2025, 10,000+ developers, 1,255 teams; vendor study): high-AI teams merged 98% more pull requests, but review time rose 91%; bugs per developer up 9%; no significant company-level improvement. https://www.faros.ai/blog/ai-productivity-paradox-report-2025 (used)
- AWS CEO Matt Garman (Aug 2025, via The Register): replacing junior staff with AI is "the dumbest thing I've ever heard"; asks who will have learned anything in ten years. https://www.theregister.com/2025/08/21/aws_ceo_entry_level_jobs_opinion/ (used)

Schools:
- Gallup and Walton Family Foundation (Jun 2025; 2,232 US public K-12 teachers): six in ten used AI for work in 2024-25; weekly users report saving 5.9 hours a week; 37% use it to prepare to teach at least monthly; most never use it for grading (75%). https://news.gallup.com/poll/691967/three-teachers-weekly-saving-six-weeks-year.aspx (used)
- Northeastern (May 2025, via Fortune citing NYT): a student who found ChatGPT output in a professor's notes asked for a refund of just over $8,000; the university rejected it. https://fortune.com/2025/05/15/chatgpt-openai-northeastern-college-student-tuition-fees-back-catching-professor/ (used)
- Stanford HAI (May 2023): seven detectors flagged 61% of TOEFL essays by non-native writers as AI; near-perfect on US eighth-graders' essays. Existing key `detectors`.

Licensed art models:
- Adobe pays Stock contributors a yearly Firefly bonus at its discretion, amounts vary, no figure published; 2026 is the fourth year; no opt-out for Stock content; future bonuses not promised. https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/firefly-faq.html (agent-read, summary)
- Getty (2023 statement in The Register; CEO in AIwire 2025): contributors get an annual pro rata share of the generator's revenue, "into eternity"; no percentage given. https://www.theregister.com/2023/09/26/getty_ai_image_service/ ; https://dev.aiwire.net/2025/04/17/how-getty-images-built-a-generative-ai-model-without-scraping-the-web/ (used)

Wealth and demand:
- IRS: Trump Accounts are IRAs for children; Treasury auto-enrolled eligible children from Oct 1, 2026; a one-time $1,000 federal contribution for US citizens born 2025 through 2028. https://irs.gov/trumpaccounts (used)
- GOBankingRates (Dec 2025, citing White House estimates): $1,000 alone grows to about $2,577 to $21,229 by age 18 depending on returns. https://www.gobankingrates.com/investing/strategy/what-1k-in-trump-account-for-your-kid-could-grow-to/ (used)
- Korinek and Suh (2024): if full automation is reached and human tasks are bounded, wages collapse; even before that, automation outpacing capital can push wages down. https://arxiv.org/abs/2403.12107 (used)

Extinction risk:
- Bostrom, "Optimal Timing for Superintelligence" (working paper, Jan 2026): compares building it to risky surgery for a fatal condition, not Russian roulette; 170,000 people die each day; under his assumptions it raises life expectancy if the risk is under 97%; answers Yudkowsky and Soares's call for a global ban; warns that a bungled pause can backfire. https://nickbostrom.com/optimal.pdf (used)
- Holly Elmore (PauseAI US), May 2025: the default outcome of a smaller AI disaster is confusion, misattribution or normalization; warning shots only work if people already have a model of what they mean. https://hollyelmore.substack.com/p/the-myth-of-ai-warning-shots-as-cavalry (used)
