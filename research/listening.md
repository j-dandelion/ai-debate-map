# Listening: what people actually argue

The map should cover the arguments people really make, in roughly the words they use. Each run that does a listening pass adds a dated entry.

## How to read social media from here

- **Reddit and X pages can't be fetched directly.** The fetch tool blocks them. Use web search with `site:reddit.com` or `site:x.com` plus a topic. Snippets and the titles of threads usually show the argument.
- **Readable directly:** Hacker News (including mirrors such as hn.svelte.dev), Lemmy (lemmy.world), Tildes, Bluesky posts that are indexed, Substack, and aggregators like Digg that quote X threads.
- **Queries that worked:** `site:reddit.com AI debate argument "anti-AI" <month year>`.
- Treat posts as evidence of what people argue, never as evidence that it's true. Facts still need primary sources.
- Don't record usernames or personal details. Note the argument and roughly how common it seems.

## Recurring arguments (running tally)

| Argument | Where seen | On the map? |
|---|---|---|
| Anti-AI arguments are mostly copyright, the environment and "AI psychosis" (a pro-AI framing) | Lemmy, 2026 | Yes (psychosis added Nov 28) |
| "Real farmers don't use tractors": refusing AI is like refusing farm machinery | X and Reddit, June 2026 | **No** (lead) |
| Being anti-AI works as an identity signal; dissent invites a pile-on | Substack, Tildes | Partly (`meta`) |
| People who build with AI see critics as stuck in 2023 | X via Digg | Partly (`hype`, `wall`) |
| AI uses lots of resources and gives nothing back | LessWrong shortform quoting a common claim | Yes (`energy`, `use`) |
| "AI is inevitable, so resisting is pointless" (and the reply that inevitability is a sales pitch) | HN "LLM Inevitabilism" thread, 1,700+ points (Jul 2025); essays by Furze, Sanguinetti (IE), Eisikovits | **Added** (`inevit`, Nov 28) |
| AI writes bad code and creates tech debt / huge productivity gains | HN, constantly (2026) | Yes (`productivity`, `meta` m4a1) |
| AI hardware goes obsolete fast, unlike fiber in 2000 | HN (2026) | Yes (`bubble`, "Chips age in years, fiber in decades") |
| "Is AI moving faster than people think?" (a viral Feb 2026 X post by an AI company CEO, about 80M views, and replies) | X via podcasts | Partly (`hype`, `agi`) |
| "Generative AI is an engineering disaster" (The Atlantic) vs "LLMs are the only thing that works" | X via Digg (2026) | Partly (`wall`) |
| Mocking AI companionship vs "for some it's their only positive interaction" | Reddit roundups (Jan 2026) | Partly (`connect` h1) |
| Chatbots feeding delusions ("AI psychosis") | Reddit, Straight Dope, news (2025 to 2026) | **Added** (`psychosis`) |
| "Real farmers don't use tractors" | X and Reddit (Jun 2026) | **Added** (`never` n6) |
| AI features forced into every product with no off switch; support bots built to deflect | Reddit (r/ArtificialInteligence, r/antiai, r/customerexperience), 2026 | **No** (proposal, Dec 1) |
| Layoffs blamed on AI, then rehiring; bosses cut on what they believe AI can do | Reddit (r/AskProgrammers), 2026 | Partly (`jobs`) |
| "How many horses have jobs now?" (the new jobs get automated too) | Reddit (r/singularity), 2026 | Partly (`never` n6, `ri3a`) |
| ChatGPT as therapist: tells you what you want to hear vs helps when no one else listens | Reddit (r/Anxiety, r/ChatGPT, r/loneliness), 2025 to 2026 | Partly (`health` hl2, `connect` h1) |
| AI code shifts work to reviewers; how do juniors become seniors? | Reddit (r/ExperiencedDevs), 2026 | Partly (`productivity`, `career`) |
| Should my town accept a data center? (jobs, bills, tax breaks) | Reddit (r/moderatepolitics), 2026 | Partly (`bubble` bb3c, `water` w2) |
| Licensed AI art models exist, so does the objection survive? | Reddit (r/aiwars), 2025 | Partly (`ethical` et1) |
| Teachers grade with AI while students are barred; detectors misfire | Reddit (r/Teachers, r/teaching), 2026 | Partly (`skills` s2a) |
| "We're doomed without AI, so roll the dice"; a warning-shot disaster first | Reddit (r/ArtificialInteligence), 2026 | Partly (`xrisk`) |
| Basic income vs basic capital if AGI does the work | Reddit (r/AskEconomics, r/AskReddit), 2026 | Partly (`wealth`) |
| Data-center water: power-plant water, golf and farms, closed loops | Reddit (r/environment), 2026 | Yes (`water`) |
| AI music: lets non-producers finish songs vs flooding streaming without labels | Reddit (r/SunoAI, r/truespotify), 2026 | Partly (`copy` only) |
| Automated moderation bans accounts with no human to appeal to | AnandTech "anti-AI thread" (most posts on one page), news on Meta bans (2025 to 2026) | **No** (lead, Dec 5) |
| "You're not using it right" (pro side) vs critics who say they've tried it | Tildes, HN (2026) | Partly (`meta`) |
| The middle gets attacked from both sides: AI users seen as "compromised" by critics | Tildes (Apr 2026) | Partly (`meta`) |
| AI hype is crypto again: "the same exact people making the same exact claims" | HN (2026) | Partly (`hype`, `bubble`) |
| Bot accounts and AI-written comments crowd out real discussion | HN "How much of HN is AI?" (2026) | Partly (`slop`) |
| Depending on hosted AI a provider can cut off or change | HN, AnandTech (2025 to 2026) | Partly (`open`, `smallbiz`) |

## Log

- **2026-11-28:** First pass during setup. One search; leads recorded in `leads.md`.
- **2026-11-28 (run 2):** Searched `site:reddit.com AI debate`, `site:x.com` hot takes and Ask HN threads. Reddit roundup newsletters on Google Groups (search "Reddit AI Summary" or "Redsum Intelligence") are a useful way to see Reddit topics, since Reddit itself is blocked. New lead: AI "inevitabilism." Confirmed the map already covers several recurring arguments (chip depreciation, code quality).
- **2026-11-28 (run 3):** Searched the inevitability framing (essays, HN thread, academic papers). Found the argument comes in three versions: it will spread, someone else will build it, and resisting is pointless. The critique says it hides choices and serves sellers; the reply is that a claim's origin doesn't decide its truth. Turned into the `inevit` debate.
- **2026-12-01:** Owner-requested check of ten Reddit comment debates against the map. Reddit itself returned 403 from here; no caches, archives or mirrors were used, only `site:reddit.com` search excerpts, which quote long comment chains. Result: 1 fully covered, 8 partly, 1 missing. Details and proposals in `research/notes/reddit-check-2026-12-01.md`.
- **2026-12-05:** Read five pages: an Ask HN thread on why HN is "so anti-AI", the HN thread "How much of HN is AI?", a Tildes thread on "The center has a bias" (Apr 2026), a Substack essay listing 15 clusters of anti-AI complaints (Sep 2025), and one page of AnandTech's "anti-AI thread" (Oct 2025). The most common arguments, across most pages: real but limited productivity gains; unreliable output that needs checking; jobs and devalued skills; environmental costs (and the reply that they're exaggerated); training without consent; concentrated power; hype compared to crypto; slop and bots; skill loss; and the pro-side "you're not using it right". Nearly all are on the map. New lead: automated moderation that bans people with no human review, which was most of one AnandTech page and has 2026 news coverage of Meta. Reddit search returned only titles this time.
