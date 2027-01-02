# 22 · Motion Easing — Curves, Springs, Durations, Frame Counts

> Expanded bulk study, January 2027. This guide owns **how a value travels between two states**: easing mathematics, springs, duration scaling, anticipation/overshoot limits, and code recipes. It does not duplicate the 12 animation principles, kinetic type, or chart motion in [33 — Motion Graphics and Animation](33-motion-graphics-and-animation.md), caption timing in [05 — Captions](05-captions.md), or transition recipes in [03 — Transitions and Effects](03-transitions-and-effects.md).
> **Evidence labels:** `[official]` standards/vendor specification · `[design system]` published product guidance · `[study]` peer-reviewed/measured · `[practitioner]` working craft range, no decisive experiment behind the exact number · `[heuristic]` starting value to test on your own footage · `[unverified]` do not teach as fact.
> **Confidence:** Knows — bézier/spring mathematics and token systems below. Can execute — CSS/GSAP/FFmpeg recipes and After Effects graph values. Tested — template pops/cards landing on spoken words in finished short-form edits; spring values and reduced-motion variants are documented, not yet A/B tested on published edits.

## 0. The one-line rule, and its limits

**Enter = decelerate (ease-out), exit = accelerate (ease-in), move on screen = ease-in-out, loop/mechanical = linear.** `[design system]` Material, Carbon, GSAP and NN/g guidance all converge on this mapping. It is a default, not physics: a thrown object, a whip pan, or a gravity drop accelerates *into* frame, and forcing ease-out on it looks wrong. Decide from the implied force first, the lifecycle second.

Three numbers define any move, and confusing them is the root of most bad motion:

1. **Duration** — total time, in milliseconds. Milliseconds are portable; frames are not (300 ms = 9 frames at 30 fps, 7.2 at 24, 18 at 60).
2. **Curve** — how progress is distributed inside that duration.
3. **Distance/amplitude** — how far it travels. The same curve+duration over 20 px and 800 px are different motions; peak velocity scales with distance ÷ duration.

## 1. Terminology, precisely

- **Progress `p`:** elapsed fraction of duration, 0→1. **Eased progress `e(p)`:** fraction of the value change completed. Animation is `value = start + (end − start) × e(p)`.
- **Timing vs spacing** `[official — animation canon]`: timing = how many frames; spacing = distance per frame. Spacing creates acceleration; easing is a spacing control.
- **Ease-out / decelerate:** fast start, slow arrival. **Ease-in / accelerate:** slow start, fast departure. **Ease-in-out:** slow–fast–slow. Naming trap: After Effects "Easy Ease In" means speed eases *coming into* a keyframe (deceleration at the end), the opposite intuition from CSS `ease-in`. Always state which end is slow.
- **Overshoot:** `e(p) > 1` before settling to 1. **Anticipation (wind-up):** `e(p) < 0`, a move opposite the main direction first. **Settle:** the final small correction after overshoot. Overshoot without settle reads as an error.
- **Influence (After Effects):** how far a keyframe's speed handle reaches toward its neighbour, as % of the interval. **Velocity/speed:** the handle's height. Influence shapes *when* speed changes; velocity sets *how much*.
- **Motion token:** a named duration+curve pair (`enter = 300 ms, emphasized-decelerate`) reused across a whole video so motion has one identity instead of 14 one-off values. `[design system]`
- **Stagger:** start-time offset across a group. **Follow-through:** secondary properties stopping after the primary. **Hold:** deliberate stillness; reading happens in holds.

## 2. Cubic-bézier mathematics `[official]`

CSS `cubic-bezier(x1, y1, x2, y2)` is a cubic Bézier from fixed P0=(0,0) to P3=(1,1) through control points P1=(x1,y1), P2=(x2,y2). The x-axis is time, y-axis is progress. Rules that matter:

