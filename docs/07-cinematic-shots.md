# Cinematic Shots

Describe the camera as precisely as the light:

**shot size + angle + lens + aperture + composition + format**

That formula from the original stub is the whole discipline: a shot is a specification, not a vibe. "Cinematic" is not a shot type [consensus];
"medium close-up, eye level, 50 mm, f/2.8, subject on the left third, 9:16" is. This guide owns the single frame: sizes, angles, lens/aperture choices
as *framing decisions*, composition and movement vocabulary. How shots join into a readable scene (axis, coverage, eyelines) lives in
[30-directing-and-film-language.md](30-directing-and-film-language.md); optics physics (perspective, depth of field maths, crop factor) in
[25-photography-and-optics.md](25-photography-and-optics.md); cut timing in [31-editing-theory-and-pacing.md](31-editing-theory-and-pacing.md);
transitions between shots in [03-transitions-and-effects.md](03-transitions-and-effects.md).

Claim labels: **[official]** vendor/standards docs, **[study]** peer-reviewed/measured, **[consensus]** established craft convention,
**[guru-rejected]** popular claim not accepted here. Unlabelled numbers are local working rules.

## 1. Shot sizes (emotional distance)

Shot size is measured against the human figure [consensus] and controls how close the viewer feels: wide = person in their world, close = inside their
face. Stub table preserved, with codes and jobs added:

| Size | Code | Shows | Emotion / job |
|---|---|---|---|
| Extreme wide | EWS/ELS | Person small in a big world | Awe, isolation, establish place |
| Wide / long | WS/LS | Full body + environment | Context, geography |
| Full | FS | Head to toe, frame-filling | Body language, costume, dance |
| Medium wide / cowboy | MWS/MLS | About knees/mid-thigh up | Gesture + setting, groups |
| Medium | MS | Waist up | Dialogue default |
| Medium close-up | MCU | Chest up | Interview, profile, talking head |
| Close-up | CU | Face fills frame | Emotion, decision |
| Extreme close-up | ECU | Eye, hand, detail | Texture, intensity |
| Insert | INS | Detail already in scene, closer | Information, hide a cut |
| Over-the-shoulder | OTS | Past one person onto another | Dialogue geography (guide 30) |
| Two-shot | 2S | Both characters | Relationship in one frame |
| POV | POV | What the character sees | Needs a preceding glance (below) |

Framing rules that make sizes read cleanly [consensus]:

