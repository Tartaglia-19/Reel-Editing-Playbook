# Prompt Library — Copy-Paste Templates

> This guide is the template drawer, not the theory. Model choice/prices: [35 Video Models](35-ai-video-models-verified.md), [36 Image Models](36-ai-image-models-verified.md). Identity systems: [37 Consistency](37-ai-consistency-systems.md). Why prompts differ per model, negatives, weighting, cost, QA: [38 Prompting & Production](38-ai-prompting-and-production.md). Workflow: [06 AI Video Generation](06-ai-video-generation.md). > Rules that govern every template below: prompts do not transfer cleanly between models — translate, never copy syntax across families (Guide 38). Approve a still before paying for motion. One subject action + one camera move + one environmental system per clip. Change one variable per iteration, log it, cap ~3 serious takes per shot, then redesign. Fictional subjects only in these examples; never build likeness templates for real people without written consent (Guide 38).

## How to use a template

1. Pick the template, fill every `[bracket]`, delete unused optional lines — leftover brackets are instructions the model will try to render.
2. Paste the identity block (Template 2) verbatim where marked; do not paraphrase it between shots.
3. Translate the tail for your model family (Section: Constraint tails). The same intent is written three different ways.
4. Run the QA checklist at the end before generating, and score the result with the failure codes after.

## Template 1 — Character sheet (generate once, approve, never regenerate casually)

```text
Character reference sheet of [IDENTITY BLOCK], plain [mid-grey / off-white] seamless background, even soft daylight from camera-left, neutral expression, relaxed standing pose, arms at sides. Four views in one row at identical scale and ground line: front 0°, three-quarter 45° left, profile 90° left, back 180°. Full body visible, feet included, generous headroom. Photorealistic, 50mm lens look, f/8 deep focus, natural colour, no text, no labels, no watermark.
```

Variants to generate from the approved sheet, one prompt each: expression sheet (neutral / smile / angry / sad, head-and-shoulders, same light), outfit sheet (each recurring outfit full-body front + three-quarter + back, detail callouts: collar, cuffs, shoes, bag side, watch wrist), close-up master portrait (front, slight three-quarter, 1024×1024 or larger — this becomes the primary identity reference; Guide 37).

## Template 2 — Identity anchor block (the verbatim paste)

```text
[CHAR_v1] [age band] [build] [skin tone], [face structure: jaw/cheek/brow], [eye colour/shape], [hair: colour, length, parting side, texture], [one distinguishing feature + side, e.g. small mole below left eye], wearing [signature outfit item by item with colours/hex], [signature accessory].
```

Five fixed descriptors minimum (hair, eyes, distinguishing feature, face structure, costume detail — Guide 37). Version it (`CHAR_v1`, `CHAR_v2`…); when it changes, every shot prompt changes with it. Synonym swaps ("auburn" → "reddish-brown") between shots are a hidden variable. Record the asymmetry register beside it: parting side, mole side, bag shoulder, watch wrist — mirror-flips are the most common silent continuity error and no adapter prevents them.

## Template 3 — Still shot prompt (first frame / keyframe)

```text
[Shot size: wide / medium / medium close-up / close-up] of [IDENTITY BLOCK], [one action or pose, body part + direction + contact, e.g. right hand gripping the rail, weight on left foot], [environment: place, time, 2–3 named background elements with positions: window behind right shoulder, red cup on table to her left], [lighting line from the bank below], [camera: 35mm / 50mm / 85mm lens look, f/2.8 shallow or f/8 deep focus, eye-level / low angle], [style anchor, repeated verbatim every shot: medium + palette hex + grain], [constraint tail for your model family].
```

Order notes: FLUX-family image models want Subject + Action + Style + Context, subject first, 30–80 words usually ideal (official BFL guide). GPT Image wants the result/use named first, then scene/subject/details/constraints as labelled sections, exact text in quotes (official OpenAI guide). Veo text-to-video opens with cinematography (official Google formula below). Same shot, three correct orders — pick per model.

