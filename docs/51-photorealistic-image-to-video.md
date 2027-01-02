# 51 · Photorealistic Image-to-Video: Real, Not AI-Looking

> Scope: animating an approved still so the result reads as footage.
> Model matrix and prices: Guide 35. Image models: Guide 36. Identity
> systems: Guide 37. Prompting, cost and QA systems: Guide 38.
> Enhancement after generation: Guide 09. Evidence labels:
> **[official]** vendor docs, **[study]** research, **[consensus]**
> repeated practitioner workflow, **[heuristic]** working rule,
> **unverified** = claimed somewhere, not confirmed — do not quote it.

## The two-stage rule

Photorealism is two problems solved in order:

1. **A convincing still.** Identity, composition, light, wardrobe and geometry are decided and approved here, at full resolution.
2. **Natural motion.** The video model is asked to solve movement only.

- Image-to-video inherits the still's flaws and amplifies them over time. A slightly wrong hand becomes a melting hand; a waxy face becomes a morphing face **[consensus]**.
- Approve the still like a contract: if you would not post it as a photograph, do not animate it. Stills are also far cheaper than video seconds, so stills-first is the economical order (Guide 38).
- Branch every shot from the approved master still/references; do not chain shot 2 from shot 1's last frame repeatedly — drift compounds (Guide 37). Extension is a repair tool, not a structure.
- Adding realism adjectives ("ultra-realistic, 8K, masterpiece") does not fix a broken still or broken motion. Specificity fixes things; adjectives mostly decorate the prompt **[consensus]**.

## Realism hierarchy (fix in this order)

1. Believable action and physical relationships (contact, weight, cause)
2. Stable identity, objects and scene geometry over time
3. Coherent camera, light direction and material response
4. Natural timing and human micro-behaviour
5. Resolution, grain and polish

A clip failing level 1–2 cannot be rescued at level 5. Grain over a morphing face is a grainy morphing face.

## Stage 1 — the source frame

### Identity lock

- Use the strongest lock the surface offers, in Guide 37's order: trained LoRA / vendor Elements-References > first+last frame > approved first frame > character reference > repeated text. A seed is not an identity lock.
- Reference coverage beats reference count: front close-up, three-quarter waist-up, full-body signature outfit; add profile and back only if the shot turns that far. Label each reference's job (face / outfit / room / style) — unlabelled piles bleed attributes (Guides 36/37) **[consensus]**.
- Keep an asymmetry register: parting side, mark side, watch wrist, bag shoulder, fastening count. Mirror-flips are the most common silent continuity error and no adapter prevents them (Guide 37).
- Wardrobe and props are separate locks from the face. Face tools do not hold a logo, a collar or a shoe; give them their own reference or accept drift and stage around it.

### Source-frame checklist (check at 100%, not thumbnail size)

- [ ] Hands: finger count, thumb side, wrist joins, contact surfaces
- [ ] Teeth/eyes: separate teeth, matched catchlights, no crossed gaze
- [ ] Jewellery, glasses, text, logos: legible or deliberately absent
- [ ] One readable light source; shadows agree with it
- [ ] Silhouette readable against background; hair edge clean
- [ ] Breathing room in the direction subject/camera will move
- [ ] No fine repeating patterns (fences, screens, brick courses at distance) unless the shot is locked and short — they melt first
- [ ] Reflections show something plausible, or mirrors are out of frame
- [ ] Resolution at/above delivery need; upscale the *still* before animating, never rely on upscaling the video afterwards (Guide 09)
- [ ] Aspect ratio is the delivery ratio (9:16 for reels). Generate vertical natively; never generate wide and crop (Guide 35)

### Staging the still for motion

- Choose the *first* frame of the action, not its poster moment: feet planted before the step, hand before the reach. The model needs somewhere to go **[heuristic]**.
- Mid-action poses with clear weight (one foot loaded, torso turned) animate more believably than symmetrical catalogue poses, which invite the model to invent balance **[consensus]**.
- Keep hands large, separated and holding large objects, or out of frame. Interlocked fingers and hand-to-face contact are the highest-risk staging choices (Guide 37).