- **`x1, x2` must lie in [0,1]** or the declaration is invalid and silently dropped (CSS Easing spec). This guarantees time never doubles back, so every moment maps to exactly one progress value.
- **`y1, y2` are unrestricted.** `y > 1` creates overshoot, `y < 0` creates anticipation. This is the *only* way a single bézier overshoots.
- **Control points are magnets, not waypoints.** `cubic-bezier(0.16, 1, 0.3, 1)` does not pass through (0.16, 1); at 20% of duration it has completed ≈75% of progress (computed below), not 100%.
- **Slope = velocity.** Steep = fast, flat = slow. Initial slope is `y1/x1` (infinite if x1=0 and y1>0 — an instant launch); final slope is `(1−y2)/(1−x2)`.
- Evaluating a bézier means solving the cubic for the parameter at a given x (Newton iteration + bisection fallback, as browsers do). In code, use a library (`gsap.parseEase`, CSS itself) rather than approximating by hand.

Keyword equivalents `[official]`: `ease` = (0.25, 0.1, 0.25, 1) · `ease-in` = (0.42, 0, 1, 1) · `ease-out` = (0, 0, 0.58, 1) · `ease-in-out` = (0.42, 0, 0.58, 1) · `linear` = (0, 0, 1, 1). The keywords are weak curves; `ease` in particular starts slow, which is wrong for entrances. Name explicit curves in production work.

### Computed progress checkpoints (verify, don't vibe)

Progress completed at 10% / 20% / 50% / 80% of duration, solved numerically from the bézier definition:

| Curve | 10% | 20% | 50% | 80% | Reading |
|---|---:|---:|---:|---:|---|
| Expo-out (0.16, 1, 0.3, 1) | 0.49 | 0.75 | 0.97 | 1.00 | Half the move in the first tenth; long invisible tail |
| Quart-out (0.25, 1, 0.5, 1) | 0.35 | 0.60 | 0.93 | 1.00 | Snappy default entrance |
| M3 emphasized-decelerate (0.05, 0.7, 0.1, 1) | 0.62 | 0.78 | 0.95 | 0.99 | Fastest launch of the set |
| M3 standard (0.2, 0, 0, 1) | 0.16 | 0.50 | 0.88 | 0.99 | Slow start — for on-screen moves, not entrances |
| Back-out (0.34, 1.56, 0.64, 1) | 0.40 | 0.70 | 1.09 | 1.04 | Peaks ≈1.10 (10% overshoot), then settles |
| Exit (0.5, 0, 0.75, 0) | 0.00 | 0.00 | 0.07 | 0.40 | Extreme: 60% of travel in the last fifth — whip exits only |
| In-out (0.83, 0, 0.17, 1) | 0.01 | 0.03 | 0.50 | 0.97 | Near-hold at both ends, explosive middle |

Correction to the earlier version of this guide: expo-out completes ≈75% (not ~80%) in the first 20% of time, and GSAP `power3` is **quartic** (`t⁴`), not cubic — power1=quad `t²`, power2=cubic `t³`, power3=quart `t⁴`, power4=quint `t⁵`. `[official — GSAP/Penner naming]`

## 3. The curve library that covers ~90% of reel motion

| Job | cubic-bezier | Formula / GSAP | Feel and limits |
|---|---|---|---|
| Hero entrance / headline pop | `0.16, 1, 0.3, 1` | expo.out ≈ `1 − 2^(−10p)` | Long soft settle; tail is near-invisible, so shorten duration vs quart |
| Standard entrance (card, caption block) | `0.25, 1, 0.5, 1` | power3.out (quart) | Safe default; readable arrival |
| Gentle entrance (calm/premium) | `0.22, 1, 0.36, 1` | power2.out-ish (cubic) | Less snap, more glide |
| Playful pop with overshoot | `0.34, 1.56, 0.64, 1` | back.out(1.7) | ≈10% overshoot; see §6 limits |
| Exit / element leaves | `0.5, 0, 0.75, 0` | power3.in | Very back-loaded; for softer exits use (0.3, 0, 1, 1) |
| Camera move / slide / Ken Burns | `0.83, 0, 0.17, 1` | power4.inOut | Punchy both ends; too aggressive for slow drifts — use sine.inOut |
| Whip transition | `0.87, 0, 0.13, 1` | expo.inOut | Tight anticipation, explosive centre, rapid lock-in |
| Ambient drift / breathing loop | `0.37, 0, 0.63, 1` | sine.inOut | Gentlest curve; loops without a visible seam in velocity |
| Progress bar / rotation / ticker | `0, 0, 1, 1` | linear / none | Constant velocity is the *correct* signal here |