## Template 4 — Image-to-video motion prompt (approved still supplied)

The image already supplies identity, scene and light. Describe only what moves. Runway's official Gen-4 guide: start with the essential motion, add one element at a time (subject motion → camera motion → scene motion → style), refer to "the subject", positive phrasing only. Kling image-to-video collapses the same way (Guide 38: 15–40 words).

```text
The subject [one small physical action with end state: lifts the mug to her lips, drinks once, lowers it back to the saucer]. [Camera line from the bank, or: Locked camera. The camera remains still.] [One secondary physics detail: steam curls upward / curtain edge drifts / dust in the light beam]. [Tempo: slow and calm throughout / quick, bright energy]. Face, outfit and background geometry stay identical to the first frame.
```

Delete the last sentence on models where negative/preservation phrasing backfires and rely on the reference instead — verify live per surface. Never re-describe the still in detail; on Runway that measurably reduces motion (official guide).

## Camera-move phrasing bank (physical verb + direction + quantity + endpoint)

Quantities are starting values to test, not measured model guarantees — verify live on your model/surface.

| Intent | Paste-ready phrasing |
|---|---|
| Locked | `Locked camera. The camera remains still. Framing unchanged for the whole clip.` |
| Push-in | `Slow dolly in along a straight axis, subject grows ~15% larger, no lateral drift, ends on medium close-up.` |
| Pull-back | `Slow dolly out, subject shrinks to roughly half its starting size, revealing [named background element].` |
| Pan | `Slow pan right, ~30 degrees at constant rate, subject stays same scale and focus, ends with [element] centred.` |
| Tilt | `Slow tilt up from [hands/waist] to face over the full clip, no roll.` |
| Arc / orbit | `Slow 30-degree arc to the subject's left, ending on three-quarter profile, subject centred throughout.` |
| Tracking | `Tracking shot beside the subject at walking pace, camera keeps pace, background slides past.` |
| Handheld | `Handheld at eye level, subtle natural micro-shake, framing drifts slightly but subject stays centred.` |
| Crane / reveal | `Crane shot starting low at [subject], rising to a high wide shot revealing [place].` |
| Rack focus | `Focus pulls from [foreground object] to [subject's eyes]; camera position fixed.` |
| POV | `POV shot, camera at the subject's eye height, hands enter frame from below.` |

One move per clip. Stacking two or three moves blends into a wobble; render a second clip and cut (Guide 06). State what stays still — unspecified movement is what the model invents.

## Lighting phrasing bank (source + direction + quality + colour + contrast)

```text
Soft window key from camera-left, gentle falloff, cool fill, warm practical lamp behind right
shoulder, low-key, dust visible in the light beam.
Golden-hour sun low from frame-right, long shadows toward camera, warm rim on hair and shoulder,
sky still blue above the roofline.
Overcast daylight, large soft source overhead, even exposure, muted colours, wet pavement
reflections.
Hard midday sun from upper left, short crisp shadows, high contrast, deep blue sky.
Single practical bulb above, pool of warm light on the table, background falls to near-black.
Neon sign glow from frame-left, magenta on one side of the face, teal shadow side, rain haze.
Fluorescent overhead panels, flat greenish-white light, harsh shadows under the eyes, office at night.
Backlit silhouette: bright doorway behind subject, face in soft shadow, edge light on shoulders.
```

Kelvin numbers (e.g. 3200K practical vs 5600K daylight) help some image models; source and direction matter more (Guide 38). Repeat the chosen lighting line verbatim across shots in one scene.

## Constraint tails by model family (only where supported — Guide 38)

