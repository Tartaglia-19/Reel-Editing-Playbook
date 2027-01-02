# 06 · AI Video Generation — Workflow, Identity, Drift Control

> The winning pattern is never a single text-to-video prompt. It is:
> format → character bible → approved stills → image-to-video → edit that cuts before drift.
> This guide owns the *workflow*. Model versions/prices: [35 Video Models](35-ai-video-models-verified.md).
> Image models: [36](36-ai-image-models-verified.md). Identity systems (LoRA/adapters): [37 Consistency](37-ai-consistency-systems.md).
> Prompt theory, negatives, cost, QA: [38 Prompting & Production](38-ai-prompting-and-production.md).
> Copy-paste templates: [17 Prompt Library](17-prompt-library.md). Photoreal still animation: [51](51-photorealistic-image-to-video.md).
> Evidence labels: **[official]** vendor docs read for this guide · **[consensus]** repeated practitioner workflow ·
> **[heuristic]** working rule, not measured · **unverified/conflicting** = do not quote as fact. Snapshot: 2 January 2027; re-verify model surfaces live.

## Terminology (use these words precisely)

- **T2V** text-to-video: no visual anchor; the model invents identity, set and light every generation.
- **I2V** image-to-video: supplied still becomes (usually) frame one; prompt describes *change*, not appearance.
- **First/last frame (keyframe bridging):** two stills fix start and end states; model invents the path between.
- **Reference / ingredients / elements:** extra images (or video/audio) that bind identity, prop, set or style without being frame one.
- **V2V** video-to-video: existing footage is edited/restyled; source supplies performance, timing and camera.
- **Extension:** continue a clip from its last frames. **Drift:** slow identity/geometry change. **Flicker:** frame-to-frame texture boiling. Different diseases, different repairs.
- **Accepted second:** a generated second that survives the edit. The only cost unit that matters (below).

## Choose the mode by what must not change

| Mode | What it locks | What it leaves free | Use when | Avoid when |
|---|---|---|---|---|
| T2V | Nothing visual; words only | Face, set, light, framing | Exploration, faceless B-roll, abstract/mood shots, one-off scenes | Recurring character/product, exact composition, readable text/logo |
| I2V (first frame) | Composition, identity, light at t=0 | Everything after t=0 | Default production mode: approved still, one action | Still is flawed — motion amplifies flaws **[consensus]** |
| First + last frame | Both end states | The path between | Product reveal, transformation, camera move to a known framing, loop point | End states differ in light/scale/height — bridge melts |
| References/elements + prompt | Identity/prop/set across shots | Composition per shot | Series character, dialogue coverage, same product in new scenes | Reference set is inconsistent — it teaches the average of contradictions |
| V2V edit (Aleph/Modify class) | Performance, timing, camera of source | Surface appearance | Repair/restyle near-final footage, object removal, relight | Source motion itself is wrong; V2V preserves it |
| Extension | Continuity with previous clip | Identity over the join | One beat needs 2–7s more, same shot | Chaining many links to reach length; errors compound (Guide 38) |

Rule: **the more that must stay identical, the more of the shot you supply as pixels, not words** **[consensus]**.
Words describe categories; pixels specify instances. A face described is a new face every time; a face supplied is a starting point the model must depart from.

## The stills-first pipeline (step by step)