## Stage 2 — motion restraint

**One subject action + one camera move + one ambient change per clip.** Every extra requested motion is extra invention and extra failure surface. Two to six seconds per shot is the reliable band even where models offer 15–30 s (Guide 35): longer generations drift, and retry cost multiplies. Plan 1–2 s handles and cut before drift starts.

- Give the action a start state, a verb, and an end state: "she lifts the cup, drinks, sets it down" beats "she enjoys coffee".
- Amplitude in numbers where the model accepts them: head turn under ~40° per 5 s face clip **[heuristic, Guide 38]**; orbit 10–20°, not 90°; push-in that changes framing by roughly 5–10% **[heuristic]**. Numbers are starting points for your own tests, not vendor specs.
- Speed words are weak; duration + distance is stronger: "turns to profile over four seconds" constrains more than "slowly turns".
- What stays stable must be said positively where negatives are unsupported: "locked camera, framing unchanged", not "no camera movement" **[official, Runway guidance]** (Guide 38 negative table).
- Never speed up generated footage to fix pacing; speed changes expose floaty timing. Trim, cut, or regenerate shorter **[consensus]**.

### Motion prompt formula

```
[subject action: start → verb → end state]
+ [environment response: hair, cloth, dust, water, light]
+ [camera: one move, direction, amount, or locked]
+ [timing: duration, pace, where the beat lands]
+ [stability: face, wardrobe, light direction, background geometry]
+ [sound, only on native-audio models: dialogue / SFX / ambience]
```

Worked example (locked portrait):
"She blinks once, breathes in, and turns her head slightly toward the window, settling. A strand of hair moves in a light breeze. Locked camera, framing unchanged. Calm, natural pace over five seconds. Same face, same wardrobe, window light from camera-left throughout."

## Micro-behaviour: the difference between alive and animated

- **[study]** Spontaneous blink rate averages roughly 13–17 per minute at rest and rises in conversation (~26/min in one 150-person study), with wide individual variation; about half of spontaneous blinks are incomplete. Translation: in a 4 s clip expect about one blink, not zero and not a metronome. Ask for "blinks once, naturally" rather than a rate; reject clips with no blink in 6+ s of close-up or with clockwork blinking **[heuristic]**.
- Gaze leads head: eyes flick to a target (saccade), head follows, then a small settle. A head that rotates with fixed, staring eyes reads as a mannequin. **[study]** Eye region behaviour strongly drives uncanny-valley judgements of artificial faces.
- Breath moves shoulders/chest subtly and disturbs clothing; a frozen torso under a moving head is a tell. Weight shifts before steps; movements overshoot slightly and settle — perfectly eased, constant-speed motion is a machine signature **[consensus]**.
- Secondary motion lags primary motion: hair, loose cloth, jewellery and liquids respond a beat after the body moves, in the direction physics dictates. Simultaneous everything = puppetry.
- Micro-expression before macro: brow/eye change precedes a smile; a smile that switches on in one frame, teeth first, reads synthetic.
- Asymmetry is realism: slight head tilt, uneven smile, one strand of hair out of place. Perfect symmetry + perfect skin + even light is the centre of the uncanny valley **[consensus]**.

## Physics and contact (where clips actually die)

- **Feet and floor:** planted foot stays planted (no skating), heel lifts before toe, shadow stays attached to the contact point. Floating or sliding contact rejects the clip.
- **Hands and objects:** grip deforms nothing; object weight shows in wrist/forearm and in how it is set down; fingers do not pass through handles, cups or other hands. Hand-object contact is a known failure zone — stage it large, brief, or off-screen.
- **Cause and effect:** splash after impact, dust after footfall, cloth after wind. Effect-before-cause, even by a few frames, is instantly readable as fake **[heuristic]**.
- **Light:** direction and colour temperature hold across the clip; moving subjects pass through light, light does not follow them. Flickering light direction rejects.
- **Materials:** hair behaves as strands/mass with lag, not a helmet; fabric folds change with joints; skin deforms at knuckles/elbows; liquids keep volume and a level surface.
- **Reflections/shadows:** mirror images and cast shadows must agree with the subject. Avoid hero mirror shots; if present, QC them as a second subject.

