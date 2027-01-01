# Motion Graphics Easing — Exact Curves, Durations, Frame Counts

Learned 2027-01-01. Sources at the bottom. The one-line rule: **enter = decelerate (ease-out), exit = accelerate (ease-in), move on screen = ease-in-out.** Linear is only for loops/progress/mechanical moves. Default symmetric ease (After Effects F9, ~33%/33% influence) reads amateur; pro motion is asymmetric.

## The 5 curves that cover ~90% of reel motion

| Job | cubic-bezier | GSAP name | Feel |
|---|---|---|---|
| Hero entrance / headline pop | `0.16, 1, 0.3, 1` | expo.out | ~80% of distance in first ~20% of time, long soft settle |
| Standard entrance (card, caption block) | `0.25, 1, 0.5, 1` | power3.out | Snappy, safe default |
| Playful pop with overshoot | `0.34, 1.56, 0.64, 1` | back.out(1.7) | Passes target, settles back (y > 1 = overshoot) |
| Exit / element leaves | `0.5, 0, 0.75, 0` | power3.in | Slow start, fast vanish |
| Camera move / slide / Ken Burns | `0.83, 0, 0.17, 1` | power4.inOut | Punchy both ends, fast middle |
| Whip transition | `0.87, 0, 0.13, 1` | expo.inOut | Tight anticipation, explosive centre, rapid lock-in |

Material 3 tokens (same idea, product-UI flavour): enter `0.05, 0.7, 0.1, 1` (emphasized-decelerate) or `0, 0, 0, 1`; exit `0.3, 0, 0.8, 0.15` or `0.3, 0, 1, 1`; move `0.2, 0, 0, 1`.

## Duration by element size (not by taste)

| Element | Duration | At 30 fps |
|---|---|---|
| Word pop / caption word | 100–200 ms | 3–6 frames rise, full size ON the word (start ~250 ms early, see audio-sync guide) |
| Icon / checkmark stamp / small UI | 150–250 ms | 5–8 frames |
| Card / list item entrance | 400–500 ms | 12–15 frames (video rule of thumb: element entrance 15–24 frames max) |
| Headline / hero reveal | 500–800 ms | 15–24 frames |
| Scene transition | 250–450 ms | 8–14 frames |
| Camera move (push-in, pan) | 1–2 s | 30–60 frames |

Rules: exits take **60–75% of the entrance time**. Double the travel distance ≈ only **1.3× the duration** (not 2×). Under ~80 ms is imperceptible; over ~400 ms for a small element feels sluggish. Heavier/bigger element = longer duration, even with the same curve.

## After Effects graph-editor numbers

- F9 Easy Ease = symmetric ~33% influence both sides. Use it as a starting point only; keep Easy-Ease keys under ~60% of all keys or the scene looks default.
- Snappy entrance: outgoing influence **15–25%** (quick launch), incoming influence **80–90%** (long settle). Studios use 75–92% on the deceleration side.
- Smooth symmetric float (background drift): both sides **50–65%**.
- Speed graph shape for an entrance: one tall spike near the first key falling to 0 at rest — NOT a centred bell (that is the default ease tell).
- Entrance peak speed should land in the **first 30%** of the move; settle (within 1% of final) by **60–85%** of its frames.
- Overshoot on a pop: **3–10% of travel**, one clear pass beyond target + one return. 4+ crossings = jelly. 0% = flat landing.
- Stagger children (headline → subtitle → CTA → accent): **2–3 frames apart** at 30 fps, up to 4 for large/few items, 0 = lockstep (bad), over 8 = slow trickle. Words 2–3 frames, list items 3–5.
- Secondary property (rotation, shadow, follow-through) settles **3–6 frames after** the main property — everything stopping on one frame reads stiff.
- Exit: anticipation **3–6 frames** (small reverse move), then accelerate so it is still fast on the last visible frame. An exit that eases to a stop off-screen wastes frames.
- Hold: after entrance settles, keep **≥1.5 s** of fully settled frames for anything meant to be read (social card text: 2 s+).
- Motion blur on moving layers: shutter angle **180**, phase **-90**.

## Timing feel by frame count (30 fps)

2–4 frames snappy/instant · 6–8 quick/energetic · 12–15 normal · 20–30 slow/heavy · 40+ dramatic/weighted.

## Applying it in FFmpeg / code edits (no After Effects)

- Replace linear `zoompan`/crop ramps with an eased progress `p`: ease-out-expo `1 - 2^(-10p)`, ease-out-quint `1 - (1-p)^5`, ease-in-out-cubic `p<.5 ? 4p³ : 1-(-2p+2)³/2`. Drive scale/position from eased `p`, never from raw frame fraction.
- Pop scale recipe: 0.8 → 1.05 (overshoot, ~4 frames, ease-out) → 1.0 (settle, ~4 frames). Total ≤180 ms for a keyword pop so full size lands on the spoken word.
- Punch-in zoom (see guide 03): keep 8–12% over 4 frames, but ease the release over 3 frames with ease-in so it accelerates away.

## Self-check

1. Every entrance decelerates, every exit accelerates? 2. Any linear move that is not a loop/mechanical? 3. Stagger 2–3 frames, not lockstep? 4. Overshoot 3–10%, one crossing? 5. Exit shorter than entrance? 6. Settled hold ≥1.5 s before the next beat?

## Sources (accessed 2027-01-01)

- iart-ai/motion-design-skills — easing curve library + After Effects graph-editor influence numbers: https://www.agskills.dev/iart-ai/motion-design-skills/animation-principles?file=references%2Feasing-curves.md and https://www.agskills.dev/iart-ai/motion-design-skills/animation-principles?file=references%2Feasing-graph-editor.md
- scenario-labs/skills — After Effects motion critique rubric (peak/settle/overshoot/stagger thresholds): https://www.agskills.dev/scenario-labs/skills/scenario-after-effects-animation?file=references%2Fcritique.md
- Material Design 3 motion tokens (easing + duration): https://github.com/danieldevfull/material-design-3-skill/blob/HEAD/material-design-3/references/motion.md
- Motion easing values + video frame counts: https://skillmd.com/skills/hcvch/motion-easing
