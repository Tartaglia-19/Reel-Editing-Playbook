# AI Video Generation

The winning pattern is never a single text-to-video prompt. It is: format → character bible → stills → image-to-video → edit.

## The workflow
1. **Format first.** Pick a recognisable format (hook punch, POV, story text) before writing prompts.
2. **Character bible.** Fixed traits that never change: age, face shape, hair, skin tone, outfit item by item, accessories, one signature detail, default lighting. Paste the identity block **word for word** into every prompt.
3. **Character sheet.** Front, three-quarter, side, full body, expressions — from one master portrait.
4. **Scenario as beats.** 2–3 second shots, not a novel. Shot list with timed action beats.
5. **Stills before video.** Generate each shot's first frame as a still from the sheet. Approve stills — fixing a face in an image is cheap; in video it is not.
6. **Animate approved stills.** Image-to-video, clips of 2–4 seconds (5–8 max). Short clips hold identity.
7. **Chain frames.** Last frame of clip A becomes the first frame of clip B.
8. **Drift check.** Five frames per clip, all shots side by side, before editing.

## Motion prompt rule
One subject motion + one camera motion, maximum. The image already shows the scene; the prompt only describes what moves.

```
Subject: [one small, natural action]
Environment: [one ambient movement]
Camera: [static / slow push-in / slight handheld drift]
Mood: [calm, slow / quick, bright]
Keep: face and body consistent, natural movement
```

## Reject a take if
- The face changes shape, age, or features at any point
- Hands gain, lose, or merge fingers
- Objects melt into each other; furniture slides or breathes
- Text or patterns crawl; motion speed changes for no reason
- The signature detail disappears

## Prompt craft
- 8-dimension formula: Subject + Action + Scene + Light + Camera + Style + Quality + Constraints tail (no shake, no deform, no extra limbs, stable horizon, temporal consistency).
- Director / DP / film-stock / lens tokens beat filler like "cinematic, 8k, beautiful".
- Prompts are not portable across models; each model was trained on different caption conventions.
- Second-by-second timeline, weight at the start, show don't tell, final-image rule.
- Realism: device-based looks (balcony phone, GoPro, broadcast telephoto), natural colour, real-photo references. Avoid words that make output look CGI.
- Editing protects identity: cut before drift, use hands/detail cutaways.
- Label AI content where the platform requires it.

## Model behaviour notes
- Image-to-video holds identity far better than text-to-video because frame one already contains the right face.
- Some models reject real-person reference photos while accepting AI-generated faces; faceless references pass most reliably.
- Longer single generations drift; several directed 2–4s clips cut together beat one 10s generation.
- Cheap tests first: generate stills and short takes before spending on full shots; estimate cost per shot in the plan.
- Keep the model's own ambience audio when it fits; verify spoken lines with speech-to-text.
- One voice per character; align dialogue with WSOLA time-stretch rather than re-generating.

## Identity binding by model (researched 2027-01-01)

Text-to-video with no reference drifts within ~3-4 seconds. Every current model has a dedicated identity feature; using it is the single biggest anti-drift lever.

| Model | Identity feature | Settings that matter |
|---|---|---|
| Kling 3.0 | Element Library, Bind Subject | 2-4 reference images (front, three-quarter L/R, back) or a 3-8s clip; up to 3 elements per generation; 3-15s selectable, identity strongest at shorter end for action |
| Runway Gen-4.5 | References with `@name` tag | One reference image holds face/outfit/props across shots; 2-10s per generation, use Extend/Story Block for longer; off-angle or blurry reference drops consistency ~30%; Motion Brush can paint the face as a low-motion region |
| Google Veo 3.1 | Ingredients to Video | Up to 3-4 reference images (character, scene, style); 8s base clip, Scene Extension for longer; reuse the exact same ingredients every shot |
| Pika 2.5 | Lock Identity | Bind one canonical reference, keep face-critical beats short |
| Luma Ray3 | Character reference | Use Ray3, not Ray3.14, when character reference is needed; keep character shots short |
| Seedance / Hailuo | Reference images | Same rule: one canonical reference, short clips, low motion |