1. **Format first.** Pick a recognisable format (hook punch, POV, story text, product hero) before prompts. Format decides shot lengths and where the face must read.
2. **Character bible.** Fixed traits that never change: age band, face shape, hair (colour/length/parting/texture), skin tone, outfit item by item, accessories, one signature detail, default lighting. Version it (`CHAR_v3`); paste the identity block **word for word** into every still prompt (Guide 37 spec, Guide 17 Template 2).
3. **Character sheet.** Front 0°, three-quarter ~45°, profile 90°, back 180°, same scale/ground line, plus expression sheet (4 minimum, 8 for production) and one large neutral close-up — that close-up is the primary identity reference.
4. **Scenario as beats.** 2–3s shots, not a novel. Shot list with timed action beats; test the hardest shot first (hands, dialogue, interaction, big camera move) before generating the easy ones (Guide 38).
5. **Stills before video.** Generate each shot's first frame from the sheet/references. Approve stills like a contract: if you would not post it as a photograph, do not animate it (Guide 51). Fixing a face in an image is cheap; in video it is a re-roll.
6. **Animatic.** Approved stills at planned durations + locked voice/music. If it fails as stills, video will not save it.
7. **Animate approved stills.** I2V, one action per clip (below). Default clip 2–5s for faces; longer only with bound references and low motion (model ceilings in Guide 35 are maxima, not usable face durations).
8. **Chain deliberately.** Last frame of clip A → first frame of clip B only when continuity must be seamless; otherwise branch each shot from the approved master references — repeated chaining compounds drift (Guide 37).
9. **Drift check before editing.** Sample ≥5 frames per clip (start, 25%, 50%, 75%, end), all shots side by side, phone-size and 100%. Log failure codes (taxonomy below).
10. **Edit to protect identity.** Cut before drift, cover with detail cutaways, finish (grain/colour/sound) last — finishing cannot save a morphing face.

## Prompt craft per mode (translate, never copy across models)

- **T2V:** full scene sentence — cinematography + subject + action + context + style/ambiance is Google's published Veo 3.1 formula **[official]**; Kling's published core is subject + movement + scene, camera/light/atmosphere optional **[official, via Kling quickstart summaries]**. Director/DP/film-stock/lens tokens beat filler ("cinematic, 8k, beautiful"). Device-based looks (balcony phone, GoPro, broadcast telephoto) and natural colour read more real than CGI vocabulary.
- **I2V:** prompt only what changes. Runway's Gen-4 guide: re-describing the input image in detail can reduce motion or produce odd results; refer to subjects in general terms ("the subject") **[official]**. Kling's I2V formula is subject + movement, background + movement — the image already supplies the scene **[official]**. Veo guidance is the same: prompt for motion, redundant description confuses **[official/secondary]**.
- **References:** name each file's job in the sentence next to its tag — "@Image1 locks face and coat; @Image2 is the café; ignore its backdrop." Unlabelled references get averaged (Seedance/Kling practice, Guide 35).
- **V2V:** verb + target + desired result + preservation constraint ("Remove the red scooter. Keep cobblestones, café, awning and morning light exactly as they are.") **[official, Runway Aleph]**. Approve the edited keyframe still before rendering the clip.
- **Negative prompts:** check the pathway first (Guide 38 table). Runway Gen-4/4.5: unsupported, negative phrasing can backfire — write the positive opposite ("locked camera", not "no camera movement") **[official]**. Veo: specific exclusions in prose ("desolate landscape with no buildings") **[official]**; a dedicated `negativePrompt` field exists only on some surfaces — verify yours.
- **Timestamps:** Veo 3.1 supports `[00:00-00:02]` segment prompting for multi-shot in one generation **[official]**; Kling multi-shot uses numbered shots with durations summing to total **[official]**. Timestamp syntax is model-specific, not portable.
- Second-by-second beats, weight at the start, show don't tell, final-image rule: end the prompt on the concrete final state you could draw as a still.

## The one-motion rule

A shot has three layers — **camera, subject, atmosphere**. Move one layer strongly; declare the others explicitly static ("camera locked, background static") **[consensus]**. Stillness must be written out; unspecified movement is what the model invents.
Budget per 4–8s clip: **1 subject action + 1 camera move + 1 environmental system** (Guide 38). Two stacked camera moves blend into a wobble; render a second clip and cut.
Motion prompt, four sentences in order:
1. Subject motion, anchored to something visible ("she lifts the cup already in her right hand").
2. One camera move with speed and endpoint.
3. Secondary physics: one or two small reactions (hair/fabric drift, steam, ripples, light flicker).
4. Pacing + continuity: tempo over the whole clip, and what must stay identical.

