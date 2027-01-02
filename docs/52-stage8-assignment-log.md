# Stage 8 Assignment Log — Scored Practical Work (Synthetic Media)

**Date:** January 2027 · **Scope:** curriculum Part 14 / Stage 8, assignments from [50](50-reference-analysis-evaluation-consolidation.md) §7.
**Evidence labels:** `[MEASURED]` number from a tool on the produced file · `[HEURISTIC]` training threshold · `[UNVERIFIED]` not proven here.
**Confidence:** Knows — assignment specs and rubric. Can execute — the six drills below, on synthetic media. Tested — **only** the measured mechanics; no viewer, no real subject, no independent rater yet, so no assignment below counts as passed at publishable standard.

> Theory consolidation finished with no guide under ~129 lines. This log starts the other half: produce, measure, score honestly, name the defect, set the next drill. Synthetic media is used deliberately — it isolates one variable (ratio, cut time, seam, grade, beat grid) with zero rights/consent risk, at the cost of proving nothing about performance, story, or taste. Scores are capped accordingly: a perfect synthetic drill cannot exceed the low 70s on the 100-point rubric because concept/story/originality categories have almost nothing to judge.

---

## Method common to all drills

1. State the pass standard **before** producing (from guide 50 §7).
2. Produce with FFmpeg `lavfi` / Python PIL, 540×960, 30 fps unless stated.
3. Measure on the **final file**, never on the timeline intention: scene scores, frame differences, pixel statistics, loudnorm JSON.
4. Score by category, list defects with severity (S0–S4, guide 50 §8), and write the next drill that attacks the weakest category.
5. Record failures as results. Two of six drills failed their first measurement; both failures taught more than the passes.

Reproduction: every number below comes from a short script (FFmpeg lavfi sources + NumPy/PIL statistics). No external footage, music, fonts, or likenesses were used.

---

## A1 — Three-point lighting ratios (simulation)

**Spec:** key/fill/rim separated; diagram matches image; rim separates without blown halo.
**Setup:** shaded disc (Lambertian sphere model), key from upper-left, fill from right, rim as edge term. Three ratio settings: flat 1:1, modelled 4:1, low-key 8:1 (nominal light power ratios).

| Setting | Key-side mean | Fill-side mean | Measured ratio | Rim column max |
|---|---:|---:|---:|---:|
| Flat 1:1 | 62.0 | 66.7 | 0.93:1 | 73.3 |
| Modelled 4:1 | 99.2 | 33.8 | 2.93:1 | 42.3 |
| Low-key 8:1 | 110.5 | 24.3 | 4.55:1 | 38.0 |

`[MEASURED]` Luminance means over fixed side regions of the rendered stills.

**Lessons**
- Nominal power ratio ≠ measured image ratio: 4:1 power measured 2.93:1, 8:1 measured 4.55:1. Geometry (cosine falloff, region choice, fill also lighting the key side) compresses the ratio. This is why guide [27](27-lighting-science.md) defines ratio on the **subject** as (key+fill)/fill, measured, not on lamp settings.
- Flat 1:1 measured 0.93:1 — even "equal" lights do not produce equal sides when directions differ. Modelling comes from direction first, ratio second.
- Rim term as modelled here was too weak to read as separation (rim max below key-side mean in modelled/low-key). A real rim must exceed the background locally, not merely exist.

**Score: 58/100** (lighting/colour 6/10, technical 7/10; concept/story/originality near-zero on a synthetic disc; S2 defect: rim does not separate). **Not passed** — simulation only.
**Next drill:** same ratios on a real face or object with a phone torch + window, catchlights recorded, measured with a grey card in frame.

## A2 — Five-shot sequence (cut mechanics)

**Spec:** exactly 5 shots, hard cuts, 8–15 s, screen direction held, action continuity ~2–4 frames.
**Setup:** five 2.0 s lavfi colour/shape segments concatenated, total 10.0 s, ASL 2.0 s.

`[MEASURED]` Scene detection on the final file: cuts at exactly 2.000 / 4.000 / 6.000 / 8.000 s. Scene scores 0.267 / 0.228 / 0.223 / 0.157.

**Failure first, then lesson:** the first detection pass used threshold 0.4 and found **zero cuts** in a file with four obvious ones. Flat-colour synthetic shots produce low scene scores; the common 0.4 default (guide [10](10-highlight-extraction.md)) is tuned for photographic footage. Threshold is a property of the footage, not a constant — verify detector output against known cuts before trusting a shot log (guide 50 §4 counting rules).