| Family | Tail to paste | Why |
|---|---|---|
| FLUX.2 / FLUX 3.1 image | Positive only: `sharp focus throughout, empty street, locked camera, plain background` | No negative-prompt pathway (official BFL guide; Guide 36) |
| Runway Gen-4/4.5 | Positive only: `Locked camera. The camera remains still.` | Negative phrasing unsupported, can invert (official Runway guide) |
| GPT Image | Exclusions allowed in-prompt: `No extra text, no watermarks, no unrelated logos.` + preserve list on edits | Official OpenAI guide separates change vs constraints |
| Midjourney | `--no text, watermark, extra people` (one combined `--no`, comma list, at the end) | Exclusion weight, not a ban; verify parameter support per version (Guide 36) |
| SD1.5 / SDXL | Short defect-specific negative field: `extra fingers, fused hands, blurry, watermark` | Supported and useful; long copied lists distort (Guide 38) |
| Kling / Wan | Dedicated negative field where the surface exposes one; keep it short and defect-specific | Support varies by version/surface — check the exact UI/API (Guide 38) |
| Veo | In-prompt specific exclusion: `a desolate landscape with no buildings or roads`; `negativePrompt` field only on some enterprise surfaces | Official Google guide; field absent on consumer/API surfaces — verify live |
| Seedance / Hailuo / Luma / Pika / Nano Banana | Default to positive phrasing until you verify a negative pathway on that surface | Unverified here — verify live before writing negatives |

Universal positive tail (safe default anywhere): `stable horizon, consistent face and outfit, natural proportions, clean readable composition, no on-screen text unless quoted`. Treat even this as a test variable, not a spell.

## Template 5 — First/last-frame pair

Generate both stills first; they must match in location, light direction, subject scale and camera height or the bridge melts (Guide 06).

```text
Start from [concrete first frame: subject seated, lid closed, hands in lap] and move to [concrete last frame: lid fully open, subject looking inside, hands on the box edges]. Keep [room, light direction, camera height, outfit] unchanged. One motion only: [the lid opens smoothly once and stops / camera arcs 30 degrees left]. Nothing new enters the frame in between.
```

Check the seam frame by frame: starts on frame one, lands on the last frame, no duplicated objects or direction flips. If the landing drifts, shorten or slow the action.

## Template 6 — Inpaint / outpaint / extension

Inpaint — describe the result inside the mask, not the removal (Guide 38: dilate over shadow/reflection, feather 12–24px usual, denoise 0.2–0.4 cleanup / 0.5–0.7 change):

```text
[Masked region becomes:] empty wet pavement matching the surrounding stones, same light direction, same reflections. Everything outside the mask unchanged.
```

Outpaint — extend 25–30% per pass, prompt only the new area:

```text
Extend the scene to the [left]: continuation of the same [street / shoreline / wall], same horizon height, same perspective, same light and colour, [one named element entering the new area]. Original frame content unchanged.
```

Extension (video) — re-anchor every link; trust 1–2 links, then cut (Guide 38):

```text
Continue from the final frame: [IDENTITY BLOCK unchanged], [same camera behaviour], [next single action beat]. Same light, same room, same outfit. [Tempo] throughout.
```

Export the last clean sharp frame losslessly as the next start; compare each link against frame 1, not just the previous link.

## Template 7 — Style transfer / restyle (image or video-to-video)

```text
Restyle this [image / clip] as [target medium with 3 concrete traits: flat gouache shapes, visible brush edges, limited palette #1D3557 #E63946 #F1FAEE]. Keep composition, pose, camera angle and every object's position identical. Change only rendering style, colour and texture.
```

V2V grammar is verb + target + result + preservation; do not re-describe the scene (Guide 38). Approve the restyled keyframe still before rendering the clip. For style-reference models, name the reference's job: `Image 1 = composition and subject. Image 2 = style only: palette, line, texture.`

## Template 8 — Product shot

```text
[Product, exact shape/material/colour hex, label text in quotes exactly as printed: "NORTH BEAN"] centred on [surface], [background: plain / named setting], [lighting line], 85mm lens look, f/5.6, label sharp and legible, soft contact shadow under the product, generous negative space above for headline text. Photorealistic commercial product photograph.
```