Material 3 tokens `[design system]`: standard (0.2, 0, 0, 1) for on-screen change, standard-decelerate (0, 0, 0, 1) enter, standard-accelerate (0.3, 0, 1, 1) exit, emphasized-decelerate (0.05, 0.7, 0.1, 1) enter, emphasized-accelerate (0.3, 0, 0.8, 0.15) exit. Two traps: (1) the true M3 "emphasized" curve is a two-part path no single bézier can express — (0.2, 0, 0, 1) is only its web-token approximation; (2) the famous (0.4, 0, 0.2, 1) is the *legacy* Material curve, superseded in M3. Carbon (IBM) splits curves by intent instead: productive standard (0.2, 0, 0.38, 0.9) vs expressive standard (0.4, 0.14, 0.3, 1) `[design system]` — a useful model for reels: productive = captions/UI, expressive = hero moments only.

## 4. Duration: by size, distance and frequency — not taste

Evidence anchors: NN/g puts most interface animation at **100–500 ms**, ~100 ms for simple feedback, 200–300 ms for substantial changes, ~400 ms only for large travel, and warns 500 ms already feels sluggish `[design system/research synthesis]`. Material 3 duration tokens run 50–1000 ms in steps (short 50–200, medium 250–400, long 450–600, extra-long 700–1000) `[design system]`. Carbon scales duration non-linearly with distance/size for perceived consistency, with static tokens 70/110/150/240/400/700 ms `[design system]`. Video entrances may run longer than UI because the viewer is watching, not waiting to act — but the ordering (small=fast, large=slow, exit<entrance) transfers.

| Element (vertical video, 30 fps) | Duration | Frames | Notes |
|---|---:|---:|---|
| Word pop / caption keyword | 100–200 ms | 3–6 | Full size **on** the spoken word; start ~100–250 ms early (see [05](05-captions.md)) |
| Icon / checkmark stamp / small UI | 150–250 ms | 5–8 | Below ~80–100 ms reads as a cut, not motion `[practitioner]` |
| Card / list item entrance | 300–500 ms | 9–15 | 15–24 frames is the ceiling for element entrances `[practitioner]` |
| Headline / hero reveal | 500–800 ms | 15–24 | Only if nothing must be read during the move |
| Scene transition | 250–450 ms | 8–14 | Whip/match moves at the short end |
| Camera push-in / pan | 1–2 s | 30–60 | Ease both ends unless it must match adjacent motion |
| Settled hold for readable text | ≥1.5 s still | ≥45 | Social card text 2 s+; entrance time does not count as reading time |

Scaling rules:
- **Exits take 60–75% of entrance time** `[practitioner, consistent with NN/g and Material examples]`. The viewer needs to register arrival; departure only needs to not block the next beat.
- **Double the distance ≈ 1.3–1.4× the duration, not 2×.** A square-root law (√2 ≈ 1.41) keeps peak velocity rising modestly; Carbon's non-linear scale embodies the same idea `[design system]`. Doubling duration for double distance makes the bigger move feel *slower*.
- **Frequency governs intensity:** a move seen every 2 seconds (caption pops) must be shorter/subtler than a once-per-video hero reveal. Repetition turns expression into friction.
- **Heavier/bigger = longer, same curve.** A full-screen card at 150 ms feels violent; a 24 px icon at 600 ms feels broken.

Frame-count feel at 30 fps `[practitioner]`: 2–4 frames snappy/instant · 6–8 quick/energetic · 12–15 normal · 20–30 slow/heavy · 40+ dramatic/weighted. Convert from milliseconds when frame rate changes; never copy frame counts between 24/30/60 fps timelines.

## 5. Springs: when a curve is the wrong tool

