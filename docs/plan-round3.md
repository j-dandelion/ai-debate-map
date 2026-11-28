# Round 3 plan: Rosé Pine Moon, and a UI/UX pass

Written as plan → review → revised plan, before any code changed.

## Palette (Rosé Pine Moon, confirmed from the official `@rose-pine/palette` package, v4.0.1)

| Role | Hex | Used for on the map |
|---|---|---|
| Base | `#232136` | Page background |
| Surface | `#2a273f` | Panels: debate list, tree, sections |
| Overlay | `#393552` | Raised controls, current item |
| Muted | `#6e6a86` | Lines and dividers only. It's 3.0:1 on Base, too low for text |
| Subtle | `#908caa` | Secondary text on Base and Surface (4.9 and 4.5:1) |
| Text | `#e0def4` | Body text |
| Love | `#eb6f92` | The side more skeptical of AI |
| Foam | `#9ccfd8` | The side more favorable to AI (borders, labels) |
| Pine | `#3e8fb0` | Tint for favorable-side fills (fails as text at 4.3:1, so used only for fills) |
| Iris | `#c4a7e7` | Links and focus rings |
| Gold | `#f6c177` | "Your side," "Why this is rated strong," stale-evidence notes |
| Rose | `#ea9a97` | Not used: too close to Love to carry a different meaning |
| Highlight Low/Med/High | `#2a283e` / `#44415a` / `#56526e` | Hover states, borders, and neutral "question" boxes |

## Plan v1

**A. Theme.** Swap every color token for the Moon roles above, retint the side fills, the tree and atlas lines, and the balance chart, and regenerate the thumbnail.

**B. Orientation**
1. A sticky top bar with section links (Map, Whole conversation, Stress test, Whose views) and a search shortcut.
2. Reading progress per debate ("4 of 20 read") in the debate list, the atlas and the tree header.
3. A "Fit" button that zooms the tree to fit its panel.
4. Pointing at a reply choice lights up its box in the tree.

**C. Flow**
1. A "Where to next" block at every end point: branches of this debate you haven't read, debates this one links into, and an unread debate on the same topic.
2. Phone start screen: doors as a horizontal swipe row.
3. Search: arrow keys move through the results, matched words are highlighted, and "/" focuses the search box.

**D. Polish and accessibility**
1. A short fade when a new card appears.
2. An automated accessibility audit (axe-core) and fixes.
3. A skip link to the map, and visible focus on every control.

## Review of v1

- **Contrast is the main risk of the theme.** Subtle drops to 3.1–3.7:1 on the tinted side fills, and Love text is 3.9:1 on its own fill. *Fix:* add a lighter secondary-text color for use on fills (Subtle mixed toward Text, checked at 4.5:1 or better), and keep side-colored text on Base or Surface only.
- **Two meanings must not share a color.** In the old theme, links and the favorable side were both sky blue. Moon has Foam, Pine and Iris; *fix:* links use Iris, the favorable side uses Foam and Pine, and question boxes stay hue-free (Highlight High with a Subtle border), since a question doesn't belong to either side.
- **B1 costs height on phones,** which already have the bottom step bar. *Fix:* show the top bar only on wide screens. Phones keep the bottom bar, and its "Debates" drawer gets the section links.
- **C2's swipe row hides two of the three doors,** and opening from every direction is the point of the start screen. *Fix:* keep all three doors visible but compact on phones (title, count, one example), and fold the how-to strip into a "How to read this" toggle.
- **C1 could make end cards very long on phones.** *Fix:* order it end point, "Where to next" (at most 3 suggestions), then the path recap, with the recap folded by default on phones.
- **C3's "/" shortcut could fire while typing.** *Fix:* ignore it when focus is in a text field.
- **D1 is low value.** *Fix:* keep it to a 150 ms fade, and switch it off under reduced motion.
- **Missing from v1:** a check that the theme reaches everything (dialogs, toast, badges, the balance chart, the coverage grid); a design-notes comment update; and doing the theme first, so later screenshots show the final look.

## Plan v2 (what gets built)

1. **Theme:** Moon tokens, a secondary text color for fills, the color-meaning rules above, every component checked, and the thumbnail regenerated.
2. **Orientation:** a wide-screen top bar with section links and search, section links in the phone drawer, per-debate progress, a Fit button, and choice↔tree highlighting.
3. **Flow:** "Where to next" at end points, a compact phone start screen with a foldable how-to, and search keyboard navigation with highlighting and the "/" shortcut.
4. **Polish:** a short fade, a skip link, and an axe-core audit with fixes.
5. **Verify and ship:** check.js; Playwright at 1440, 1024 and 390 with interaction tests; axe with zero serious violations; publish; docs; commit and push.

## Change of direction: map first (design B)

Partway into the theme work, the owner pointed out that the map itself was too small and should take center stage. I proposed four layouts:

- **A:** map plus a reading column
- **B:** map first, with a floating card
- **C:** a map band on top, with the reading area below
- **D:** the map as the reading view, in columns

The owner chose **B**. What was built:

- **Stage:** the map fills the full width and the screen height under a slim top bar, on a faint dot grid. Boxes are larger (224×86, 14px text, up to 3 lines).
- **Zoom:** by default a debate scales to fit the area the card doesn't cover, but never below 86%, so text stays readable. **Fit** zooms out to the whole tree. Ctrl+scroll zooms, dragging pans, and arrow keys move between moves.
- **Floating card:** on the right, with the trail of earlier moves, Step back and Other reply, and Minimize. Hovering over a reply lights up its box on the map.
- **Phones:** the card becomes a bottom sheet with peek, half and full heights (tap or drag the handle). It replaces the earlier bottom bar.
- **Debate list:** a drawer (☰, or "/" for search), with "N of M read" on each debate. Search highlights matches, shows snippets, and supports arrow keys.
- **End points:** "Where to next" suggests an unread branch, a linked debate, and an unread debate on the same topic.
- **Accessibility:** axe-core finds 0 violations at 1440, 1024 and 390px, including with the drawer and a dialog open. There's a skip link, and the map boxes have screen-reader text for their strength and read state.