Motion version: `The product rotates slowly 45 degrees and stops, label ending facing camera. Locked camera. A soft highlight travels across the [glass/metal] surface. Background and label text stay identical.` Readable logos are a known failure zone — fix lettering in post rather than re-rolling (Guide 38); verify every letter by eye.

## Template 9 — Environment / establishing shot

```text
Wide establishing shot of [place] at [time/weather], [3 named landmarks with left/centre/right positions], [one small human figure for scale, back to camera / no people], [lighting line], 24mm lens look, f/11 deep focus, foreground element at frame edge for depth: [branch / railing / steam]. [Style anchor].
```

Motion version: one environmental system only — `Cloud shadows drift slowly across the valley floor. Locked camera. Nothing else moves.` Establishing shots are where static-camera instructions fail most; state the lock and the single moving system explicitly.

## Template 10 — Dialogue shot (native-audio models)

```text
Medium close-up, [IDENTITY BLOCK], seated [place], looking slightly off-camera left. [He/She] says in a [calm, tired / bright, quick] voice: [line, ≤10 words, no quotation marks on Veo-style surfaces — verify live; quotes on surfaces whose guide requires them]. SFX: [one effect]. Ambient noise: [room tone / street hum]. Locked camera. Mouth movement matches the words; no subtitles, no on-screen text.
```

Audio-first: lock the line before picture; one speaker per shot; split speeches across cuts/reactions (Guide 38). Dialogue syntax conflicts between vendor guides (colon vs quotes) — test your exact surface once with a throwaway line and record which form it obeyed. Silent models (Runway/Luma/Pika per Guide 35): generate picture only, add locked voice + lip-sync as a separate step.

## Template 11 — Repair prompt (one defect, one change)

```text
Change only [the right hand gripping the rail: five natural fingers, thumb on the near side, wrist aligned with the forearm]. Preserve [face, outfit, pose, camera angle, framing, light direction, background, colour grade] exactly. Match skin tone and shadow to the original. Do not add objects, text or logos.
```

This change/preserve split is the official edit pattern for instruction-edit models (OpenAI guide; Guide 37 edit grammar). Mask the defect plus context (wrist/jawline), not just the broken pixels. Same structural failure three times → redesign the shot (wider, less motion, split, remove hands/text/face from the generated part), do not re-roll.

## Worked example A — recurring fictional character, still → motion

Identity block: `[CHAR_v1] woman in her early 30s, athletic build, warm brown skin, strong jaw, dark brown eyes, black hair in a low ponytail parted on the left, small mole below her left eye, wearing a mustard-yellow raincoat over a white tee, silver hoop earring in left ear only.`

Still: `Medium shot of [CHAR_v1 block], right hand gripping a wet steel railing, harbour behind her right shoulder, fishing boats moored to her left, overcast daylight, large soft source overhead, muted colours, wet pavement reflections, 35mm lens look, f/5.6, eye-level, photorealistic, natural colour, plain readable composition.`

Motion (from approved still): `The subject turns her head slowly toward the boats and smiles once. Locked camera. The camera remains still. Raincoat hem drifts slightly in the wind. Slow and calm throughout.`

## Worked example B — product hero, first/last frame

First frame still: matte black ceramic mug, no logo, centred on pale oak table, soft window key from camera-left, plain warm-grey background, steam absent, 85mm, f/5.6. Last frame still: identical framing, steam rising, a hand entering from frame-right about to grip the handle. Prompt: `Start from the still mug with no steam and no hand, and move to steam rising with the hand about to grip the handle. Keep table, background, light direction and camera height unchanged. One motion only: steam begins and the hand enters slowly, stopping before contact.`

## Worked example C — dialogue beat, native audio