- **Cut at soft tissue, not joints.** Frame lines through mid-forearm, mid-chest, mid-thigh; a frame edge exactly at wrist/knee/ankle reads as
amputation. (Mascelli's classical guideline; treat as convention, not physics.)
- **Change size clearly or move 30°.** Consecutive shots of the same subject at near-identical size/angle jump (30-degree rule, guide 30). MS → CU is
a decision; MS → slightly tighter MS is an accident.
- **Size = importance at that moment.** The closer the shot, the more the viewer assumes this face/detail is the story. Opening on a CU spends
intimacy you have not earned; staying wide through a confession wastes it.
- **Vertical (9:16) translation:** width is scarce, height is plentiful. A WS in 9:16 shows full body with headroom to spare but crops group width;
two-shots stack or stagger in depth instead of side by side. Judge size by face height as a share of frame height when the body is cropped by the
format — a local measuring habit, not a standard (flagged unverified as an industry metric).

## 2. Angles

- **Low angle** — power, heroism. **High angle** — vulnerability. **Eye level** — equality. **Dutch angle** — unease (use once). **Bird's eye** —
geometry. **POV** — needs a preceding glance to establish whose eyes. (Stub rules, preserved.)
- Angle is relative to the subject's eye line, not the floor [consensus]: a camera at a seated person's eye height is eye level for them even though
it is low in the room. Mismatched heights in a reverse pair make one character dominate (guide 30) — do it on purpose or not at all.
- Small angles, big meanings: ±10–15° off eye level already tilts power without announcing itself; beyond ~30° the angle becomes the subject. Dutch
tilt under ~5° reads as a mistake, not unease — either commit (clearly tilted horizon) or level it. [consensus]
- Worm's-eye (ground level, looking up) and top shot (directly overhead) are the extremes of low/high; both flatten normal geography, so re-establish
with a wider, level shot before dialogue resumes.
- In 9:16, high/low angles gain vertical room: a low angle can stack subject against sky/building in one column. Keep the face out of the platform UI
zones (top title area, bottom caption/action rail) — exact safe-zone pixels vary by app version, so check on-device rather than trusting a copied
template. [unverified if quoted as fixed numbers]

## 3. Lens & aperture (as framing choices)

- 14–24 mm wide: exaggerated depth, dramatic space, distorts faces up close. 35–50 mm normal: close to human vision. 85–135 mm telephoto: compression,
isolation, flattering portraits. f/1.8: shallow depth, creamy bokeh, hero isolated. f/11: deep focus, hero inside their world. (Stub rules, preserved;
all focal lengths full-frame equivalent.)
- **Perspective is set by camera position, not the lens** [consensus, proof in guide 25]: "compression" is shooting from far away, "wide distortion"
is standing close. So choose distance first (how intimate, how distorted), then the lens that frames the size you want from there. A CU on 24 mm at
~35 cm and a CU on 100 mm from metres away are the same size and opposite feelings: intrusive vs observed.
- Same size, different lens = different background amount: longer lens, less environment visible behind the subject, larger background blur disks. Use
that to control how much world the frame admits without changing shot size.
- Aperture is a storytelling dial, not a quality dial: f/1.8 isolates one face and melts a messy room; f/8–f/11 keeps foreground, subject and
background readable for geography and group staging (depth staging, guide 30). Diffraction softens past ~f/8–f/11 on high-resolution sensors (guide
25) — deep focus is not free sharpness.
- Phone reality: phone "24 mm" is a tiny lens on a tiny sensor with deep native depth of field; portrait blur is computational (guide 25). Specifying
f/1.8 in an AI prompt or shot list means "shallow-focus look", not a physical setting the phone can dial. Label it as a look.
- [guru-rejected] "85 mm is the cinematic lens / shoot everything at f/1.8 for cinema." No single lens or aperture is cinematic; matched coverage
(guide 30) deliberately repeats lens/height across a reverse pair, and deep-focus staging is as classical as shallow isolation.

## 4. Composition

Rule of thirds, leading lines, frame-within-frame, foreground layering for depth, headroom, look space, negative space with intent. To fix a flat
frame: move the hero onto a third line, add a foreground element, let scene lines lead to the hero. (Stub rules, preserved.)

Concrete working numbers [consensus unless noted]:

- **Headroom:** eyes near the upper third line in MS/MCU/CU; a fist of space above the head, not a third of the frame. Excess headroom makes the
subject sink; zero headroom in a CU is a deliberate pressure choice.
- **Look/lead room:** leave more space in front of a gaze or movement than behind it — roughly 60/40 of the free width. A face looking out of the near
edge feels trapped; use only when trapped is the point.
- **Foreground layer:** one out-of-focus foreground element (door edge, shoulder, leaves) occupying ~10–25% of frame width creates depth instantly,
especially with a longer lens. Foreground that covers the subject's face or the caption zone is clutter, not depth.
- **Leading lines** must terminate on the subject; lines that exit the frame pull the eye out with them. Check the four corners for bright
distractions — the eye goes to the brightest/highest-contrast area first, so make sure that is the subject or a deliberate second read.
- **Negative space** works when it is shaped (a clean wall, sky, water) and the subject is placed against it with intent; unshaped emptiness is just
an under-filled frame.
- **Symmetry/centre framing** is a valid choice for confrontation, ritual, or direct address — thirds is a default, not a law. [consensus] Dead-centre
plus eye contact is the talking-head contract; dead-centre plus averted gaze usually reads as an accident.
- **9:16 stack:** compose in vertical thirds — hook text/face upper third, action middle, captions lower third clear of the action rail. A horizontal
composition cropped to 9:16 loses its leading lines; re-block for the column instead of cropping and hoping.

## 5. Movement

Motivated only: pan, tilt, dolly, truck, tracking, crane. The snap-zoom-and-hold is a proven short-form move. (Stub rules, preserved.)

Vocabulary, by what physically changes [consensus]:

| Move | What changes | Use |
|---|---|---|
| Pan | Camera rotates left/right, fixed spot | Follow, reveal across a space |
| Tilt | Rotates up/down, fixed spot | Height, scale, feet→face reveal |
| Roll | Rotates around lens axis | Disorientation; rare, brief |
| Dolly in/out | Whole camera toward/away | Intensify / release, perspective shifts |
| Truck | Whole camera sideways | Parallax, move alongside subject |
| Pedestal | Rises/lowers, stays level | Follow sit→stand, reveal over/under |
| Crane/jib | Sweeps on an arm | Open/close a scene from height |
| Tracking | Follows a moving subject | Stay with a character in motion |
| Arc/orbit | Travels around subject | Reveal background, shift power |
| Zoom | Lens only, camera fixed | Reframe; no perspective change |
| Rack focus | Focus plane shifts | Redirect attention inside one shot |
| Dolly zoom | Dolly one way, zoom the other | Subject fixed, world warps; unease |
| Handheld/gimbal | Support character | Energy vs smoothness; a texture choice |

Rules of execution:

- **Every move needs a start frame, an end frame, and a reason.** If the end frame is not a better composition than the start, the move is decoration.
Describe moves as: size + move + direction + speed + start/end framing.
- **Dolly ≠ zoom.** Dollying changes perspective (foreground/background relationship); zooming only magnifies. A slow push-in (dolly) feels like
leaning closer; a slow zoom feels like surveillance. Choose by feeling, then by gear.
- **Speed:** a motivated push-in over 2–4 s reads as growing intensity; the same distance in 0.5 s is a snap-zoom (short-form punctuation, guide 03
punch-in rules). Ease in and out — linear camera moves are the top amateur tell (guides 22, 31). Whip pans bridge shots in ~4 frames at 30 fps (guide
03).
- **Hold after moving.** Land the move, then hold the settled frame long enough to read (guide 22: ≥1.5 s for anything meant to be read). Constant
drifting with no settled frame exhausts the eye.
- **Static is a choice, not a failure.** A locked-off frame lets performance and blocking move; cutting between two statics is the backbone of
dialogue coverage (guide 30).
- Frame-rate note: movement smoothness is judged at the delivery rate. A pan that is smooth at 30 fps can strobe at 24 fps with a fast shutter; 180°
shutter (1/(2×fps)) is the motion-blur baseline (guide 25).

## 6. Decision tables

**Choosing size for the beat:**

| Beat | Start with | Avoid |
|---|---|---|
| New place, first seconds | EWS/WS establish, then tighten | CU with no geography |
| Confession / decision | MCU → CU on the turn | Staying in WS (feeling unreadable) |
| Joke delivery + reaction | MS two-shot or matched singles | ECU before the punchline |
| Object matters (key, phone) | Insert ECU, then face reaction | Wide where the object is 20 px |
| Power shift | Low angle + tighter size on the winner | Same size/angle both sides |
| Loneliness / scale | EWS, subject small, negative space | MCU (world removed) |
| Talking head, 30 s | MCU eye level, punch-ins for emphasis | WS (face too small to hold) |

**Helps vs harms continuity (single-frame choices):**

| Choice | Helps when | Harms when |
|---|---|---|
| Tighter size next shot | Emotion/information increases | Geography still unestablished |
| Angle change ≥30° | New information, avoids jump | Reverse pair heights mismatch |
| Longer lens | Isolate face, clean background | Spatial relations must be read |
| Shallow focus f/1.8 | One subject, messy room | Group staging, insert must be read |
| Foreground layer | Depth, voyeur/observed feel | Covers face, captions, eyeline |
| Camera move | Reveal, intensify, follow | No better end frame; masks weak blocking |
| Dutch angle | One beat of unease | Whole scene (becomes the new normal) |

## 7. Recipes

### 7.1 Shot-spec line (shot list / AI prompt / brief)

```text
MCU, eye level, 50mm, f/2.8 look, subject left third looking screen-right,
foreground door edge right, 9:16, static, hold 3s.
EWS, high angle, 24mm, f/11 look, subject small lower-right, leading road
line to subject, 9:16, slow dolly-in 4s easing out, settle and hold.
```

Write screen direction and axis side into every line when shots must join (guide 30); a spec without direction cannot be matched later.

### 7.2 Reframing an existing clip (FFmpeg, tested syntax)

```bash
# Punch from MS toward MCU: centre crop to 110% then scale back
ffmpeg -i in.mp4 -vf "crop=iw/1.10:ih/1.10,scale=1080:1920" out.mp4
# Slow push-in on a still: pre-scale 2x, zoompan, 30fps (guide 16 recipe 7)
ffmpeg -i still.jpg -vf \
 "scale=2160:3840:flags=lanczos,zoompan=z='min(1+0.0015*on,1.35)':\
x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=150:s=1080x1920:fps=30,\
format=yuv420p" out.mp4
```

Crop-zoom costs resolution: 110% from a 1080-wide source upscales ~10%, usually invisible at phone size; 200% is a quality decision, not a free
reframe (guide 02 pipeline order applies). The zoompan recipe is guide 16's, quoted not re-tested here; the crop recipe was run in this session.

### 7.3 Edits-app framing (mobile)

[consensus, version-dependent] Use pinch/keyframed scale and position to set size and thirds placement per clip; keyframe scale for punch-ins and slow
push-ins (guide 03 timings). Check the exported frame on-device for UI-zone collisions before posting; app previews and the posted player do not
always mask identically. Menu names vary by version — verify locally.

## 8. Worked example: one beat, four framings

Beat: a character reads a message and decides to leave.

1. **WS, eye level, 35 mm, f/8** — room geography, door visible screen right. Establishes exit direction. Hold 2 s.
2. **Insert ECU, 85 mm** — phone screen, message legible, foreground fingers soft. Information beat.
3. **CU, eye level, 85 mm, f/2** — reaction; eyes flick screen-right toward the door (eyeline match, guide 30). Hold past the decision.
4. **MS, low angle slight, 50 mm** — stands, crosses toward camera-right, exits frame right; next shot must enter from frame left travelling right
(screen direction, guide 30).

Same beat shot as four MCUs would be readable dialogue and invisible story: no geography, no object, no decision geography. Size progression wide →
detail → face → action is the classical pattern [consensus]; break it knowingly, not by default.

## 9. Common mistakes

- Naming a vibe instead of a spec ("cinematic shot of a man") — in a brief, a shot list, or an AI prompt, underspecification is returned as
randomness.
- CU on a wide lens at arm's length by accident (nose distortion) when a longer lens from further back was available.
- Frame edge through joints; excess headroom; gaze out of the near edge.
- Every shot the same size/angle (jump cuts by accident, guide 30), or size changes with no information/emotion change.
- Movement with no end frame; linear un-eased moves; zoom used where a dolly's perspective change was the point (or vice versa).
- Foreground layer covering face/captions; brightest corner stealing the first read from the subject.
- Cropping 16:9 compositions to 9:16 without re-blocking; face parked under platform UI.
- Dutch angle / bird's eye / ECU used as seasoning on every scene — emphasis repeated becomes wallpaper.

## 10. Advanced techniques

- **Size as act structure:** widen at act/scene boundaries, tighten mid-scene (guide 31 pacing data); the frame itself breathes with the story's
pressure.
- **Matched size, changed angle:** keep CU size constant across a turn but drop 15° in height — power shifts without a size cue.
- **Depth staging in one frame:** foreground/mid/background action on three planes with deep focus; a rack focus replaces a cut.
- **Frame-within-frame as POV substitute:** shoot through a doorway/ mirror to imply an observer without a glance shot — label it as implication, not
true POV.
- **Snap-zoom-and-hold** (stub): fast zoom to CU on a beat, hold the settled frame; the hold is what makes it punctuation instead of noise. Timings in
guide 03, easing in guide 22.
- **Deliberate mismatch:** one character consistently tighter/lower than the other across a scene to encode dominance (guide 30) — consistency is what
separates design from error.

## 11. Practical assignment (scored, /100)

Shoot or generate one 15–25 s beat in a single location using at least four shot sizes, two angles, one motivated move and one insert. Deliver the
shot-spec lines (section 7.1) plus the edit. Score: spec completeness (size+angle+lens+aperture+composition+format on every shot) 25, size progression
justified per beat 25, composition (headroom/look room/ foreground, no UI collisions) 20, movement motivated with settled holds 15, continuity (screen
direction, eyelines, no accidental jumps) 15. Pass = 80+. Until run and scored, this guide is documented theory.

## References

- Bordwell & Thompson, *Film Art: An Introduction* — shot scale, framing, camera movement vocabulary [consensus textbook].
- Mascelli, *The Five C's of Cinematography* — framing cut points, classical composition guidelines [consensus].
- MasterClass, guide to camera moves (pan/tilt/dolly/truck/crane/dolly zoom definitions): https://www.masterclass.com/articles/guide-to-camera-moves
- Internal: guides 03 (transitions), 16 (FFmpeg), 22 (easing), 25 (optics), 30 (directing), 31 (editing theory).

## Confidence

- **Knows:** size/angle/movement vocabulary, spec formula, composition defaults, lens/aperture as framing decisions — labelled above.
- **Can execute:** shot-spec lines, reframing recipes, Edits-app framing checks (version-dependent, verify in app).
- **Actually tested:** only the FFmpeg centre-crop punch-in syntax in 7.2 was run on synthetic media this session (FFmpeg 9.1); the zoompan recipe is
quoted from guide 16, not re-run. No location shoot, no generated sequence, assignment in section 11 not yet run — all craft claims are theory until
scored, and 9:16 face-height sizing is a local habit flagged unverified, not a standard.