```
Subject: [one small, natural action with a clear start and end]
Environment: [one ambient movement]
Camera: [locked / slow push-in 15% / slight handheld drift]
Mood: [calm, slow / quick, bright]
Keep: face, outfit and background geometry consistent; natural movement
```
(Copy-paste versions per model family: Guide 17, Template 4. Constraint tails differ — do not reuse a Runway tail on Veo/Kling.)

## Camera vocabulary with quantities

Physical verbs + direction + quantity + endpoint, not mood words. Quantities are **[heuristic]** starting points for a 4–8s clip; verify against your model's response and log what it actually did.
- Not "cinematic epic motion" → "slow dolly in, subject grows ~15% by the end, no lateral drift."
- Not "beautiful sweeping camera" → "slow pan right, ~30°, constant rate, subject same scale."
- **Push-in:** forward on a straight axis; subject scales up steadily. **Pull-back:** retreat on axis; subject shrinks to ~half starting size for a reveal.
- **Pan/tilt:** rotation only, scale and focus unchanged. **Arc/orbit:** state degrees and landing ("90° arc ending on her left profile"); Google's own first/last example is a 180° arc **[official]** — treat >90° as high-risk for faces **[heuristic]**.
- **Tracking:** camera translates with subject, distance held; name side ("tracks alongside from the left").
- **Crane:** start height → end height + what is revealed. **Handheld:** "subtle handheld micro-shake, framing held" — unquantified handheld becomes seasickness.
- **Locked-off** is a camera instruction, not an absence of one; write it, and still expect micro-drift.
- Specify axis, rate and what stays still. Lens tokens are correlations, not simulation: 35mm environmental, 50mm neutral, 85mm portrait compression (Guide 38).

## Identity binding by model (workflow consequences; full matrix Guide 35)

Text-only identity drifts fast; a bound reference is the single biggest anti-drift lever **[consensus]**. Corrections to earlier versions of this guide are marked †.

| Model | Identity feature | Settings that matter |
|---|---|---|
| Kling 3.0/Omni (4.0 flagship) | Element Library + Bind Subject | Element = 2–4 images (1 main front-facing + 1–3 supplementary angles) or character video; voice can bind to the element **[official]**. Bind up to 3 elements in start/start+end generation (3.0) **[official]**; creating an element does not attach it — check the binding/`@name` tag before generating. Newer Omni limits (≤7 elements, ≤15 assets) reported in Guide 35 — verify surface. |
| Google Veo 3.1 | Ingredients to Video | ≤3 reference images † (not 3–4): spend them on front close-up, three-quarter waist-up, full-body signature outfit. 4/6/8s clips; references/1080p/4K force 8s; extension drops to 720p (Guide 35). Reuse the exact same ingredients every shot; name each ingredient's role in the prompt **[official]**. |
| Runway Gen-4.5 | Approved first frame † | No documented reference/ingredients, first+last or native audio for Gen-4.5 (Guide 35) — earlier "References with @name tag" advice belongs to Gen-4-era stills workflows; do not plan Gen-4.5 identity on it. Identity = approved I2V first frame, 2–10s, positive phrasing only. Aleph 2.0 is the V2V editor (≤30s, ≤5 keyframes) **[official/secondary]**. |
| Seedance 2.5/2.6 | Multimodal `@Image/@Video/@Audio` references | Flagship reference counts are large (Guide 35) but each file needs a declared job; first/last mode cannot mix with multimodal references on the BytePlus API (reported). Reference-video seconds are billed. |
| MiniMax Hailuo H3 | Reference image/video/audio | ≤9 images, ≤3 videos, ≤3 audio, ≤12 files total; first/last and reference modes mutually exclusive (Guide 35). |
| Luma Ray3.2 | Keyframes + Modify | Multi-keyframe direction and V2V Modify; silent generation. Character-reference claims from Ray3-era guides: verify on current surface before relying. |
| Pika 2.5 | Pikaframes/Pikascenes | 2–5 keyframes chained (~25s reported, unverified); lip-sync is a separate feature/cost. Verify current routing in-app (Guide 35). |