A spring simulates a mass pulled to a target: `acceleration = (−k·(x − target) − c·v) / m`, with stiffness `k`, damping `c`, mass `m` `[official — damped harmonic oscillator]`. Two derived quantities predict everything:

- **Damping ratio `ζ = c / (2√(k·m))`.** ζ<1 underdamped (overshoots, oscillates), ζ=1 critically damped (fastest arrival, no overshoot), ζ>1 overdamped (creeps). Only `k/m` and `c/m` matter, so mass is usually fixed at 1.
- **Natural frequency `ω = √(k/m)`.** Stiffness sets speed, not bounciness: quadruple `k` at fixed ζ and every time halves while overshoot is unchanged.

First-peak overshoot depends **only** on ζ: `overshoot = exp(−πζ/√(1−ζ²))`.

| ζ | 0.9 | 0.8 | 0.7 | 0.6 | 0.5 | 0.4 | 0.3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overshoot | 0.2% | 1.5% | 4.6% | 9.5% | 16% | 25% | 37% |
| Character | UI-safe | subtle life | playful | bouncy | cartoon | jelly risk | never for text |

Design-system anchors: Apple parameterises springs as **damping ratio + response** (seconds to approach target), defaulting to ζ=1.0, using ζ≈0.8 only when a gesture carried momentum; shipped examples include move ζ=1.0/response 0.4 s, rotation 0.8/0.4, sheet 0.8/0.3 `[design system — WWDC fluid-interface guidance]`. Material 3 Expressive (2025) moved component motion to springs: expressive fast spatial ζ=0.6, k=800 (≈9.5% overshoot, settles ~380 ms); effects springs stay ζ=1.0 because **opacity and colour must never overshoot** `[design system]`. That last rule generalises: overshoot spatial properties (position, scale, rotation) only; overshooting opacity is clipped at 100% and overshooting colour shifts hue.

Springs vs curves — decision: use a **curve** when duration must land on a beat/word or match a fixed slot (most edited video); use a **spring** when motion must inherit velocity, be interruptible, or settle organically (gesture-driven UI, physics props, logo physics). A spring has no fixed duration — budget by settle time (≈4/(ζ·ω) to ~2% `[heuristic]`), and never place a spring where the next cut assumes it has finished.

## 6. Anticipation and overshoot limits

- **Overshoot dial** `[practitioner, consistent with §5 table]`: premium/rigid 0% · corporate 0–3% (ζ≈0.8–1.0) · product/UI 3–10% · playful 10–20% · energetic 15–30% maximum. One clear pass beyond target + one return; 4+ target crossings = jelly. Back-ease parameter `s` maps to peak: s=1.2→≈5%, s=1.70158 (Penner default)→10%, s=2.5→≈19%, s=4→≈38% (computed).
- **Anticipation** `[practitioner]`: 10–20% of main travel in the opposite direction, 100–200 ms before the action, roughly 1:3 anticipation-to-action frames. UI dip before launch: 3–8% scale. Interactive elements: none or <50 ms, or it reads as input lag. In edited video anticipation is a storytelling cue and can afford the full 100–200 ms — but it must be *visible* (≥3 frames at 30 fps) or it is just a late start.
- **Stagger** `[practitioner]`: children 2–3 frames apart at 30 fps (words 2–3, list items 3–5, letters 1–2), up to 4 for large/few items; 0 = lockstep (template tell), >8 = slow trickle. Total stagger sequence should stay under ~500 ms or the last item arrives after attention has moved on.
- **Follow-through:** secondary property (rotation, shadow, scale) settles 3–6 frames after the primary; children trail 50–150 ms and stop 100–200 ms later `[practitioner]`. Everything stopping on one frame is the clearest stiffness tell.
- **Peak placement:** entrance peak speed in the first ~30% of the move; within 1% of final value by 60–85% of frames `[practitioner]`. A centred bell speed graph is the default-ease tell.

## 7. After Effects graph-editor numbers

