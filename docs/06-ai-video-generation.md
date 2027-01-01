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