`Medium close-up, [CHAR_v1 block], seated at a kitchen table at night, single practical bulb above, pool of warm light on the table, background falls to near-black. She looks off-camera left and says in a tired, quiet voice: The last train already left. SFX: a mug set down on wood. Ambient noise: quiet room tone, faint rain on the window. Locked camera. No subtitles, no on-screen text.` (Dialogue punctuation per your surface's verified form — see Template 10.)

## Template QA checklist (before generating)

- [ ] Every `[bracket]` filled or deleted; identity block pasted verbatim, correct version.
- [ ] One subject action, one camera move, one environmental system; stillness stated for the rest.
- [ ] Camera line has verb + direction + quantity/endpoint; lighting line has source + direction + quality.
- [ ] Exact text quoted once, placement named; or text deliberately absent and tail says so positively.
- [ ] Tail matches the model family table; no SD syntax (`(word:1.3)`, negative piles) in FLUX/Runway/Veo prompts.
- [ ] References labelled by job (identity / outfit / style / room); hardest shot tested first, cheap tier first.
- [ ] Duration, aspect, resolution set for the deliverable (vertical first frame for 9:16, never crop wide).
- [ ] Log ready: shot ID, model+version+surface, prompt version, references, seed if any, cost estimate.

## Failure-code mapping (score every take; first repair per code)

| Code | Symptom in template terms | First repair |
|---|---|---|
| ID | Face/outfit drift, signature detail gone | Shorter clip, stronger reference, check identity block verbatim (Guide 37) |
| ANAT | Extra/fused fingers, crossed eyes | Template 11 inpaint one hand/eye at a time; re-stage hands simpler |
| PHYS | Melting, floating, wrong contact | First/last-frame pair (Template 5); reduce motion amplitude |
| CAM | Wrong/stacked camera move, drift | One move from the bank with quantity; state the lock explicitly |
| TEMP | Flicker, boiling, morphing texture | Shorter clip, cut before drift; temporal repair before upscale (Guide 38) |
| COMP | Wrong scale/position, left-right flip | Name positions in Template 3; check asymmetry register |
| ATTR | Colour on wrong object | Hex tied to the named object; remove competing colours |
| TEXT | Garbled lettering/logo | Quote exact text once, or blank surface + typeset in post |
| LIGHT | Light direction/colour shift | Repeat lighting line verbatim; same reference set every shot |
| AUDIO | Wrong line, lip-sync off, invented music | Shorter line, one speaker, verified dialogue syntax; state ambience |
| SEAM | Extension join pops | Re-anchor original references, overlap/cutaway, trust 1–2 links |

Reject outright if: face changes shape/age, fingers merge in a hero shot, objects melt, text crawls, signature detail disappears. Trimming to the clean seconds before drift is a valid save; shipping the drift is not.

## References

- Runway Gen-4 Video Prompting Guide (official): https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide
- Google Cloud, Ultimate prompting guide for Veo 3.1 (official): https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- Black Forest Labs FLUX.2 Prompting Guide (official): https://docs.bfl.ai/guides/prompting_guide_flux2
- OpenAI Image Prompting Guide (official): https://developers.openai.com/cookbook/examples/multimodal/image-gen-1.5-prompting_guide
- Internal deep guides: [06](06-ai-video-generation.md) · [35](35-ai-video-models-verified.md) · [36](36-ai-image-models-verified.md) · [37](37-ai-consistency-systems.md) · [38](38-ai-prompting-and-production.md)

## Confidence

Knows: template system assembled from Guides 06/35/36/37/38 plus the four official vendor guides above (Runway positive-phrasing/motion-first, Veo five-part formula and audio labels, FLUX.2 subject-first/no-negatives, OpenAI change-vs-preserve). Can execute: fill/translate/QA any template per model family, log failure codes, run the cheap-test ladder. Tested: stills-first workflow and cut-before-drift in production (Guides 06/38); these exact template wordings have not been batch-tested across models. Unverified — verify live: camera-quantity values as model guarantees, Kling/Wan and Seedance/Hailuo/Luma/Pika/Nano Banana negative pathways per surface, Veo dialogue punctuation (colon vs quotes conflicts between Google surfaces), Midjourney `--no` support per current version.