- F9 Easy Ease sets speed 0 with **33.33% influence on either side** `[official — Adobe]`. Symmetric = amateur default; use as a starting point only, and keep Easy-Ease-only keys under ~60% of all keys `[practitioner]`.
- Snappy entrance: outgoing influence **15–25%** (quick launch), incoming influence **80–90%** (long settle); studios commonly use 75–92% on the deceleration side `[practitioner]`. Carbon publishes its standard curves as AE values too: productive outgoing 20%/incoming 62%, expressive 40%/70% `[design system]` — a sanity anchor between F9 and the snappy extreme.
- Smooth symmetric float (background drift): both sides 50–65%. Exit: anticipation 3–6 frames (small reverse move), then accelerate so the element is still fast on its last visible frame; an exit easing to a stop off-screen wastes frames.
- Speed graph for an entrance: one tall spike near the first key falling to 0 at rest — not a centred hill. Motion blur on moving layers: shutter angle 180°, phase −90° `[practitioner]`.
- Naming check before delivery: "Easy Ease In" (Shift+F9) eases *into* the key; "Easy Ease Out" (Ctrl/Cmd+Shift+F9) eases *out of* it. Reversing them is a silent, common error.

## 8. Recipes: CSS, GSAP, code, FFmpeg

CSS tokens (one motion language per video/site) plus the reduced-motion variant from §9:

```css
:root{
  --ease-enter:cubic-bezier(0.25,1,0.5,1);
  --ease-hero:cubic-bezier(0.16,1,0.3,1);
  --ease-exit:cubic-bezier(0.3,0,1,1);
  --ease-pop:cubic-bezier(0.34,1.56,0.64,1);
  --dur-enter:300ms; --dur-exit:200ms; --dur-hero:600ms;
}
.card{transition:transform var(--dur-enter) var(--ease-enter),opacity 200ms linear}
@media (prefers-reduced-motion:reduce){
  .card{transition:opacity 120ms linear} /* replace travel with fade, keep meaning */
}
```

GSAP equivalents: `power3.out` entrance 0.3 s, `power2.in` exit 0.2 s, `back.out(1.7)` pop, `expo.inOut` whip, `sine.inOut` drift, `none` linear. GSAP default ease is `power1.out` — always set ease explicitly. Elastic `elastic.out(1, 0.3)` (amplitude, period) is a spring imitation; prefer a real spring (§5) when velocity matters.

Easing functions in plain code (p in [0,1]); note expo needs the p=0 guard or it starts at 2⁻¹⁰≈0.001:

```js
const easeOutExpo = p => p===1 ? 1 : 1 - Math.pow(2,-10*p);
const easeOutQuart = p => 1 - Math.pow(1-p,4);
const easeInOutCubic = p => p<.5 ? 4*p*p*p : 1 - Math.pow(-2*p+2,3)/2;
const easeOutBack = (p,s=1.70158) => 1 + (s+1)*Math.pow(p-1,3) + s*Math.pow(p-1,2);
const lerp = (a,b,e) => a + (b-a)*e; // e may exceed 1 for back/spring: do not clamp
```

Spring integrator (semi-implicit Euler, fixed substeps — explicit Euler gains energy and stiff springs explode; 120 Hz substeps are a safe floor `[practitioner]`):

```js
function springStep(s, target, k, zeta, dt){ // s={x,v}, mass=1
  const c = 2*zeta*Math.sqrt(k);
  s.v += (-k*(s.x-target) - c*s.v) * dt;  // velocity first
  s.x += s.v * dt;                        // then position (semi-implicit)
  return Math.abs(s.x-target)<0.001 && Math.abs(s.v)<0.001; // settled?
}
```

FFmpeg: drive position/scale from eased progress, never raw frame fraction. Overlay slide-in (starts 0.50 s, 300 ms quart-out, travels 240 px up into place; `st/ld` store progress, `clip` clamps it):

```bash
ffmpeg -i bg.mp4 -i card.png -filter_complex \
"[0][1]overlay=x=(W-w)/2:y='H-h-160+240*(1-pow(1-clip((t-0.5)/0.3,0,1),4))':eval=frame" \
-c:a copy out.mp4
```