**Score: 62/100** (edit rhythm/continuity mechanics 12/15; story 3/15 — coloured boxes retell nothing; S2: no viewer retell test possible). Mechanics passed, assignment **not passed**.
**Next drill:** five real shots of one action (make tea, tie shoe), no captions, one first-time viewer retells in one sentence.

## A3 — Infinite zoom loop seam

**Spec:** ≥4 nested frames, 6–12 s, continuous speed, invisible/intentional loop.
**Setup:** six nested rectangles, exponential scale `2^(t)` (one octave/second, 3 octaves over 90 frames), alternating accent colours.

`[MEASURED]` Mean absolute frame-to-frame difference 7.29; max in-sequence 13.01; **loop seam (last→first) 13.06, i.e. 1.79× the mean step.**

**Lessons**
- Exponential scale gives constant *perceived* zoom speed; linear scale would feel like acceleration then stall. One octave/second is fast — at 30 fps each frame scales by 2.34%, already visibly steppy on hard edges; photographic texture hides this, vector edges expose it.
- The seam failed because 3 octaves ≠ an integer number of pattern periods for the colour alternation: the pattern period is 2 octaves (colour repeats every two nestings), so a seamless loop needs total zoom = multiple of 2 octaves, or identical adjacent frames. Loop maths: `total octaves mod pattern period = 0`, checked before rendering, not after.
- Frame-difference seam ratio (seam ÷ mean step) is a usable objective loop metric `[HEURISTIC]`: ≤1.2× reads continuous, ≥1.5× reads as a jump.

**Score: 55/100** (technical 5/10, S2: visible seam). **Not passed** — consistent with the earlier vintage-zoom failure being unproven (guide 50 / gap assessment).
**Next drill:** 4-octave version with 2-octave colour period, seam ratio measured ≤1.2×, then photographic nested frames.

## A5 — Match-cut geometry

**Spec:** ≥5 match cuts, matched element similar position/scale/direction, ≥2 advancing meaning.
**Setup:** six stills, identical white disc (r=70 px) at centre (270, 480) over six different backgrounds = five shape/colour match cuts.

`[MEASURED]` Disc centroid (270.0, 480.0) in all six frames; maximum deviation 0.5 px (rasterisation).

**Lessons**
- Geometry can be made exact in graphics; in photographic footage the same discipline is: lock subject position % and scale % in the shot spec **before** shooting (guide [07](07-cinematic-shots.md)), then verify centroid/scale on frames either side of the cut. A ±2% position / ±5% scale tolerance is a workable starting gate `[HEURISTIC]`.
- Perfect geometry with zero meaning change is a graphic transition, not yet a match cut in the storytelling sense. The spec's "≥2 advance meaning" clause is the real test and is untestable synthetically.

**Score: 60/100** (technical 9/10, story 2/15). Mechanics passed, assignment **not passed**.
**Next drill:** five photographic matches (shape, movement, colour, graphic, meaning), viewer names the match in ≥4 of 5.

## A6 — Film grade ×3 (neutral / warm / cold)

**Spec:** same edit, three looks differing in palette+contrast+saturation, continuity within each, stills prove it.
**Setup:** `testsrc2` clip, three FFmpeg `eq` + `colorbalance` chains, frame 45 sampled.

| Version | Mean R,G,B | Std dev | Saturation proxy (mean max−min) |
|---|---|---:|---:|
| Neutral | 124.3, 129.2, 126.3 | 124.2 | 245.8 |
| Warm | 124.5, 129.2, 126.1 | 123.8 | 245.3 |
| Cold | 121.3, 127.0, 123.3 | 98.1 | 176.5 |

`[MEASURED]` on extracted stills.

**Failure, honestly:** the warm grade barely moved the numbers (Δmean ≤0.2). `colorbalance` shadow/midtone shifts on a fully saturated test pattern have almost no headroom — channels are already at 0/255, so warm/cold shifts clip instead of tinting. The cold version moved mainly through saturation 0.72 (proxy 245.8→176.5, −28%) and contrast. Lesson: grade strength must be judged on skin, greys, and midtones (guide [40](40-colour-grading-workflow.md)), and a test pattern is the worst possible proof subject; also, mean-RGB is a weak grade metric — use a grey ramp + skin patch and report per-patch deltas.

