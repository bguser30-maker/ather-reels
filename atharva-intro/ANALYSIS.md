# Reference forensic analysis — Instagram reel Dg4RHh8NhX5

Source: downloaded with yt-dlp (`ref/ref.mp4`, 2,638,078 B). Analysed frame by frame, 2 fps /
0.5 fps contact sheets, 30 fps transition strips (`ref/tr/A..N.png`), per-frame pixel diffs
(`ref/analyze.py`), audio envelope/spectral pass (`ref/audio_analysis.py`).

## Technical facts (measured)
- Duration **32.853 s**, **1,969 frames**, **60 fps** CFR.
- Resolution **1080 × 1200** (9:10 portrait), VP9, ~557 kb/s.
- Audio: AAC LC 48 kHz stereo, 79 kb/s, peak −1.4 dBFS, integrated RMS ≈ −18.3 dBFS.
- No talking head, no live footage. 100 % kinetic typography + UI metaphors over gradient
  backgrounds. Blurred screenshot strips appear only as soft background texture.
- Grade: every coloured scene is a soft radial gradient + heavy bloom/defocus + vignette +
  fine grain. Type is slightly glowed (not neon).

## Scene map (from pixel diff + sheets)
Only one "hard" pixel cut is detected numerically (24.4 s) because most transitions are
blur-blooms, floods or continuity moves; boundaries below are the visual cuts.

| # | time | scene |
|---|------|-------|
| 1 | 0.00–2.10 | **White** `#FCFCFC`/`#E6E6E6`. "Hey, I'm a video editor." builds word-by-word, each word blur-in + tiny scale pop, emoji stickers (✋ 🎬 🤩) pop in around it. |
| 2 | 2.10–4.50 | Cut to **red-pink radial bloom** (`#FE6768` core, `#FBC7C6` outside) growing from centre while "My name is" and the name resolve from blur → sharp; sparkle `+` pop at 3.5; impact at 3.16. |
| 3 | 4.50–5.40 | **White**. Five app icons (Figma/Slack/YouTube/Calendar 10/person) spring onto a ring around a black pill "Challenging Myself". |
| 4 | 5.40–7.30 | **Lime** `#A5D26D→#83BC3E`. White card "Video Editing / − $1000 + / slider $0…$1000" pops in, then the camera pulls back until the card shrinks to nothing and lime fills the frame. |
| 5 | 7.30–9.00 | Cut to **rust-orange** vignette (`#602507` edges, `#EE7A2E` glow). "For the last few years" typed letter-by-letter with a bright caret, huge, centred. |
| 6 | 9.00–15.60 | Cut to **deep blue** (`#051B39` edges → `#4C97E7` glow). Glass search pill types "What's on the agenda today?"; a grey caption bar beneath reveals the sentence word-by-word with karaoke highlight; a "Fast" dropdown flashes; blurred screenshot strips pass; chips "No audience / No agency / behind me" sit scattered and blur; "behind me" holds. |
| 7 | 15.60–16.60 | **White**. The blue chip **floods the whole frame, then contracts into a blue pill that stretches and thins out** while two blue pills land: "Just an obsession with" / "creating better videos". |
| 8 | 16.60–22.30 | **Magenta multi-stop** (`#7A59B2` → `#D66874` → `#EEA45C`). "I'll be posting on" ghost-typed; 3D Instagram logo scales and glows with slow push-in. |
| 9 | 22.30–24.45 | Cut to **sage-lime** `#C7E8B2`. "I will keep making" (making ghosted). Camera pushes in, bg drifts sage → white-grey. |
| 10 | 24.45–24.90 | **Black** `#000`. Same words continue: "Keep **posting**" (blue) "and see what happens" (red) — the text survives the background cut. |
| 11 | 24.90–26.40 | **White-grey**. Red "see what happens" glitches/scrambles (blur + horizontal smear) then dissolves. |
| 12 | 26.40–28.80 | Floating words "my" / "1st" / "client" land one by one (client inside a soft ring), light bg. |
| 13 | 28.80–29.80 | Calendar grid 7…30 scrolling up, one day pill in blue riding the scroll; it becomes a big blue dot on white, then fades. |
| 14 | 29.80–33.00 | **Black**. "that makes it exciting" (exciting in green), then the handle "eemann.ae" assembles with a green glow and holds; fade out. |