Eased zoom (replace linear `zoompan` ramps; upscale first to avoid zoompan jitter, cap `z` growth with the eased term `1-2^(-10p)`):

```bash
ffmpeg -i in.jpg -vf "scale=2160:3840,zoompan=z='1+0.12*(1-pow(2,-10*on/45))':d=45:s=1080x1920:fps=30" -t 1.5 out.mp4
```

Pop scale recipe `[practitioner]`: 0.80 → 1.05 overshoot (~4 frames, ease-out) → 1.00 settle (~4 frames); total ≤180 ms for a keyword pop so full size lands on the spoken word. Punch-in zoom: 8–12% over 4 frames, release eased over 3 frames with ease-in so it accelerates away (see [03](03-transitions-and-effects.md)).

## 9. Reduced motion and vestibular safety `[official]`

WCAG 2.3.3 (Level AAA): motion animation triggered by interaction can be disabled unless essential. WCAG 2.2.2 (Level A): auto-moving content lasting >5 s alongside other content needs pause/stop/hide. Vestibular reactions to large-area motion, parallax and scroll-linked zoom include dizziness, nausea and migraine — this is harm, not preference. Rules:

- Honour `prefers-reduced-motion: reduce` in web/interactive work: remove parallax, large zooms/pans and autoplaying background motion; replace explanatory travel with a fade or instant change; keep small informational motion (progress, focus). Reduced ≠ dead.
- In edited video there is no user toggle, so the burden shifts to restraint: avoid full-frame rotation, sustained parallax drift under text, and repeated whip/zoom cycles; never flash >3 times per second (WCAG 2.3.1, Level A).
- Opacity/colour changes are outside WCAG's "motion animation" definition — fades are the safe substitute, which is why §8's reduced variant keeps a 120 ms fade.

## 10. Decision tables

| Situation | Curve | Duration | Avoid |
|---|---|---|---|
| Caption keyword lands on word | back.out(1.2–1.7) or quart-out | 100–200 ms | Elastic (still moving while read) |
| Card/list entrance | quart-out / M3 emphasized-decelerate | 300–500 ms | Symmetric ease, lockstep stagger |
| Element leaves, next beat waiting | power3.in / M3 standard-accelerate | 60–75% of entrance | Easing to a stop off-screen |
| On-screen reposition (chart, layout) | M3 standard (0.2,0,0,1) | 250–400 ms | Overshoot (implies wrong value) |
| Camera push-in over a hold | sine.inOut or power4.inOut | 1–2 s | Linear (mechanical), expo tail hunting |
| Whip / match transition | expo.inOut | 250–450 ms | Anticipation longer than the move |
| Logo lockup | quart-out, overshoot 0–3% | 500–800 ms | Squash on final lockup (falsifies shape) |
| Gesture/momentum-driven UI | spring ζ=0.8–1.0 | response 0.3–0.4 s | Fixed-duration curve (kills velocity) |
| Data bar / number count | quart-out, no overshoot | 400–700 ms | Back/elastic (overshoot = false data) |
| Loop / ticker / progress | linear | continuous | Any ease (visible pulse each cycle) |

## 11. Common mistakes

1. **Linear entrances** — constant velocity reads mechanical; nothing physical starts/stops instantly.
2. **Symmetric ease everywhere** — F9/`ease-in-out` on entrances delays arrival and centres peak speed; the amateur tell.
3. **Duration copied in frames across frame rates**, or curve copied without distance (same 300 ms for 20 px and 800 px).
4. **Overshoot on opacity/colour/data** — clipped, hue-shifted, or false values (§5, §10).
5. **Elastic/bounce as default personality** — 4+ crossings, text unreadable while moving; reserve for one hero beat.
6. **Exit as long as entrance**, or easing out off-screen; the next beat waits for nothing.
7. **Lockstep stagger (0 frames) or trickle (>8)**; everything stopping on one frame.
8. **Reading time counted from move start** — hold begins only when fully settled (§4).
9. **Quoting guru numbers as laws** — "always 300 ms", "expo is premium", "springs are always better". Every number here is a token/heuristic to test against the actual footage, distance and beat.
10. **Ignoring reduced motion** in interactive deliverables, or sustained full-frame motion under text in video (§9).