Canonical reference spec: front-facing or slight three-quarter, neutral expression, even daylight, plain background, ≥1024×1024. Generate once, never regenerate casually. Bind secondary characters too, or the secondary face drifts first. Add 3+ specific identity markers in prompt text (hair, age band, clothing, distinctive feature) on top of the bound reference — text supports the reference, never replaces it.
Folklore to retire: "off-angle reference drops consistency ~30%", "~95% consistency from one reference" — direction plausible, numbers unmeasured (Guide 37). Some models reject real-person reference photos while accepting AI-generated faces; faceless references pass most reliably — check the model's likeness policy before designing around a real face, and get written consent for any real person's likeness/voice (Guide 38).

## Consistent stills (summary; detail in Guide 36)

Earlier Midjourney/FLUX parameter tables in this guide aged out: Guide 36 (2 Jan 2027 snapshot) lists Midjourney V9 and FLUX 3.1 Image as current and flags `--cref`-era workflows as retired. Do not copy old `--cref/--oref/--cw` recipes from memory — read Guide 36 for the current dial per model, then apply the workflow rule that survives version changes: **lock style/colour/lighting layers word-for-word, vary only subject and composition, attach the identical reference stack every generation, pin a seed to remove one variable** (seed is not identity, Guide 37).

## First/last-frame chaining

Maximum control mode: two stills, model bridges them. The stills must match in location, light direction, subject scale and camera height, or the bridge melts. Generate the end frame by editing the start frame (same set/light) rather than prompting a fresh scene **[consensus]**; Google's workflow generates both frames with an image model, then describes only the transition **[official]**.
Prompt structure, three parts:
1. "Start from [concrete first-frame picture] and move to [concrete last-frame picture]."
2. Invariants: "Keep [objects/light/camera] unchanged."
3. One motion: one camera move OR one subject action, never both, never a new scene/person/second action in the middle.
Name direction and landing ("the lid opens smoothly once and stops"). Check the seam frame by frame: starts on frame one, lands on last frame, no duplicated objects or direction flips. If the landing drifts, shorten or slow the action; if the seam pops, align the next clip's first frame and cut mid-action, where motion hides the join.
Chaining A→B→C: trust 1–2 links, then cut or re-anchor to master references; compare link N against frame 1, not only against link N−1 (Guide 38). Export the last *clean, sharp* frame losslessly; a motion-blurred or compressed seam frame poisons the next generation.

## Temporal consistency: why it breaks

- A video model must keep face, texture, light and geometry stable across dozens of frames; small frame-to-frame differences read as flicker, and errors fed back into later frames compound into drift (exposure bias / forgetting in the research literature) **[study, summarised in references]**.
- **Flicker** (high-frequency, texture boiling) and **drift** (low-frequency, identity walking away) have different causes; a fix for one can worsen the other. Per-frame image fixes (face restore, img2img detailer) typically trade drift for flicker (Guide 37).
- Occlusion is an identity reset: face turns away, hand crosses face, subject exits and re-enters — what returns is re-invented. Plan face-critical beats front-facing and short.
- Motion amplitude is the throttle: running, fast camera, big gestures and contact (hands on objects/people) spike drift. Head rotation under ~40° per 5s face clip is a **[heuristic]**, not a measured threshold (Guide 38).
- Text, logos, patterns, mirrors, counting and left/right relations are structural weak zones across models; keep them out of the generated layer or fix lettering in post (Guide 38 case studies).

## Drift diagnosis and repair (first repair per symptom)

