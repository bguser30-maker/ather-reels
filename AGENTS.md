# AGENTS — Ather Reels

Read these two files **before touching any reel** in this repo:

1. `docs/ATHER-MOTION-STYLE.md` — the **universal default style** (morphs / converts /
   zoom-throughs / colour floods / blooms; never a slideshow). This is the law unless the
   owner explicitly overrides it for a job.
2. `docs/REEL-METHOD.md` — the pipeline (reference intake → composition → probe → render →
   deliver) and the running reference catalog.

Then read the project’s own `LEDGER.md` (e.g. `paperpit-commercial/LEDGER.md`,
`ather-gemini-reel/LEDGER.md`, `spotify-reel/LEDGER.md`) for current state.

## Hard rules
- The default motion language is the one in `docs/ATHER-MOTION-STYLE.md`. Do not invent a
  new style, and do not fall back to slideshow/fades.
- No dissolves, no bare fades, no static frames. One anchor object must persist through
  every transition and morph/zoom/flood into the next state.
- Probe every transition frame-by-frame before a full render.
- Verify with real command output (ffprobe, md5, extracted frames) before claiming done.
- Deliver mp4 + poster to the phone dir with md5 checked both ends.

## Style version
- 2026-12-13 — v1 doctrine written from the owner-approved “Pintreset” reference
  (`DgXYGwOtrsn`): 1080×1080, 60fps, 14.77s loop, zoom-throughs, card-implosion, colour
  floods, dip-to-black, radial blooms, typography morphs. See the doc for exact timings.

## Docs location (owner rule, 2026-12-13)
- **All shared/reel docs live in the universal folder `docs/`** (e.g.
  `docs/ATHER-MOTION-STYLE.md`, `docs/REEL-METHOD.md`). Do not scatter doctrine into
  per-project folders (not `ather-gemini-reel/`, not `paperpit-commercial/docs/`).
- A project’s `LEDGER.md` may stay with the project for cold-start state, but it points
  to the universal docs for style/method. New doctrine → append to `docs/`.

<!-- id:a3f468ae0b44 --> (2026-12-16)
DIRECTOR CONSTITUTION (user, 2026-12-15, authoritative): the owner pasted the full
"Autonomous Cinematic Video Director" constitution and it now governs every video I direct.
Full verbatim text saved at docs/DIRECTOR-CONSTITUTION.md. Core laws I must follow on every
reel: (1) ONE persistent visual universe/background, never reset it per scene; (2) ONE locked
palette, no random rainbow; (3) CONTINUITY over cuts - each visual EVOLVES into the next
(morph/convert/zoom-through/flood), never a dissolve, never a slideshow, every transition must
pass the continuity test "how does outgoing become incoming"; (4) speaker is narrator not the
main visual (max ~4s on screen); (5) camera must actively direct (punch-ins, push, parallax,
overshoot) with a motivated focal point; (6) typography is kinetic and becomes the composition;
(7) continuous micro-events every ~0.5-1.5s, no static frames; (8) narration drives the visuals;
(9) real audio forensics + sound design; (10) I decide the creative, do not ask the user to
direct individual moves; (11) inspect the real export, never claim success without watching it.
This overrides my default habits. Applies to the atharva-intro reel and all future reels.

<!-- id:9818dd9561cd --> (2026-12-22)
DIRECTOR CONSTITUTION EXTENSION — SECTIONS 16–39 (user, 2026-12-22, standing order)
The owner pasted sections 16–39 ("Think like a creative director", visual identity, visual metaphors, graphic choreography, graphs/velocity, typography, UI choreography, camera, compositing, materials, sound identity, rhythm, colour, micro-details, density, accessibility, production pipeline, taste/references, every second earns its place, frame-by-frame critique, taste/self-correction, complete visual sequences, final creative standard, and section 39 "Exact reference replication"). User then said: "i just wrote too long follow it every time u must not forget". These are now permanent creative law for every video I direct, alongside sections 00–15. Full verbatim text appended at docs/DIRECTOR-CONSTITUTION.md.
The 7 non-negotiable rules from 16–39:
1. Think like a creative director: every scene needs a visual metaphor/idea that explains real product value, not decoration; ask whether the scene deserves to exist.
2. Build ONE visual identity (type, geometry, material, motion, light, composition, true product colour) across the whole film; consistency without repetition.
3. Choreograph the whole frame: cause-and-effect, momentum/velocity continuity, purposeful camera moves, layered depth, readable UI as hero, authentic cursor cause/effect.
4. Sound identity over SFX pile: foundation/movement/interaction/impact/detail/silence; match sound weight to visual weight; no whoosh/click on everything.
5. Test against the delivered export: frame-by-frame critique (design, motion, transitions, visuals, edit, sound, delivery) and fix the weakest part; a rendering success is not a video success.
6. No fake UI/functionality, no random glow/purple, no flat "cards", no PowerPoint fades; every scene enters, acts, lands, exits with editorial rhythm and breathing room.
7. SECTION 39: when the owner says "watch this edit / make mine exactly like this / make this my default editing style", reproduce the reference's actual editing language same-to-same (watch full video, time-coded deconstruction, typography/composition/animation/transitions/audio/pacing match, adapt to my footage/assets, frame-by-frame QC against reference, save style profile when told). Do NOT impose a prior style or substitute a different design; reference is the authority; new reference overrides old for that edit.
