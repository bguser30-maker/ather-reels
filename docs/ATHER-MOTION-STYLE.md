# ATHER MOTION STYLE — universal default for every Ather reel

The **default motion language** for all Ather edits. Any agent, on any reel project, reads
this first and builds in this style unless the owner overrides it for a job. It is
project-agnostic — NOT tied to Gemini, PaperPit, Spotify or any single reference.

Authority: owner (Atharva). Source reference, re-measured frame-accurately 2026-12-13:
the **“Pintreset”** Pinterest-concept loop (Instagram `DgXYGwOtrsn`). He pointed at it and
said: *“I like this type of edits — transitions, morphs, convert, zooms. Learn this style.”*
His rejection of an earlier cut: *“looks like a slideshow — not my style.”*

---

## 0. THE ONE LAW

**A reel is one continuous piece of matter changing state — never a sequence of slides.**

Every transition must answer: **what object survives, and how does it change?**
If nothing survives, redesign it. The reference does this relentlessly: a phrase becomes a
search field, the search field becomes a pill, the pill’s logo becomes a text caret, cards
spiral into a logo, a logo constellation collapses into a wordmark. Nothing “appears”.

---

## 1. NON-NEGOTIABLES

1. **No dissolves, no bare fades.** Opacity snaps ≤ 2 frames only when unavoidable; never
   as the transition. The only hard cut in the reference happens once (through black).
2. **Element continuity.** One anchor object persists through every change (logo, pill,
   caret, card, wordmark, chart). The world changes around the anchor.
3. **Continuous micro-motion.** Cards glow/orbit, logos breathe, carets blink, backgrounds
   drift. No frozen frame outside a deliberate breathing hold.
4. **Accelerate through, land fast.** Speed peaks *through* the edit; the next state arrives
   slightly scaled and resolves. Never ease slowly into a landing.
5. **Camera is real** — push-in, punch, orbit, shake on impact.
6. **Colour is a transition tool** — brand floods, background dims to black, radial blooms.
   Use them instead of fades.
7. **60 fps** for square/loop social. 30 fps only when the platform forces it.
8. **Real UI micro-detail** — live typing with a blinking caret, placeholder graying,
   hover states, cursor. It sells “software”, not “motion graphic”.
9. **Loop-friendly** — the last frame can cut back to the first.
10. **Legibility is sacred** — wordmarks/captions correct, centered, never clipped.

---

## 2. SIGNATURE MECHANICS (the actual reference — copy these)

Measured from `DgXYGwOtrsn` (1080×1080, 60 fps, 14.77 s loop). These seven are the style.

### M1 — Orbit-implode
Glowing thumbnail cards travel on an **arc orbit** around the centre, each with a soft
pink glow, plus floating diamonds; then **spiral inward** and merge into the brand mark.
- Cards keep their glow; the glow field intensifies as they converge.
- Duration ~0.5–0.7 s; ease-in (accelerating) into the merge.
- The merge resolves to a small brand squircle, **not** a white flash.

### M2 — Mark → caret → field (convert)  ← the money transition
The brand mark (red squircle with white diamond) shrinks to a tiny square → becomes a
**red text caret** → a **search pill grows around the caret** and the placeholder fades in.
- Same centre, continuous scale; the square/caret/pill are one object changing state.
- Duration ~0.25–0.4 s. This is what “convert, not cut” means.

### M3 — Live typing
The caret types a real query (here “How to get inspiration?”); placeholder grays out; the
caret blinks; the field submits. Text pops per-character (30–60 ms), never a block swap.

### M4 — Dim + colour flood
Background **dims white → grey → black** while the anchor pill holds position; then the
pill **floods brand red** from one edge. Anchor survives; nothing fades.
- Dim ~0.25–0.45 s; flood ~0.15–0.25 s. This replaces a scene change.

### M5 — The single hard cut (through black)
Once per piece, at maximum black, a hard cut to the bloom (diff spike ~220). Deliberate,
earned, and only after a dark hold. Never use black cuts as a routine transition.

### M6 — Radial constellation
Cards explode outward from the logo onto **spokes with thin connector lines** (a network/
mind-map of ideas), rotate/drift, and later **collapse back in**. Diamonds ride the spokes.
- Burst ~0.3–0.5 s (expo.out with overshoot); collapse ~0.4 s (expo.in).

### M7 — Letter morph → wordmark
A dot becomes the **“i”**, the stem grows, and the wordmark **“Pintreset”** composes letter
by letter, colour-shifting black→brand-red. Per-letter stagger 40–70 ms; no fade.

---

## 3. MEASURED TIMELINE (one 14.77 s loop; proof, not vibes)

Per-frame mean-diff (0–255): cuts/dips spike 20–220; morphs 10–20; intended dark hold still
breathes (~0.3–0.8). Extract frames + numpy to reproduce.