## Camera

- One move per clip: locked, slow push-in, slow pull-back, gentle arc/orbit, tracking alongside, or handheld with slight natural shake. Combined moves (orbit + crane + zoom) expose wobble and geometry invention **[consensus]**.
- A slow push-in reads as confident filmmaking and hides a multitude of sins; fast moves and wide orbits reveal that the scene has no real depth. Locked camera + subject motion is the safest realism configuration and the right default for faces.
- Say what the camera does relative to the subject ("tracks alongside her, keeping her centred"), and where it ends. Unspecified cameras drift, breathe and reframe on their own.
- Lens language is correlation, not simulation (Guide 38): 35 mm environmental, 50 mm neutral, 85 mm portrait compression are useful prompt tokens; do not expect true focal-length geometry.
- Depth of field must stay consistent: background blur that pulses or sharpens mid-clip is a reject-level tell in close-ups.

## Per-model notes (cross-reference Guide 35; verify live)

- **Runway Gen-4.5:** image becomes first frame; prompt describes motion, not the picture; positive phrasing only; build up subject → camera → scene → style one element at a time **[official]**. No native audio, no documented first+last/reference lock — identity control *is* your approved first frame. Vertical = 9:16 first frame into image-to-video.
- **Veo / Omni:** prompt order is cinematography → subject → action → context → style, then labelled sound **[official]**; image-to-video prompt covers camera/subject/environment motion; first+last frame and ≤3 reference images where the surface offers them; native audio/lip-sync. Name the surface (Flow vs Cloud) — models differ.
- **Kling:** image-to-video guidance collapses to subject + movement (the image supplies the scene) **[official]**; Elements/Omni references and keyframes for consistency; long durations exist but restraint still applies. 4K/HDR and audio parity claims conflict between surfaces — flagged **unverified** in Guide 35.
- **Seedance:** strong multimodal references and first+last, but real-face uploads are restricted on recent versions — a hard limit for creator-face work; use approved portrait-asset routes (35).
- **MiniMax Hailuo:** cheap reference-driven iteration and native audio; first/last and reference modes are mutually exclusive (35).
- **Luma Ray / Pika:** Luma for keyframes, HDR/EXR finishing handoff and Modify (restyle real performance); Pika for object gags and inserts, not photoreal faces (35).
- **Open/local (Wan, HunyuanVideo, LTX, FramePack):** licence and VRAM floors in Guide 38; CPU-only is not practical. Local control (LoRA/ControlNet, Guide 37) is the reason to choose this route.
- First+last frame, where available, is the strongest consistency tool: approve both ends as stills, prompt only the transition.

## Defect taxonomy and reject criteria

Score with the Guide 38 rubric; any **critical** defect rejects the clip regardless of total score. Decide reject vs repair vs trim before regenerating — same structural failure 3× means re-stage the shot (wider, less motion, split, real footage), not re-roll.

| Defect | Severity | Action |
|---|---|---|
| Face morphs / identity drifts | Critical | Reject; stronger lock, shorter, less turn |
| Extra/fused fingers, merging teeth | Critical in close-up | Reject or cut before it appears |
| Feet skate, no floor contact, floating | Critical | Reject; re-stage action |
| Object passes through hand/body | Critical | Reject; simplify contact |
| Background breathes/boils, geometry warps | Major | Trim to stable section or reject |
| Light direction flickers/changes | Major | Reject for hero shots |
| Plastic skin, no pores, waxy restore | Major | Fix in still; reduce restoration (09) |
| Dead gaze, no blink, metronome blink | Major in close-up | Regenerate with micro-behaviour |
| Hair helmet, cloth glued to body | Minor–major | Accept wide, reject close |
| Swimming grain, pulsing blur/DOF | Minor | Fix in finishing or trim |
| Text/logo melts | Major if readable | Typeset in post; blank surface in gen |

