# Transitions & Effects

Hard cuts carry no visual tax. Reach for effects only at real scene changes. That was the whole stub rule, and it survives expansion: a transition is
a punctuation mark, not decoration. This guide is the decision layer — which punctuation, how many frames, and when it harms continuity. Cut theory,
Murch's hierarchy and pacing live in [31-editing-theory-and-pacing.md](31-editing-theory-and-pacing.md); exact FFmpeg command anatomy in
[16-ffmpeg-recipes.md](16-ffmpeg-recipes.md); easing curves in [22-motion-easing.md](22-motion-easing.md); scene geography in
[30-directing-and-film-language.md](30-directing-and-film-language.md). Cross-links are deliberate: do not re-derive those here.

Claim labels used throughout: **[official]** = vendor/standards documentation, **[study]** = peer-reviewed or measured data, **[consensus]** =
established craft convention taught across film schools and pro editors, **[guru-rejected]** = a popular claim this playbook does not accept. Anything
without a label is a local working rule, not a fact about viewers.

## 1. Principles

1. **The cut is the default transition.** [consensus] Classical continuity editing is built from hard cuts; dissolves, wipes and fades historically
signalled elapsed time, a new chapter, or a dream/memory register. If a viewer can name your transition, it cost attention — spend that only when the
meaning (time jump, energy spike, reveal) is worth it.
2. **A transition must hide a mismatch or mark a boundary.** [consensus] Legitimate jobs: (a) scene/time change, (b) hiding a jump between takes of
the same framing, (c) carrying motion/energy across a join (whip, zoom), (d) a deliberate punctuation beat (flash, dip). "It looked cool in the
template" is none of these.
3. **Shorter is usually more invisible; longer is more meaningful.** A 2-frame crossfade is a repair; a 24-frame dissolve is a statement about time.
Choose duration by the size of the statement, not by habit.
4. **Motion direction must survive the join.** [consensus] Screen direction (guide 30) applies inside transitions too: a slide/whip that moves left
should land on a shot whose subject also travels or looks left, or the viewer feels a small direction reversal.
5. **Audio decides half the transition.** A J-cut or L-cut (guide 31) often makes a hard picture cut feel smooth with zero visual effect. Pair every
visual blend with an audio decision; never let picture blend while audio hard-cuts by accident.
6. **Effects obey the same budget as transitions.** Glow, chromatic aberration, shake and speed ramps are emphasis. One hero effect per beat; stacking
three reads as a filter demo, not a scene.

[guru-rejected] "Add a transition between every clip so it looks professional / keeps retention up." No measured evidence supports a
transition-per-cut rule; guide 31's pacing data shows cut *placement* and variance matter, and every added blend consumes handle frames and softens
the join. Professional timelines are mostly hard cuts.

## 2. Terminology

| Term | Meaning |
|---|---|
| Hard / straight cut | Instant replacement, 0 transition frames |
| Crossfade / cross-dissolve | Outgoing fades out as incoming fades in, overlapped |
| Dip to black / white | Fade out to a solid colour, then fade in (two halves) |
| Fade in / out | From/to black (or white) at a sequence start/end only |
| Whip / swish pan | Fast pan blur bridging two shots; cut hidden in the blur |
| Zoom transition | Scale up outgoing, scale down incoming; cut at max blur/scale |
| Morph cut / morph dissolve | Optical-flow warp between two similar framings |
| Mask / occlusion wipe | A foreground object or shape edge wipes the frame |
| Flash cut | 1–3 frames of white (or inverted) at a reveal |
| Glitch | RGB split, displacement, pixel sort for a few frames |
| Handle frames | Extra recorded frames beyond the cut point a blend consumes |
| Punch-in | Instant or fast scale-up on the same shot for emphasis |
| Speed ramp | Playback speed eased between values inside one shot |
| Screen blend | Blend mode: result is never darker than either layer (glow) |

## 3. Frame counts: think in seconds, set in frames

One frame = 41.7 ms at 24 fps, 40 ms at 25 fps, 33.3 ms at 30 fps. Durations below preserve the original stub numbers and extend them with guide 31's
table. [consensus] unless noted.