| Time (s) | Beat | Mechanics |
|---|---|---|
| 0.00–0.30 | open | large “Out of ideas?” phrase on light, composing/scaling |
| 0.30–2.10 | build | phrase settles; glowing thumbnail cards + diamonds fly onto an arc orbit |
| 2.97–3.60 | **M1** | cards **spiral-implode** into the centre → red squircle w/ white diamond → tiny square |
| 3.40–4.30 | **M2** | square → **red caret** → search pill grows (“Search or …”) on pink grid |
| 4.30–7.20 | **M3** | caret types **“How to get inspiration?”**; placeholder grays; submits |
| 7.20–7.95 | **M4** | bg dims white→grey→black; pill **floods red** → red pill on black |
| 7.95–9.65 | hold | black background, red “Search” pill + cursor; breathing (~2 s) |
| 9.73 | **M5** | one **hard cut** black → pink bloom (diff 220) |
| 9.73–13.30 | **M6** | cards **burst out** onto spokes around the P logo, rotate/drift, collapse |
| 13.30–14.77 | **M7** | constellation → logo → dot → “i” → **“Pintreset”** wordmark (black→red) |
| 14.77 | loop | cuts back to “Out of ideas?” |

**Common misreadings to avoid:** it is not “Pintreset” at the open (it opens on
“Out of ideas?”); the 3.35 s moment is **not a white flash** (it is the card implosion);
the middle is **not** a card grid (it is a typing search field). Copy the real thing.

---

## 4. EASING & DURATION

```
--ease-out:    cubic-bezier(0.23, 1, 0.32, 1)   /* enters / resolves / reveals */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)  /* on-screen moves, morphs */
--ease-in:     cubic-bezier(0.64, 0, 0.78, 0)   /* accelerate into a merge/cut */
--expo-out:    cubic-bezier(0.16, 1, 0.3, 1)    /* bursts, punch-in landings */
--expo-in:     cubic-bezier(0.7, 0, 0.84, 0)    /* exits toward camera, collapses */
```

| Beat | Duration |
|---|---|
| Orbit-implode / merge | 500–700 ms |
| Mark → caret → field | 250–400 ms |
| Type per char | 30–60 ms |
| Dim + colour flood | dim 250–450 ms, flood 150–250 ms |
| Hard cut (through black) | 1–2 frames, once |
| Constellation burst / collapse | 300–500 ms / ~400 ms |
| Letter morph | 40–70 ms per letter |
| Breathing hold | 1.5–2.5 s |

Rule: **if a tween can be 0.3 s instead of 0.5 s, do it.**

---

## 5. AGENT BUILD CHECKLIST

1. **Storyboard in transitions.** For each beat: anchor → next state → mechanic (M1–M7)
   → duration. No anchor = redesign.
2. **One paused deterministic timeline** (GSAP `window.__timelines[...]`, seek per frame).
   `fromTo` needs `immediateRender:false` when scheduled after 0.
3. **Morphs share a centre**; interpolate shape, never swap.
4. **Zoom on an inner wrapper** with a fixed `transform-origin` set at build time.
5. **Motion blur in post** (`scripts/mblur.py`, 0.15/0.30/0.55) inside transition windows
   only (~10–20 frames); never CSS blur on large elements.
6. **Probe** t−1, the cut, t+2–6 at 4× crop before any full render.
7. **Render → mux → verify** (ffprobe, md5, 4-up QC tile) → **deliver** (mp4 + poster + preview
   grid, md5 both ends).

### Self-reject if any is true
- A scene fades in/out as the transition → fail.
- An element appears from nowhere instead of morphing from the anchor → fail.
- Two consecutive near-identical frames outside a breathing hold → fail.
- `ease`/`linear` on an entrance or landing → fail.
- A transition is a scene swap, not an object changing state → fail.
- It reads as separate slides at 0.5× speed → fail.

---

## 6. APPLYING TO EXISTING PROJECTS
- **PaperPit commercial** (v3 rejected as “slideshow”): rebuild as M1–M7. The chart, order
  ticket, journal and logo are **anchors** that persist and convert; the chart is a camera
  move, not a panel fading in; the brand colour floods/dims carry transitions. See
  `paperpit-commercial/LEDGER.md`.
- **Any new reel**: start here. Only palette + content change; the grammar is fixed.

---

## 7. WHEN THE OWNER SAYS…
- *“looks like a slideshow”* → a transition lost its anchor; rebuild as morph/convert/flood.
- *“same transitions”* → copy M1–M7 mechanics, not the layout.
- *“watch it more carefully”* → re-extract frames, rebuild transition strips at 1×, re-measure.
- *“faster”* → move to the low end of every duration.

---

*Living document. When a new reference is judged “my style”, append its measured mechanics.
Never rewrite the laws without the owner.*