QC pass, every clip: full speed at phone size; full speed large; frame-step first and last second; sample 0/25/50/75/100% plus head-turn moments; muted; audio-only if native sound; mark the usable duration — drift start is the cut point (Guide 37).

## Finishing sells it (but cannot save it)

- Colour-match shots to each other and to any real footage; one white-balance story across the edit (Guide 02).
- Subtle film grain + slight halation unifies generated and real material and hides banding/boiling; grain goes on *after* upscale and interpolation (Guide 09). Swimming/animated grain is a defect, not a finish — grain must be temporally random, not morphing.
- Stabilise residual jitter only if it does not crop into the subject or warp edges; a locked shot that needs heavy stabilising was probably a reject.
- Sound does disproportionate realism work: room tone, one or two placed foley elements (footfall, cloth, cup set-down), and ambience matched to the pictured space. Silent photoreal clips read as renders; badly synced native audio reads worse — re-dub or mute and lay sound in edit (Guide 38 dialogue routes).
- Edit protection is a legitimate technique: cut on action, cut before drift, cover with a reaction/insert. It is not legitimate to present a 2 s usable fragment as proof the model "does 30 s".
- Label realistic AI footage on posting and keep originals/provenance (Guide 38 disclosure section). Consent for any real person's face or voice, in writing, before generation — not after.

## Cost per accepted second

Budget the keep-rate, not the sticker price (Guide 38):

```
cost per accepted second =
  (price per generated second × clip duration × takes)
  ÷ usable seconds kept
```

Worked example (illustrative, re-verify prices in Guide 35): 5 s at $0.12/s, 3 takes, 4 s usable → $0.45 per finished second, not $0.12. Brand-scale keep-rates of 1-in-20 to far worse are documented in Guide 38; a restraint-first workflow (approved still, one action, short clip) is how a solo creator beats those odds. Cheap-test ladder: approved still → low-res/short draft → cheap tier for blocking → hero render → post only on winners. Log every generation (model, surface, prompt, references, cost, failure code) or the keep-rate is a guess.

## Mistakes

- Animating an unapproved still and hoping motion hides its flaws.
- Prompting the picture again in image-to-video (reduces motion on Runway/Kling-class models) instead of prompting what changes.
- Five actions, two camera moves and a weather change in 5 s.
- Close-up dialogue, hand contact and a mirror in the same shot.
- Chaining extensions to reach length; identity walks away link by link.
- Fixing identity drift with face restoration per frame (flicker + a different person, smoothly).
- Quoting a model's maximum duration/resolution as its usable duration/resolution for faces.

## Assignment (pass criteria)

From one approved still, produce three clips: (a) locked-camera micro-behaviour portrait, 4–6 s; (b) one subject action with object contact, locked or slow push-in; (c) the same action with first+last frame control if your surface offers it, else a second model. Log prompts, takes, cost and failure codes; score each clip with the Guide 38 rubric. Pass: at least one clip scores ≥4.5 with no critical defect, blink/gaze/contact checks pass at 100%, cost per accepted second is computed from your log, and you can name the exact frame where each rejected clip starts to fail.

## Confidence

Knows: two-stage workflow, restraint/micro-behaviour/physics rules, defect taxonomy, per-model routing (Guides 35–38). Can execute: still approval, motion prompt design, QC and cost logging. Tested:
stills-first + cut-before-drift in production; the three-clip assignment above not yet passed as a scored set — until it is, amplitude numbers here stay **[heuristic]**, not measured fact.

## References

- Guide 35 (video models): 35-ai-video-models-verified.md
- Guide 36 (image models): 36-ai-image-models-verified.md
- Guide 37 (consistency): 37-ai-consistency-systems.md
- Guide 38 (prompting/production/cost/QA): 38-ai-prompting-and-production.md
- Guide 09 (enhancement): 09-frame-generation-upscaling.md
- Runway Gen-4 prompting guide: https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide
- Blink-rate study: https://pubmed.ncbi.nlm.nih.gov/23399377/
- Uncanny valley / eye contact: https://www.valentin-schwind.de/pdfs/Schwind2016.pdf