| Type | When | Duration (stub rule) | 24 fps | 25 fps | 30 fps |
|---|---|---|---|---|---|
| Straight cut | Default, 90% of cuts | 0 frames | 0 | 0 | 0 |
| Whip pan | Hook, high energy | 4 frames | ~3 f (0.133 s) | ~3 f | 4 f |
| B-roll crossfade | B-roll in/out only | 2 frames | ~2 f (0.066 s) | ~2 f | 2 f |
| Flash cut | Shock reveal | 1 frame white | 1 f | 1 f | 1 f |
| Morph dissolve | Rare | 8–12 frames | 8–12 f | 8–12 f | 8–12 f |
| Short dissolve | Soft join, same scene | 4–12 f (guide 31) | 4–10 f | 4–10 f | 5–12 f |
| Standard dissolve | Time passes | 12–18 f | 10–15 f | 10–15 f | 12–18 f |
| Film/emotional dissolve | Memory, grief, dream | 24–48 f | 20–40 f | 20–40 f | 24–48 f |
| Dip to black | Chapter / full stop | 12–24 f total | 10–20 f | 10–20 f | 12–24 f |
| Fade open/close | Beginning/end only | 24–72 f | 20–60 f | 20–60 f | 24–72 f |
| Zoom transition | Energy, location hop | 6–12 f total | 5–10 f | 5–10 f | 6–12 f |
| Glitch | Impact, digital break | 3–8 f at 24 | 3–8 f | 3–8 f | 4–10 f |
| Mask/occlusion wipe | Seamless travel | 8–20 f | 7–17 f | 7–17 f | 8–20 f |

Semantics [consensus]: dissolve = time passes; dip = chapter/full stop; fade = beginning/end only. Using a fade mid-scene tells the viewer the video
ended. Morph cut: Adobe documents a 30-frame default transition duration and notes about 10–20 frames typically works well for Morph Cut
**[official]** — the stub's 8–12 f sits at the short, safer end of that range; shorter morphs show fewer warp artefacts.

Handles: most blends centre on the cut and consume half their duration from each side. A 12-frame dissolve needs 6 spare frames after clip A's last
used frame and 6 before clip B's first. Shoot/record 2–3 s handles (guide 31) so the choice stays available in the edit.

## 4. Decision table: when a transition helps vs harms continuity

| Situation | Helps | Harms / use hard cut instead |
|---|---|---|
| New location or time jump | Dissolve, dip, whip | Blend so long it reads as a dream |
| Same framing, take jump (talking head) | Morph 8–12 f, or punch-in cut | Crossfade ghosting two mouths |
| Match on action available | Hard cut mid-movement (guide 30) | Any blend — it blurs the matched motion |
| Eyeline / reaction cut | Hard cut, J/L audio | Dissolve delays the reaction beat |
| High-energy hook, beat drop | Whip 4 f, zoom, flash 1 f | Slow dissolve kills the drop |
| Emotional beat landing | Hold the shot; short dissolve out | Glitch/shake trivialises it |
| B-roll over voice | 2 f crossfade in/out (stub rule) | Long dissolve under speech = mush |
| Two similar wides, geography unclear | Hard cut after establishing wide | Wipe implies travel that did not happen |
| Comedy smash / horror reveal | Hard smash cut or 1 f flash | Dissolve telegraphs the punchline |
| Loop point (end → start) | Match framing; 2–6 f blend if needed | Dip to black breaks the loop illusion |

Continuity test before adding any effect: mute it, watch at phone size, and ask "what mismatch or boundary does this mark?" No answer = delete it and
keep the hard cut.

## 5. Recipes (FFmpeg)

Syntax below was parse-tested on FFmpeg 9.1 with synthetic clips (see Confidence). Full flag anatomy and normalisation rules: guide 16, recipe 8. Both
`xfade` inputs must match resolution, fps, pixel format, SAR and time base **[official]**; normalise first or the filter errors or freezes.

### 5.1 xfade joins (stub values preserved)

```bash
# Whip pan, 4 frames at 30 fps. offset = durationA - transitionDuration
ffmpeg -i a.mp4 -i b.mp4 -filter_complex \
 "[0:v][1:v]xfade=transition=slideleft:duration=0.133:offset=1.867[v];\
  [0:a][1:a]acrossfade=d=0.133[a]" -map "[v]" -map "[a]" out.mp4
# B-roll crossfade:  xfade=transition=fade:duration=0.066
# Morph dissolve:    xfade=transition=dissolve:duration=0.33   (8-12 f, rare)
# Dip to black:      xfade=transition=fadeblack:duration=0.5  (12-24 f total)
# Flash cut:         fade=t=in:st=T:d=0.033:color=white       (1 frame)
```

- `offset` is measured on clip A's timeline **[official]**: `offset = durationA − duration`. Total length shrinks by one transition duration per join;
verify with ffprobe (guide 16).
- `xfade` is video-only **[official]**; pair it with `acrossfade` of the same duration or audio drifts late by exactly the transition length.
- Chaining N clips needs N−1 xfades with cumulative offsets; compute each offset against the growing intermediate, not the original clip.
- A real whip needs motion blur in the source frames. `slideleft` on static shots is a slide, not a whip — shoot the pan, or accept the slide look.