## 12. Advanced techniques

- **Velocity continuity across cuts:** match outgoing velocity of shot A to incoming velocity of shot B (match on action); a curve that ends at speed 0 cannot match a moving cut — end the ease early or use a spring carrying velocity.
- **ExpoScale compensation:** linear scale change appears to accelerate as the element grows; for deep zooms (0.1→10×) ease in log-space (`scale = exp(lerp(ln a, ln b, e))`) so perceived speed is constant `[practitioner — GSAP ExpoScaleEase]`.
- **Asymmetric in/out pairs:** enter quart-out 300 ms, exit power3.in 200 ms, with a 3–6 frame anticipation dip before exit — the pair, not either curve alone, creates the house style.
- **Sampled springs in CSS:** where no JS spring exists, sample the spring solution into a CSS `linear()` easing (values may exceed 1); Material's web implementation does exactly this `[design system]`.
- **Choreography budget:** one focal move per beat; support elements at 40–60% opacity/amplitude, hero arriving 100–200 ms after support so the eye lands last on what matters (staging detail in [33](33-motion-graphics-and-animation.md)).
- **Measure your own curves:** extract element position per frame from a reference (tracking or manual keyframe readout), normalise to p vs e(p), and fit/compare against the table in §2 instead of guessing "it feels like expo".

## 13. Self-check before delivery

1. Every entrance decelerates, every exit accelerates — or the implied force justifies the exception?
2. Any linear move that is not a loop/mechanical/data?
3. Durations set in ms, scaled by distance/size, exits 60–75% of entrances?
4. Overshoot within the §6 dial, one crossing, spatial properties only?
5. Stagger 2–3 frames, follow-through 3–6 frames, nothing stopping in lockstep?
6. Settled hold ≥1.5 s before the next beat for anything read?
7. Reduced-motion variant present (interactive) / restraint checked (video)?
8. Watched muted, phone-size, as a scrolling viewer — does arrival land on the beat/word?

## References (accessed January 2027)

- W3C, WCAG 2.2 Understanding 2.3.3 Animation from Interactions: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
- Material Design 3 motion tokens (easing/duration; Expressive springs): https://github.com/danieldevfull/material-design-3-skill/blob/HEAD/material-design-3/references/motion.md and https://github.com/pipster439/md3e-frontend/blob/HEAD/references/motion.md
- IBM Carbon motion (productive/expressive, non-linear duration): https://v10.carbondesignsystem.com/guidelines/motion/overview/
- Adobe, After Effects speed graph / Easy Ease 33.33% influence: https://helpx-origin-uw2.aws116.adobeitc.com/ca/after-effects/using/speed.html
- Apple fluid-interface spring parameters (damping/response), summarised from WWDC guidance: https://skillmd.com/skills/jodybrewster/apple-design `[secondary summary — verify against Apple HIG before quoting as Apple specification]`
- NN/g animation duration guidance (100–500 ms), summarised with Material comparison: https://www.belownil.com/en/blog/motion-with-purpose-easing-and-duration `[secondary summary]`
- Spring mathematics (damping ratio, overshoot formula): https://damped.dagadev.net/guides/springs-explained/ and https://www.hectal.in/animation/topic/phase-9/spring-model
- Cubic-bézier mechanics and keyword equivalents: https://taqib.dev/blog/transition-timing-functions
- Penner easing formulas (back s=1.70158, expo, elastic): https://patio.garden-eight.com/en/notes/easing-functions-and-progress/
- GSAP easing families/parameters: https://www.cosmiclearn.com/gsap/easing.php `[secondary — GSAP official docs are the authority]`
- Prior version sources (graph-editor influence ranges, critique thresholds): https://www.agskills.dev/iart-ai/motion-design-skills/animation-principles?file=references%2Feasing-curves.md `[practitioner]`
