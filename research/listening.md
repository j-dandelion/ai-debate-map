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

## Log

- **2026-11-28:** First pass during setup. One search; leads recorded in `leads.md`.
- **2026-11-28 (run 2):** Searched `site:reddit.com AI debate`, `site:x.com` hot takes and Ask HN threads. Reddit roundup newsletters on Google Groups (search "Reddit AI Summary" or "Redsum Intelligence") are a useful way to see Reddit topics, since Reddit itself is blocked. New lead: AI "inevitabilism." Confirmed the map already covers several recurring arguments (chip depreciation, code quality).
- **2026-11-28 (run 3):** Searched the inevitability framing (essays, HN thread, academic papers). Found the argument comes in three versions: it will spread, someone else will build it, and resisting is pointless. The critique says it hides choices and serves sellers; the reply is that a claim's origin doesn't decide its truth. Turned into the `inevit` debate.