### 5.2 Emphasis zoom (punch-in)

Punch in 8–12% over 4 frames on a stressed keyword, hold 15–20 frames, release in 3 (stub rule; easing in guide 22):

```bash
zoompan=z='if(lte(on,4),1+0.025*on,if(lte(on,24),1.10,1.10-0.033*(on-24)))':d=27:s=1080x1920
```

Warnings: `zoompan`'s `d` is output frames **per input frame** **[official]**, so feed it a still or a trimmed segment, not a whole clip, or duration
multiplies. Pre-scale the source to at least 2× output first or the crop jitters (guide 16, recipe 7). A static alternative for a held punch-in is
`crop=iw/1.10:ih/1.10,scale=1080:1920` (tested); cut to it on the keyword.

### 5.3 Glow / bloom (dreamy reel look)

Split the frame, blur one copy (`gblur` sigma 25–35), screen-blend at 0.15–0.20 opacity (stub rule):

```bash
ffmpeg -i in.mp4 -filter_complex \
 "[0:v]split[a][b];[b]gblur=sigma=30,format=gbrp[blur];\
  [a]format=gbrp[base];[base][blur]blend=all_mode=screen:all_opacity=0.18,\
  format=yuv420p[v]" -map "[v]" out.mp4
```

Screen blend lifts blacks and halates highlights; above ~0.20 opacity faces go waxy and captions lose contrast. Keep captions out of the glow path:
burn text after the effect, not before.

### 5.4 Chromatic aberration

- Subtle cinematic: `rgbashift=rh=3:bv=3:gh=-2`
- Strong glitch: `rgbashift=rh=10:bv=10:gh=-8`

`rgbashift` shifts whole colour planes by whole pixels **[official]**, so values are resolution-relative: 3 px at 1080 wide is subtle, the same 3 px
at 540 wide is twice as strong proportionally. Apply for 3–10 frames at an impact, not as a constant look, unless the whole piece is glitch-styled.

### 5.5 Speed ramps

Slow to half speed on the emotional beat, snap back on the beat. Smooth curves, never abrupt jumps. Never speed up AI-generated footage (stub rules).
Guide 31 adds: S-curve ease, ease zone 6–12 f per change, deceleration longer than acceleration, 1–3 hero ramps per short clip, slowest frame lands on
the beat.

```bash
# Constant half speed (video + audio together), tested:
ffmpeg -i in.mp4 -filter_complex \
 "[0:v]setpts=2*PTS[v];[1:a]atempo=0.5[a]" ...   # 2x duration, 0.5x speed
# Double speed: setpts=0.5*PTS with atempo=2.0
```

For a true ramp, split the shot into segments (normal / slow / normal), retime each, and join — or use an editor's speed curve (section 6).
Frame-invention warning [consensus]: below the clean ratio (timeline fps ÷ capture fps, guide 31) software must invent frames; `minterpolate` (tested
to parse/run) warps on occlusions, hands and text. Shoot ramp material at 60 fps minimum, 120 preferred.

### 5.6 Shake, vignette, grain (small doses)

```bash
# Impact shake: crop window offset by sine, 6-12 frames at the hit
crop=1000:1778:x='40+8*sin(2*PI*t*12)':y='71+6*cos(2*PI*t*15)',scale=1080:1920
# Vignette + grain: vignette=angle=PI/5,noise=alls=6:allf=t
```

Both tested to run. Shake amplitude above ~1% of frame width reads as an earthquake; grain above single digits fights the encoder and inflates bitrate
for no visible gain at phone size (unverified threshold — check your export, do not trust the number blindly).

## 6. Edits-app equivalents (mobile)

[consensus, version-dependent — verify in your build] Meta's Edits app offers a transitions library between clips, keyframed scale/position/ rotation,
clip speed control and beat markers. Map the rules, not the preset names: choose the shortest fade/slide the library allows for repair joins (target
the frame counts in section 3), use keyframed scale for the 8–12% punch-in (4 f in, hold, 3 f out), and use speed control only on real footage. If a
preset's minimum duration exceeds the table value, it is the wrong tool for that join — hard-cut instead. Menu names and counts change between
versions; this guide deliberately does not freeze them.

## 7. Worked examples

**Example A — talking-head repair.** Two takes, same MCU framing, head jumps 20 px at the join. Options ranked: (1) punch-in cut to 110% on a stressed
word — jump becomes intentional; (2) morph dissolve 10 f — hides it if mouth shapes are similar; (3) B-roll insert over the join. A 12 f crossfade is
worst: two semi-transparent mouths. [consensus]

