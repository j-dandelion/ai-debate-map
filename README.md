# AI Debate Map

An interactive flowchart of the whole public conversation about AI: ethics, hype and capabilities, money, work, safety, policy, minds and everyday use. Each step offers the replies people commonly make, so you can follow a debate move by move down to the disagreement underneath it, whether that's about facts or values.

The first version (v1) covers ethics: 16 threads that start from the hard-line claim "for ethical reasons, AI should never be used." The plan for the rest is in `ROADMAP.md`.

Each move has:
- a side (more skeptical of AI, or more favorable to it)
- a strength rating (weak, solid, strong) for how well it holds up against the evidence
- an optional "go deeper" note
- linked sources

Each end point ("where it bottoms out") names the core disagreement and gives a take on it. The takes are written by Claude, which has a stake in the debate, and the page says so.

**Live page:** https://claude.ai/artifact/WuRx8wAMFvfSvZ4pDJF8Rf (private until shared)

## Layout

| Path | What it is |
|---|---|
| `src/data.js` | All content: sources, threads, moves, and the summary lists |
| `src/template.html` | Page layout, styles and behavior. `__DATA__` is replaced with `data.js` at build time |
| `scripts/build.py` | Builds `dist/index.html` |
| `scripts/check.js` | Validates the data and prints balance stats |
| `dist/index.html` | Built, self-contained page. Publish this file |
| `ROADMAP.md` | Plan for expanding the map |
| `CONTRIBUTING.md` | How to add a move, a thread or a missing perspective |

## Working on it

```sh
node scripts/check.js      # validate links, sources and end points; print balance stats
python3 scripts/build.py   # write dist/index.html
```

Open `dist/index.html` in a browser to preview it. CI runs both scripts on every push.

## Data format (one move)

```js
{ id: "n3a", w: "c", t: "It's a picket line, not a philosophy", s: 3,
  src: ["handshake"],          // keys into SRC
  n: ["n3a1"],                 // replies; empty = end point
  x: "Main text, 1-3 sentences.",
  dp: "Optional go-deeper text.",
  cx: "End points only: the underlying disagreement.",
  tk: "End points only: the take." }
```

`w` is `"c"` (critic) or `"d"` (defender). `s` is 1 weak, 2 solid, 3 strong. A reply from the same side as its parent shows as "adds" instead of "replies."