| Symptom | Likely cause | First repair |
|---|---|---|
| Fine at 2s, drifting by 5s | Clip longer than coherence window for that motion | Shorten, stitch with a cutaway; do not re-roll the long version |
| Drift spikes in high action | Motion amplitude too high | Drop motion strength one notch; lowest preset that still moves; split action across clips |
| Face changes after turn/occlusion | Identity re-invented on reappearance | Keep face front-facing; bind element/reference; cut on the turn |
| Secondary character morphs first | Only lead was bound | Bind every important character/prop |
| Background breathes, furniture slides | Camera + subject + atmosphere all moving | Lock camera in words; one environmental system only |
| Texture boils, edges shimmer | Flicker: fine pattern/text/lace in still | Simplify still (remove fine pattern/small text); temporal denoise/de-flicker before upscale (Guide 38 order) |
| Hands merge/gain fingers at contact | Contact physics + small hand scale | Wider shot, hands larger in frame, shorter contact, or cutaway; fix hands in the still first |
| Seam pops between chained clips | Seam frame blurred/compressed or light shifted | Lossless clean frame, re-anchor references, cut mid-action |
| Wrong object colour / attribute swaps | Competing details, unlabelled references | Remove competing detail; label each reference's job; one variable per iteration |
| Same structural failure 3× | Shot design exceeds model | Redesign: wider, less motion, split, still + edit move, real footage/V2V. Stop re-rolling (Guide 38 stop rule) |

Repair ladder, cheapest first: **trim → cutaway → shorten/split → lower motion → stronger reference/first+last → V2V repair of the near-final clip → redesign**. Upscaling/interpolation is last; it sharpens defects (Guide 09/38).

## Editing generated clips (cut before drift)

- Generate 1–2s handles beyond the planned cut; plan ~1.5× finished length before rejects (Guide 38). The usable part of a take is usually its first, calmest seconds.
- Find the exact frame where failure starts; cut 2–4 frames before it **[heuristic]** and cover with a detail cutaway (hands, object, reaction, environment) generated or shot separately.
- Cut on action, not on stillness: a join mid-gesture hides geometry change; a join on a held face advertises it.
- Keep one voice/look per character across cuts; unify with colour/grain/sound in post rather than regenerating matching clips.
- Reject a take outright if: face changes shape/age/features at any point; fingers gain/lose/merge; objects melt into each other; text/patterns crawl; motion speed changes for no reason; the signature detail disappears. Score with the Guide 38 rubric (any critical failure rejects regardless of total).

## Audio and lip-sync

- **Native-audio models** (Veo/Omni, Kling, Seedance, MiniMax H3 per Guide 35): dialogue, SFX and ambience in one pass, lip-sync inherent — but re-dubbing means regenerating picture. Veo syntax **[official]**: dialogue in quotation marks attributed to a speaker; `SFX:` label for effects; `Ambient noise:` for background. Conflicting secondary guidance says colon-style speech (`She says: …`) avoids on-screen text rendering — **unverified**; test both on your surface and log it.
- Keep lines short: one speaker, ≤~10 words per shot **[consensus]**; split speeches across cuts/reactions. Name the speaker by visible description when two people are in frame. Frame medium/close for visible lip-sync; wide shots read as voice-over.
- **Silent models** (Runway Gen-4.5, Luma Ray3.2, Pika 2.5): audio is a separate step and cost — locked TTS/voice track + lip-sync tool, or recorded voice. Advantage: picture and voice iterate independently.
- Audio-first for dialogue: lock the line and voice before picture; one locked voice per character in a voice bible (source/rights, voice ID, clean 6–10s reference, settings) (Guide 38).
- Verify spoken lines with speech-to-text; models mumble, swap words and invent languages. Keep the model's ambience when it fits; replace music beds in post where rights/quality matter.
- Align dialogue with WSOLA time-stretch rather than regenerating for small timing fixes; consent gate for any face/voice clone.

## Cost per accepted second

