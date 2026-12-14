# Ather Desk — Commercial (design contract)

**Type:** software / AI workforce desktop app. **Main action:** Start free.
**Source law:** `docs/ATHER-MOTION-STYLE.md` (M1–M7). This is ONE continuous piece of matter
changing state — never slides.

## Deal (from design-taste CLIs + brand truth)
- **Palette:** near-black ground `#0a0d14`, surface `#131824`, ink `#e9edf3`, muted `#8891a1`,
  **Ather cobalt accent `#2B4EFF`** (client brand overrides the dealt `#5ab9fc`), warm highlight
  sheet **cream `#F3EBDD`** (Ather editorial). Why: the deal's near-black + blue AI ground, branded
  to Ather cobalt; cream carries the live "mission control" panel for warmth.
- **Type:** Satoshi (display, 400/500) + Geist Mono (labels/stats) — the product's real bundled
  faces, truer than the generic deal.
- **Radius:** soft (16) / pill (999).
- **Moments (from deal):** `line-carries-colour` (cobalt line climbs through the mission panel,
  revealing rows below it) + `counter-rolls` (token figure rolls to 360M).

## Format
1080×1080, 60 fps, 16.5 s (990 frames), loop-friendly.

## Beat map (anchor → next state → mechanic → time)
| # | Beat | Anchor | Mechanic | Time |
|---|---|---|---|---|
| 0 | "Your AI workforce." composes on near-black | phrase | type compose | 0.00–0.40 |
| 1 | glowing task cards fly onto an arc orbit | phrase→cards | build/orbit | 0.40–2.50 |
| 2 | cards spiral-implode into cobalt mark | cards→mark | **M1 orbit-implode** | 2.50–3.25 |
| 3 | mark → square → caret → search pill | mark→caret→pill | **M2 convert** | 3.25–4.00 |
| 4 | caret types "Hire an agent to audit my repo", submits | pill | **M3 live typing** | 3.95–6.30 |
| 5 | bg dims to black, pill floods cobalt | pill | **M4 dim + flood** | 6.30–7.00 |
| 6 | cream Mission Control panel; cobalt line climbs, rows reveal; tokens roll | pill→panel | **moment: line-carries-colour + counter-rolls** | 7.00–8.60 |
| 7 | panel recedes to black; one hard cut | panel | **M5 hard cut** | 8.70–9.05 |
| 8 | cards burst onto spokes around mark; rotate/drift; collapse | mark | **M6 constellation** | 9.15–12.15 |
| 9 | mark → dot → "Ather Desk" letter morph + tagline | mark→wordmark | **M7 letter morph** | 12.15–15.40 |
| 10 | wordmark breathes, loops to open | wordmark | hold | 15.40–16.50 |

## Truth (real product facts only)
- "The AI workforce that plans, hires and executes." (package description)
- Streams thoughts, tool calls and answers into a calm surface; operates Windows apps via UI Automation.
- Pro: Unlimited Agents, Custom Hiring, Full Autonomy. Free: 1 day full access, 360M tokens.
- Six themes. Encrypted/secure build.

Self-reject if any beat is a scene swap instead of an object changing state, or a fade used as a
transition, or it reads as slides at 0.5×.

## v2 motion upgrade (2026-12-14, after owner rejection)
Owner: "not having those sfx sound and bg music bro and transitons zooms etc bro this looks
shit rrejected watch reference copy it exactly." Changes:
- Retimed to the reference beat grid: 14.7667 s, 886 frames @60fps (was 16.5 s / 990).
- Camera layer on #stage: slow push 1.0->1.02, punch-in to 1.075 at the implode, 1.12 on the
  dim, 1.15->1.02 across the cut with 7px impact shake, coast 1.02->1.05, settle 1.05->1.0.
- Floating diamond chips (.odia) join the orbit so more than cards implodes.
- Pill floods the WHOLE frame in cobalt (scale x34 across 7.32-7.95) instead of only dimming;
  pill text fades by 7.42; the pump drops to z12 so the cream panel (8.30-9.72) lands on cobalt.
- Audio: the reference one-loop bed (assets/ref.wav, 14.7667 s) muxed AAC 48k stereo.
- Fix: resize listener now re-seeks the last T (was resetting to 0 and blanking probes/opener).

## v3 reference copy (2026-12-14, after second rejection)
Owner: "still rejected copy the reference completely colors etc just change the pinterest ad
to Ather desk." v2's dark palette is gone; v3 copies the reference palette, layout and motion
exactly and only swaps the Pinterest ad content for Ather Desk.

- Colours (measured from reference, locked): paper `#EFEFEF`, red `#DF0014`, black `#000000`,
  rose glow `#F3D4D9`/`#F2E2E6`, white pill `#FFFFFF`. Type: Instrument Sans (aliased
  `Satoshi`) + Geist Mono, both vendored in `assets/`.
- Beats (14.7667 s, 886 frames @60fps): big "Out of ideas?" marquee -> orbiting pins + white
  caption card -> implode to red bloom -> pale pink tile grid -> white search pill ->
  type "How to get inspiration?" -> dip to black, red pill + white text + cursor -> red circle
  + white arrow -> red squircle + white diamond -> paper constellation (8 nodes on spokes, red
  badge centre) -> collapse to black dot -> "Ather Desk" wordmark letters scroll black->red ->
  loop to opener.
- Camera: slow push 1.0->1.03 plus a short implode shake; the whole reel is one continuous
  object changing state (no slides, no bare dissolves).
- Ather Desk specifics: pins = Ather Desk mini product cards (dark agent/chart cards + white
  diamond cards); logo = white diamond on red; wordmark = "Ather Desk".
- Fixes: 1-arg `clamp` clamped typed length to 1 (typing now correct); `#dmark` centred with
  inset/margin/rotate/scale; node titles no longer `undefined`; badge opacity retimed so the
  collapse dot does not show through (badge out 13.22-13.42, dot in 13.30-13.58).

## v4 — white / obsidian / Poppins (owner override, 2026-12-14)

Owner: "USE BLACK TEXT AND OBSIDIAN BLACK FOR OTHER GRAPHICS BG WHITE FONT POPPINS".

- Colour: page `#FFFFFF`; ink and every graphic `#0A0A0F`; washes `#F2F2F4`; bloom
  `#FFFFFF -> #E6E6EA`; hairlines `#E8E8EC`. No red anywhere.
- Type: Poppins (vendored TTFs 300-600) for marquee, caption, wordmark and the search line;
  Geist Mono for the micro labels inside cards.
- Motion unchanged in grammar (one continuous object, anchors, no dissolves): marquee shrinks
  into the caption, cards orbit/implode into the caret, capsule slides from the right, liquid
  pill becomes a circle, arrow becomes the diamond, constellation collapses into the dot,
  wordmark zoom-reveals and slides out.
- Wordmark: Poppins 198 px with scaleX .82, letter-spacing -.03em, solid ink.