## Transition grammar (measured, 30 fps strips)
1. **Blur-bloom hard cut** (white→red at 2.1): no wipe, no dissolve; a defocused colour field
   blooms from centre and sharpens into the type. ~0.35 s.
2. **Zoom-out to void** (card at 6.7–7.4): camera pulls back until the card collapses to a
   point; cut while the frame is pure colour.
3. **Flood + contract** (15.6–16.4): a small UI chip scales up to fill the frame, then the
   colour mass shrinks into a pill and stretches out of frame. The colour is the anchor.
4. **Word continuity across a bg cut** (24.45): the same words ("Keep posting") ride through
   sage → white → black; only the background changes on the beat.
5. **Scrub/glitch** (24.9–25.4): text multiplies with horizontal blur offsets and scrambles.
6. **Word landing** (26.4–27.2): each word drops in from 1.15 scale + 14 px blur to rest, with
   a soft circular glow behind the key word.
7. **Scroll-driven reveal** (28.8–29.6): calendar rows translate up linearly, a blue pill rides
   the scroll, then the pill becomes a dot that dissolves.
8. Typewriter with caret (7.4, 9.2), karaoke caption highlight (9.6–11), sparkle pops (3.5),
   slow push-ins on coloured scenes (1.0–1.04), micro camera shake on impacts.

## Typography
- One grotesque family throughout (Inter / General Sans class): double-storey `a`, splayed `M`,
  straight-cut terminals. Weights: 400–500 for connectives, 700–900 for heroes.
- Tracking tight (−1.5 % to −3 %), line-height ~0.95 on heroes.
- Mixed sizes inside one line: small connective ("is", "and") at ~0.55× the hero word, baseline
  aligned. Heroes 120–220 px on the 1200 px canvas.
- Every word enters with blur-in + scale 1.12→1.0 + opacity ramp ~180 ms; exits by blur-out or
  by the whole scene transition. Nothing slides linearly except the calendar.
- Stickers: real emoji (✋ 🎬 🤩 ✨) plus the 3D Instagram logo (prerendered glyph, glows).

## Sound design (measured)
- Continuous VO (male, conversational, ~150 words/min), quiet music bed under it the whole
  time, SFX only on beats: word reveals (~1.14/1.54/1.90), name impact (3.16), zoom (7.04),
  flood (14.84, 15.36, 15.68), green cut (22.02, 22.58), glitch (24.14, 25.64), word landings
  (26.96, 27.78), calendar (29.02, 29.68), handle (31.36, 31.72).
- Loudness: −18 to −22 dBFS body, brief −12 dBFS lifts at 19–21 s and 25–29 s, no clipping.

## VO transcript (auto, corrected by ear/context)
"Hey, I'm a video editor. My name is Eeman. I'm challenging myself to earn a thousand dollars
through editing. For the last few years I have been doing what I enjoy most — editing videos.
Right now I have no audience, no agency behind me. Just an obsession with creating better
videos. So from today I will be posting on Instagram. I will keep making ... until I land my
first client. I honestly don't know how long this is going to take, and that's what makes it
exciting."

## Story skeleton to reuse (WHAT changes, HOW stays)
1. Role hook → name → age (new beat) → "challenging myself to build my own tech" → the card.
2. Past: "last few years … what I enjoy most — editing videos."
3. Present honesty: "no team, no clients … just an obsession with building better."
4. Today: "I'll be sharing everything I build" + handle.
5. Keep building → "my first users" → calendar → "makes it exciting" → handle end card.