```
cost per accepted second = (price per generated second × clip duration × takes) ÷ usable seconds kept
```
Worked example (illustrative; re-verify prices in Guide 35): 5s at $0.12/s, 3 takes, 4s usable → **$0.45 per finished second**, not $0.12. Brand-scale keep-rates can be ~1-in-20 or far worse (Guide 38 case studies); restraint (approved still, one action, short clip) is how a solo creator beats those odds.
Cheap-test ladder: shot list → still approved → low-res/short draft → cheap tier (Lite/Fast/Turbo) for blocking → ≤3 serious takes per shot → hero render → post only on winners. Log every generation (model, version, surface, prompt, references, seed, duration, cost, failure code, decision) or the keep-rate is a guess. Compare seconds bought, not plan price; track credit expiry; reference-video inputs and 4K can multiply per-second cost (Guide 35).

## Failure taxonomy (score every take)

Codes align with Guide 38/17 so logs stay comparable across guides:
- **ID** identity drift · **ANAT** anatomy (hands/face/teeth) · **PHYS** contact/melting/weight · **CAM** wrong camera move · **TEMP** flicker/morph · **COMP** scale/position/framing · **ATTR** wrong-object colour/attribute swap · **TEXT** garbled text/logo · **LIGHT** light/colour shift · **AUDIO** dialogue/lip-sync/voice · **SEAM** extension/chain join.
Log: shot ID, code, first bad frame/time, repair attempted, outcome. A failure without a timestamp is an opinion; with one, it is an edit point.

## Disclosure and provenance

- Universal test: could a viewer mistake it for real footage/voice? Label it. Stylised animation, filters, colour fixes and script help generally need no label (Guide 38).
- Meta (Instagram/Facebook/Threads): photorealistic video + realistic audio require the AI label; Dec 2026 sources say realistic AI images now also require it and detected unlabelled realistic AI can lose recommendation eligibility — **conflicting with earlier help checks; verify in-app** (Guide 38).
- YouTube: disclose realistic synthetic/altered content at upload (Studio → Attributes → AI use); auto-labelling from C2PA/detection reported; disclosure alone is stated not to hurt recommendations/monetisation; repeated non-disclosure risks Partner Programme suspension (secondary summaries, Guide 38).
- Provenance stack: signed C2PA metadata + invisible watermark (Veo output is SynthID-marked **[official]**) + visible label + caption line. Metadata strips easily on re-upload: keep the original generated file, do not strip metadata on export.
- Likeness/voice: own face/voice or written consent covering media/term/languages/replica use. Tool terms are not copyright; prompts alone do not create it (Guide 38). Keep prompts, stills, selection logs and licences.

## Advanced techniques

- **Multi-shot in one generation** (Veo timestamp prompting, Kling custom multi-shot): fewer seams, but one failure poisons the whole clip and per-shot repair is impossible. Use for dialogue coverage with bound references; keep single-shot clips for hero moments.
- **Keyframe ladders:** >2 keyframes (Kling ≤10, Luma multi-keyframe, Pika 2–5) turn one generation into a directed sequence; each added keyframe is another state the path must hit — space them at action beats, not evenly.
- **Motion reference video:** supply a clip for camera/action rhythm and a still for identity (Seedance/Kling/MiniMax reference modes); declare which file controls what, trim reference video to the exact beat (it may be billed per second).
- **V2V as repair, not just restyle:** generate freely, then Aleph/Modify-class edit to remove the one wrong object, fix wardrobe, relight — preserving the performance you already approved. Edit one frame first, pin it as keyframe, approve, then render **[official workflow]**.
- **Hybrid truth:** real footage or a 3D/engine backdrop holds geometry; the model fills appearance. For exact product/text, composite lettering in post instead of generating it.
- **Loop design:** last frame = first frame (or its edit) with one cyclic ambient motion (steam, water, light) loops cleaner than a subject action that must reset.

## Worked example: one 12s recurring-character scene