Canonical reference spec: front-facing or slight three-quarter, neutral expression, even daylight, plain background, 1024x1024 PNG or larger. Generate it once, never regenerate it. Bind secondary characters too, or the secondary face drifts first. Add 3+ specific identity markers in the prompt text (hair, age, clothing, distinctive feature) on top of the bound reference.

Safe single-shot lengths with a bound reference: Kling ~15s, Veo ~8-10s, Runway 5-10s per generation. Without a reference, plan 2-4s clips and cut.

## Image-to-video prompt formula

Identity comes from the image; the prompt describes only motion. Four sentences, in order:

1. Subject motion, anchored to something already visible in the frame.
2. One camera move with speed (slow dolly in, locked tripod, subtle pan right, handheld micro-shake).
3. Secondary physics: one or two small reactions (hair/fabric drift, steam, ripples, light flicker).
4. Pacing + continuity constraint: tempo over the whole clip, and what must stay identical.

One-motion rule: a shot has three layers (camera, subject, atmosphere). Move one layer, declare the others explicitly static ("camera locked, background static"). Stillness must be written out; unspecified movement is what the model invents.

Camera vocabulary must be physical verbs with direction and quantity, not mood words:
- Not "cinematic epic motion" → "slow dolly in, 15%"
- Not "beautiful sweeping camera" → "slow pan right, 30 degrees"
- Push-in: "Camera moves forward along a straight axis; subject scales up steadily, no lateral drift."
- Pull-back: "Camera retreats along a straight axis; subject shrinks to roughly half of starting size."
- Pan: "Camera rotates horizontally at a constant rate; subject stays same scale and focus."
- Specify axis, rate, and what stays still. Stacking two or three camera moves in one clip blends into a wobble; render a second clip and cut.

## First/last frame chaining

Maximum control mode: supply two stills, the model bridges them. The two stills must match in location, light direction, subject scale and camera height, or the bridge melts.

Prompt structure, three parts:
1. "Start from [concrete first-frame picture] and move to [concrete last-frame picture]."
2. Invariants: "Keep [objects/light/camera] unchanged."
3. One motion: one camera move OR one subject action, never both, never a new scene/person/second action in the middle.

Name direction and landing ("the lid opens smoothly once and stops"). Check the seam frame by frame: starts on first frame, lands on last frame, no duplicated objects or direction flips. If the landing drifts, shorten or slow the action; if the seam pops, align the next clip's first frame and cut mid-action. Chain shots by using clip A's last frame as clip B's first frame.

## Consistent stills: Midjourney and FLUX

| Tool | Character lock | Style lock | Notes |
|---|---|---|---|
| Midjourney V6 / Niji 6 | `--cref <url> --cw 0-100` (default 100) | `--sref <url> --sw 0-1000` (default 100) | `--cw 0` keeps face only, new outfit; `--cw 80-90` allows pose variation |
| Midjourney V7 | `--oref <url> --ow 1-1000` (default 100, keep below 400) | `--sref <code>` frozen style code | `--cref` is ignored in V7; Omni Reference costs 2x GPU time |
| Midjourney V8.x | Edit model, up to 4 reference pictures | `--sref` + Moodboards | `--oref` on V8 silently reruns the job in V7 |
| FLUX.2 | Up to 10 reference images per request | Same reference every generation + hex colour codes | Native 4K; attach the identical reference stack every time |

Four-layer prompt: lock style/colour/lighting layers word-for-word, vary only subject and composition. Pin a seed to remove one more variable. Real people are the weak case for Midjourney references; expect more retries.

## Drift diagnosis

- Fine at second 2, drifting by second 5: clip too long for the coherence window. Shorten and stitch.
- Drift spikes during high action (running, fast camera, big gestures): drop motion strength one notch; use the lowest preset that still moves.
- Face turns away or gets occluded: identity drops; keep face-critical beats front-facing and short.
- Secondary character morphs first: bind every important character, not just the lead.