**Score: 52/100** (lighting/colour 4/10; S2: warm look not achieved). **Not passed.**
**Next drill:** same three chains on a real clip with a grey card/skin, scope-verified (waveform/vectorscope), per-patch delta table.

## A9 — Music montage beat grid + loudness

**Spec:** ≥12 shots, BPM/bars mapped first, not every cut on the same beat value, ≥2 deliberate holds, on-beat sync ~1–2 frames, clean music edit.
**Setup:** 120 BPM grid (beat = 0.500 s), 14 shots, durations mostly 0.5 s with three 1.0 s holds, total 8.5 s (shortened drill; full spec is 20–30 s). Click track at 880 Hz gated to 50 ms per beat.

`[MEASURED]` Cuts at 0.5/1.0/2.0/2.5/3.0/3.5/4.5/5.0/5.5/6.0/6.5/7.0/7.5 s; maximum deviation from the beat grid **0.000 s**; 3 holds. `[MEASURED]` Single-pass `loudnorm I=-14` on the sparse click track measured output −23.73 LUFS integrated — **9.7 LU below target**.

**Lessons**
- Cut placement by construction is exact; the craft question the spec actually asks (section energy changing via length/scale/movement/colour) remains untested with colour cards.
- Loudnorm failure is the valuable result: sparse transient material (50 ms clicks, 90% near-silence) defeats single-pass dynamic normalisation and BS.1770 gating — integrated loudness of mostly-silence is not a meaningful master target. This is the same reason guide [19](19-audio-and-platforms.md)/[34](34-sound-editing.md) insist on two-pass measured loudnorm on real programme material, and why a loudness number without programme context is guru bait.
- Holds: three 2-beat holds in 14 shots already changes the rhythm audibly against pure beat-cutting; phrase-level mapping (bars, guide [01](01-beat-sync-and-pacing.md)) matters more than per-beat accuracy beyond ~1 frame.

**Score: 64/100** (edit rhythm 12/15, sound 4/10 for the loudness miss; S2: loudness off-target, duration under spec). Mechanics partly passed, assignment **not passed**.
**Next drill:** 24 s montage on a licensed/original track, two-pass loudnorm verified −14 ±0.5 LUFS / ≤−1 dBTP on the final file.

---

## What this batch proves, and what it does not

**Now tested (mechanics):** ratio compression from power to image; scene-detector threshold dependence on footage type; exponential zoom + loop-seam metric; match-cut centroid verification; grade headroom/clipping on saturated sources; beat-grid construction; loudnorm failure on sparse material.
**Still untested:** every assignment at full spec with a real subject and an independent viewer/rater; assignments 4 (luxury ad), 7 (documentary), 8 (consistent AI character ×5), 10 (emotional short) not attempted — they cannot be done honestly with synthetic media alone (consent, character identity, emotion, product).
**Hierarchy effect:** none yet. Guide 50 §10 gates require assignment scores ≥65–75 with logs and muted-comprehension/viewer tests; synthetic scores in the 50s–60s with S2 defects keep every part at its previous evidence state. That is the system working, not failing.

## Scoring discipline notes

- Category-first scoring stopped the exact-geometry drill (A5) and exact-beat drill (A9) from inflating into "strong" totals; story/originality categories held them near 60.
- Defect caps mattered twice: A3 seam and A6 warm-grade miss are S2 (cap 74) even before category maths.
- Self-scored immediately, so bias controls (≥24 h delay, blind shuffle, independent rater — guide 50 §9) are **not** satisfied; treat totals as provisional ±10.

## Next batch (in order)

1. A2/A5/A9 photographic versions with viewer tests (retell, name-the-match, section-energy judgement).
2. A6 scope-verified grade + shot match on real footage.
3. A1 three-point portrait, real subject, diagram + catchlights.
4. A3 photographic nested zoom, seam ratio ≤1.2×.
5. A4 luxury object, A7 documentary, A10 emotional short — need real-world production time.
6. A8 consistent character ×5 — needs generation budget/credits; log cost per accepted image (guide [06](06-ai-video-generation.md)).

## References

Assignment specs and rubric: [50](50-reference-analysis-evaluation-consolidation.md). Lighting ratio definition: [27](27-lighting-science.md). Scene detection: [10](10-highlight-extraction.md). Grading workflow: [40](40-colour-grading-workflow.md). Loudness: [19](19-audio-and-platforms.md), [34](34-sound-editing.md). Beat/phrase maths: [01](01-beat-sync-and-pacing.md). All measurements January 2027 on locally produced synthetic files; no external media used.