Brief: same fictional character, café, one line, vertical 9:16. Three clips, not one 12s generation.
1. **Shot A (0–4s, establishing):** approved still (character at window table, cup in right hand) → I2V. Subject: "she lifts the cup and takes one sip, then lowers it." Camera: "locked off." Atmosphere: "steam rises; rain streaks the window." No dialogue — identity establishes silently.
2. **Shot B (4–9s, dialogue):** bound reference/ingredients (front close-up + three-quarter + outfit) or a closer approved still → native-audio model. One line, ≤10 words, speaker named by description, medium close-up for lip-sync. Camera: "slow push-in, subject grows ~10%." Hands stay below frame — no hand-face contact during the line.
3. **Shot C (9–12s, button):** first/last pair edited from one still (cup full → cup empty, same light/scale) or a detail cutaway of the cup set down. Cut on the set-down action; end state is the loop/poster frame.
Log per clip: takes, usable seconds, failure codes with first-bad-frame, cost. If Shot B fails ID/AUDIO 3×, redesign (voice-over on Shot A framing, line split across A/C) instead of a fourth identical roll. Templates for each shot type: Guide 17 (Templates 4, 5, 10).

## Mistakes (each one seen in production logs)

- Animating an unapproved still and hoping motion hides its flaws.
- Prompting the picture again in I2V instead of prompting what changes (reduces motion on Runway/Kling-class models).
- Five actions, two camera moves and a weather change in 5s; close-up dialogue + hand contact + mirror in one shot.
- Chaining extensions to reach length; quoting a model's maximum duration/resolution as its usable face duration.
- Fixing drift with per-frame face restoration (flicker + a different person, smoothly).
- Copying prompt syntax, negative lists or weighting across model families; magic words as a strategy.
- Budgeting sticker price per second with no keep-rate; re-rolling past the 3-take cap instead of redesigning.
- Posting realistic AI without the platform label because "the metadata will handle it."

## Confidence

- **Knows:** mode selection (T2V/I2V/first+last/references/V2V/extension), stills-first pipeline, one-motion rule, camera quantities as heuristics, identity binding per current model family, drift-vs-flicker diagnosis, repair ladder, audio routes, cost-per-accepted-second, failure taxonomy, disclosure routes (flagged where secondary/conflicting).
- **Can execute:** shot breakdown into beats, character bible/sheet spec, motion-prompt writing per mode, first/last pairing, drift-check sampling, cut-before-drift editing, generation logging and keep-rate costing.
- **Tested:** stills-first + cut-before-drift in production (Guides 38/51). Not yet tested as a scored set: the Guide 51 three-clip assignment and a bound-element multi-shot dialogue scene end-to-end — until those pass, amplitude/quantity numbers here stay **[heuristic]**.
- **Unverified/conflicting flags in this guide:** Veo dialogue colon-vs-quotes syntax; Pika chained duration (~25s) and fps; Luma character-reference availability on Ray3.2; Kling 4.x element/asset limits and 4K/HDR (Guide 35); Meta realistic-image label scope; any exact consistency percentage.

## References

- Google Cloud, Ultimate prompting guide for Veo 3.1 (official): https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- Kling Element Library user guide (official): https://kling.ai/quickstart/klingai-element-library-3-user-guide
- Runway Gen-4 video prompting guide (official, via Guide 51): https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide
- Runway Aleph 2.0 video-to-video (official dev guide): https://dev.runway.com/learn/edit-and-finish-video-api
- Temporal consistency research summary (secondary, sources checked Nov 2026): https://www.soundverse.ai/blog/article/why-temporal-consistency-challenge-ai-video-generation
- Companion guides: [35 Video Models](35-ai-video-models-verified.md) · [36 Image Models](36-ai-image-models-verified.md) · [37 Consistency](37-ai-consistency-systems.md) · [38 Prompting & Production](38-ai-prompting-and-production.md) · [17 Prompt Library](17-prompt-library.md) · [51 Photorealistic I2V](51-photorealistic-image-to-video.md)