**Example B — location hop on a beat.** Kitchen wide → street wide on the drop. Whip pan 4 f (`slideleft:duration=0.133`) with matching screen
direction, audio hard-cut on the beat (no acrossfade — the drop *is* the join). A dissolve here would spend the drop's energy on softness.

**Example C — emotional exit.** Close-up holds 2 s past the line, then a 24 f dissolve to an empty wide. The long dissolve is the meaning: time
passing, person gone. Shortening it to 6 f would make it a repair, and the feeling would leak out of the scene.

## 8. Common mistakes

- Transition on every cut (see guru-rejected above); template default durations (often 0.5–1 s) left unchanged on repair joins.
- Crossfading talking heads (ghost mouths) instead of morph/punch/B-roll.
- Fade to black mid-scene; dip used as a generic join.
- Whip/zoom direction opposing the next shot's screen direction.
- Forgetting `acrossfade`: audio late by exactly the transition length.
- `offset` set to clip A's full duration: frozen/black tail (guide 16).
- Glow/aberration applied over burned captions; text fringes and halos.
- Speed-ramping AI footage (stub rule) or ramping below the clean slow-motion ratio and shipping warped hands.
- Flash/strobe stacking: see safety note below.

**Safety [official]:** WCAG 2.3.1 — content must not flash more than three times in any one-second period unless below the general/red flash
thresholds. A single 1-frame flash is fine; strobe-cutting on every beat is not. When in doubt, cut the flashes, keep the beat.

## 9. Advanced techniques

- **Invisible cut:** hide the join inside a whip blur, an occlusion (body passes lens), or a black frame the scene motivates (lights out). Needs
matched direction and speed either side; check frame by frame.
- **Match cut as transition:** shared shape/position/movement across scenes (guide 30) — align at 50% opacity overlay, then hard-cut. Zero transition
frames, maximum meaning.
- **Velocity edit:** both clips sped 300–800% through the join, cut inside the blur (guide 31); the speed itself is the transition.
- **Sound-led transition:** J-cut the next scene's ambience 0.5–2 s early over a hard picture cut; viewers feel a dissolve that never happened.
- **Effect ramps, not effect switches:** ease glow opacity or aberration shift in/out over 4–8 f (guide 22 curves) instead of toggling; toggles read
as render errors.

## 10. Practical assignment (scored, /100)

Take one 20–30 s sequence with at least 8 cuts. Deliver two versions: V1 all hard cuts; V2 with at most 3 non-cut transitions, each justified in one
line (boundary or mismatch). Score: justification quality 30, frame counts inside section-3 bands 20, audio paired correctly (no drift) 20, screen
direction preserved 15, muted phone-size watch with no named transition except the justified ones 15. Pass = 80+. Until this is run and scored, this
guide is theory with tested syntax, not tested craft.

## References

- Adobe Help, Morph Cut transition options (30-frame default; 10–20 f typical):
https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/morph-cut-transition-options.html
- FFmpeg filters documentation (xfade, zoompan, rgbashift, gblur, blend, setpts/atempo, minterpolate) — verify against your build with `ffmpeg -h
filter=<name>`; local build FFmpeg 9.1.
- W3C, Understanding WCAG SC 2.3.1 Three Flashes or Below Threshold: https://w3c.github.io/wcag21/understanding/three-flashes-or-below-threshold.html
- Bordwell & Thompson, *Film Art: An Introduction* (continuity system, dissolve/fade semantics) — textbook consensus, via guide 31 sources.
- Internal: guides 16 (FFmpeg), 22 (easing), 30 (directing), 31 (editing theory) for everything cross-linked above.

## Confidence

- **Knows:** transition semantics, frame-count bands, handle/offset maths, when blends help vs harm continuity — documented above with labels.
- **Can execute:** every FFmpeg recipe in section 5; Edits-app mapping is [consensus, version-dependent] and must be checked in the installed app.
- **Actually tested:** synthetic-clip runs on FFmpeg 9.1 — xfade slideleft/dissolve/fadeblack + acrossfade (output durations matched sum −
transition), stub zoompan expression, glow split/gblur/screen blend, both rgbashift values, 1-frame white fade, setpts/atempo half and double speed,
crop punch-in, sine shake, vignette+noise, minterpolate. One setpts ramp expression drafted during testing produced a wrong duration and was rejected
— hence the segment method in 5.5. No real footage, no viewer test, assignment in section 10 not yet run: craft claims remain theory until scored.
