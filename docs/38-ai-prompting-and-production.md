# AI Prompting, Workflows and Production (Stage 5 bulk, 2027-01-01)

> Evidence hierarchy: vendor docs/architecture/controlled metrics > repeated practitioner workflows with settings > folklore (magic words, universal negative lists, exact token-attention percentages). Central finding: **prompting rules do not transfer cleanly between models.** Translate per model, every time.

## Prompt decomposition

Structure: **Subject + attributes + action + environment + camera + lighting + style/medium + constraints**; for video separate **identity | subject action | camera action | environment motion | lighting | style | audio | duration**. Concrete nouns bind; "beautiful/epic/cinematic" do not.

Vendor shapes differ (documented): FLUX.2 Subject+Action+Style+Context, 10–30 words exploration / 30–80 usual / 80+ complex only. Kling T2V 60–100 words; Kling I2V only 15–40 words (image already supplies identity/scene). Runway "[Camera] shot of [subject] [action] in [environment]", one element added at a time. Veo allows cinematography first.

Text-encoder limits explain eras: SD1.5/SDXL CLIP 77-token window (75 usable) — tag piles truncate. SD3/FLUX CLIP+T5-XXL (256 tokens SD3/Schnell, 512 Dev) understand sentences/spatial relations — natural language wins. Never copy CLIP tag piles into FLUX/Veo/Runway/Kling. Folklore: "first 20% of tokens gets X% attention" — front-load the subject, ignore invented percentages.

Same shot, three correct rewrites (rainy night market): Runway gets camera+subject+scene; Kling I2V gets only motion+camera (still already shows her); FLUX still gets full scene+lens+light. The skill is removing information the model already has.

## Negative prompts: check the pathway first

Mechanism: negative prompt replaces the unconditional term in classifier-free guidance — it moves the guidance vector, it is not an exclusion list. CFG behaviour: 1 plain, 3–8 image sweet spot, 10–20 adherence with saturation/artefacts.

| Model | Negative prompt |
|---|---|
| SD1.5/SDXL | Supported, useful |
| FLUX.1 Dev / Schnell | No normal pathway / effectively none |
| FLUX.2/3.x, Runway Gen-4/4.5 | Unsupported — negative phrasing can backfire; write the positive opposite |
| Kling, Wan | Dedicated field in some versions/surfaces — check exact surface |
| Veo | `negativePrompt` on some enterprise surfaces only |
| Midjourney `--no` | Exclusion concepts, not an SD negative |

Conversion rule: "no blur, no people, no camera movement" → "sharp focus throughout, empty street, locked camera". Where supported: short defect-specific terms only; 80-word copied lists distort anatomy/colour and hide the real problem (pose/framing/motion).

## Weighting syntax is model-specific

SD/ComfyUI: `(red coat)` ×1.1, `((…))` ×1.21, `(red coat:1.3)` explicit; `[…]` ×0.91 in A1111 but plain text in ComfyUI; nesting multiplies in A1111, inner replaces outer in ComfyUI. Working range 1.1–1.3 correction, 1.4–1.6 strong, >1.8 means prompt/model/reference is wrong, 0.6–0.9 de-emphasis.
Midjourney: `::` weights are V6.1-and-earlier; current dials `--s 0–1000` (100), `--c 0–100` (0), `--iw 0–3` (1), `--sref/--sw 0–1000` (100) — see Guide 36 for removals.
FLUX/Runway/Kling/Veo: no parenthesis weighting. Emphasis = early subject, verbatim identity block, references, removing competing details, dedicated controls. `(beautiful woman:1.5)` in Veo is imported folklore.

## Camera, lens, lighting specification

Specify shot size, angle, movement, speed+endpoint ("slow 15-degree arc ending on three-quarter profile"). One camera move per segment; a locked camera must be written explicitly and still drifts. Lens tokens are learned correlations, not physical simulation: 14–24mm expansive, 35mm environmental, 50mm neutral, 85mm portrait compression, 100mm macro, 135–200mm flattened layers; f/1.4–2.8 shallow, f/5.6–8 legible, f/11–16 deep. Lighting: source + direction + quality + colour + contrast + time/weather ("key from large window camera-left, soft shadows, cool fill, warm practical behind right shoulder, low-key, dust in light"). Kelvin numbers help some image models; direction/source matter more. Weak as primary instructions: `8K masterpiece ultra-detailed`, camera-brand worship, `shot on IMAX` for a phone close-up, stacked directors/film stocks.

## Motion grammar

**Initial state → one action → visible result**, with body part, direction, speed, amplitude, contact, end state, and what stays still. Reliable budget per 4–8s clip: 1 subject action + 1 camera move + 1 environmental system. Timestamp beats (0–2s/2–5s/5–8s) are model-specific, not universal. Motion strength: low for faces/dialogue/logos/hand contact, medium walking/gesture, high abstract/action. Head rotation under ~40° per 5s face clip is a heuristic, not a measured threshold.

Consistency strength order: repeated text < same seed < style reference < character reference < approved first frame < first+last frame < multiple references/elements < trained LoRA. Spatial relations must be explicit ("red cup on table to her left, window behind right shoulder, no other people") and still fail on left/right reversal, counting, occlusion, mirrors, text — use references/depth/pose control when accuracy matters.

## Iterative prompting and failure analysis

One variable at a time (same model/seed/reference/duration; change subject OR camera OR amplitude OR lighting OR weight). Log every generation: shot ID, model+version+surface, date, prompt version, negative, reference IDs, seed, duration/fps/resolution, guidance/motion/reference weights, cost, score, failure codes, decision.

Failure codes: ID drift, ANAT anatomy, PHYS contact/melting, CAM wrong move, TEMP flicker/morph, COMP scale/position, ATTR wrong-object colour, TEXT garble, LIGHT shift, AUDIO dialogue/lip-sync, SEAM extension join. Each has a first repair (Guide 37 table + inpaint/V2V below).
**Stop rule:** cap ~3 serious takes per shot in exploration. Same structural failure 3× → redesign the shot (wider, less motion, split, still+edit move, real footage/V2V, remove hands/text/face from generated part). Do not re-roll.

## Video-to-video, inpaint, outpaint, extension

V2V prompt grammar: **verb + target + desired result + preservation constraint** ("Replace paper cup with matte black mug. Keep hand position, camera movement, background unchanged."). Do not re-describe the scene. Approve the edited keyframe still before rendering the clip. Open-workflow denoise strength: 0.15–0.30 subtle, 0.40–0.60 layout survives/materials reinterpreted, 0.70–0.85 heavy, 0.85+ new generation. Per-frame img2img flickers; use video-aware models or keyframe propagation.

Inpaint: describe the result, not the removal ("empty wet pavement", not "remove the man"); dilate mask over shadow/reflection; feather 4–8px small / 12–24px usual / 32px+ soft; crop-and-stitch faces/hands at model resolution; denoise 0.2–0.4 cleanup, 0.5–0.7 change, 0.8–1.0 replacement.
Outpaint: extend 25–30% per pass, prompt the new area, hold horizon/perspective/light/scale; 16:9→9:16 invention is major — crop/reframe may be honester and cheaper.
Extension: errors compound (exposure bias); trust 1–2 links then cut. Export last *clean sharp* frame lossless, re-anchor original references every link, keep core prompt identical, compare against frame 1 not just previous link, hide seams with overlap/speed ramp/cutaway.

## Upscale and interpolation order

Quality-first: generate native → select/repair take → temporal denoise/de-flicker/colour stabilise → temporal-aware upscale of real frames → RIFE/FILM interpolation if higher fps truly needed → grade/grain/sharpen → encode once. Rationale: interpolate from cleanest real frames; per-frame image upscaling flickers. Compute trade-off is real (interpolate-first is cheaper) — use it for previews only. Do not auto-convert 24fps to 60fps (soap-opera motion, warping). 2× upscale safer than 4×. Grain after upscale/interpolation. Upscaling cannot fix a wrong face/logo/hand — repair first or defects get sharper.

## Cost planning and cheap-test ladder

Budget **cost per accepted second** = price/s × duration × takes ÷ usable fraction. Example: 5s at $0.12/s, 3 takes, 4s usable → $0.45/finished second, not $0.12. Keep-rates: Kalshi 30s Veo ad (June 2025) 300–400 generations → 15 usable clips (~4–5%), prompting under $2,000 (compute only, creator fee undisclosed). Coca-Cola 2025: ~100 people, 5 specialists sorting 70,000+ clips in ~30 days — AI compresses shoot logistics/versioning, not headcount, selection labour or post. Quote keep-rate in any cost claim. Still ≈5¢ vs 5s 720p video 35¢–$1.16 (Dec 2026 snapshot) is why stills-first economics work.

Ladder: shot list → still keyframe approved → low-res/short draft (480p/720p, no audio if untested) → cheap tier (Lite/Fast/Turbo) for blocking → 3-take cap → hero render → post only on winners. Generate 1–2s handles per shot, plan ~1.5× finished length before rejects. Track credit expiry; compare seconds bought, not plan price.

## Professional workflow (case-study pattern)

One-sentence story with deadline → look/style frame → character sheets → storyboard stills every shot → animatic (stills at planned lengths + locked voice) → animate only approved stills → edit/colour/sound. Widest/master still first (fixes geography/light, reference for later stills). One subject per reference, neutral light, label each reference's job. Test hardest shots first (hands/dialogue/interaction/camera move). ≤3 candidates per shot in branded work; kill criteria = invented logos, off-palette light; client approves stills before video spend. Avoid model failure zones in brand work: readable logos (fix lettering in post, as Coca-Cola did), realistic crowds, hand-product contact, small-prop continuity. Conventional post (compositing, lettering, colour unification, licensed/recorded sound) is part of the pipeline, not failure. If it fails as stills/animatic, video will not save it.

## Dialogue, voice, lip-sync

Audio-first: lock dialogue before picture. One locked voice per character in a voice bible (label, source/rights, voice ID, verbatim one-sentence voice line, clean 6–10s reference clip, model version+settings). Native-audio models: one speaker, ≤~10 words per shot, split speeches across cuts/reactions. TTS: <~30 words/~15s per speech, punctuation does acting, ≤1 audio tag per line, generate 3 takes (nondeterministic), export WAV, log settings. Two routes: native audio (lip-sync inherent, re-dub = regenerate picture) vs voice track + lip-sync (draft audio locks timing, clean TTS overlaid in edit). Lip-sync tool choice by job (re-sync existing footage / avatar / still animation / phone social); no independent blind accuracy benchmark found — test profile angles, hands near mouth, fast speech, multi-face, singing before committing. Consent gate for any face/voice clone.

## Disclosure, provenance, rights (verify in-app; secondary summaries Dec 2026)

Universal test: could a viewer mistake it for real footage/voice? Label. Stylised animation/filters/colour fixes/script help generally need no label.
- Meta (Instagram/Facebook/Threads): photorealistic video + realistic audio require "Add AI label"; Dec 2026 sources say realistic AI images now also require it and detected unlabelled realistic AI loses recommendation eligibility — conflicts with Nov 2026 help checks, verify in-app. AI-person accounts disclose on profile.
- YouTube: disclose realistic synthetic/altered at upload (Studio → Attributes → AI use); auto-labelling from C2PA/detection reported since 27 May 2026; disclosure alone stated not to hurt recommendations/monetisation; repeated non-disclosure risks Partner Programme suspension.
- EU AI Act Art. 50 applies since 2 Aug 2026: providers mark synthetic media machine-readable; deployers disclose deepfakes (softened for art/satire/fiction, not removed); penalties to €15m/3% turnover.
- India IT Rules Amendment 2026 (in force 20 Feb 2026): Synthetically Generated Information must be prominently labelled with permanent metadata/provenance where feasible; platforms ask uploader declaration; takedown clocks 3h court/govt, 2h intimate imagery. Creator step: declare + label.
- Provenance stack: signed C2PA metadata + invisible watermark (e.g. SynthID) + visible label. Metadata is easily stripped on re-upload; keep original generated file, do not strip metadata on export, add visible label + caption line. Single provenance check = evidence, not proof.
- Copyright (US guidance 2023 + Jan 2025 report): prompts alone do not create copyright; protection covers human-authored material, creative selection/arrangement, modifications. Keep prompts/stills/selection logs/edit project/licences/consents. Tool terms ≠ copyright. Output similarity can still infringe trademark/character rights; style alone generally not copyrightable.
- Likeness/voice: no US federal publicity law yet (NO FAKES not enacted as of Dec 2026); state patchwork (Tennessee ELVIS Act, California replica-consent rules, NY synthetic-performer ad disclosure). Rule: own face/voice or written consent covering media/term/languages/replica use/revocation/payment. Parody is not a blanket shield for monetised ads/reels.

## Open-source local generation: hardware reality

| Model | Licence | Floor | Reality |
|---|---|---|---|
| Wan 2.2 TI2V-5B | Apache 2.0 | ≥24GB official, 720p 5s <9min on 4090 | ComfyUI offload fits 8GB; 12–16GB quantised 720p |
| Wan 2.2 A14B | Apache 2.0 | ≥80GB official runner | FP8/GGUF + blockswap on 12–24GB, slow; ~60GB peak ComfyUI FP8 720p |
| HunyuanVideo 1.5 (8.3B) | Tencent licence | ~14GB with offload, Linux/NVIDIA | Community 6GB builds; do not confuse with 13B original |
| LTX-2.x (19–22B, native audio) | LTX licence | 32GB VRAM + 32GB RAM (2.5) | FP8 distilled 24GB; 12GB run peaked 45GB system RAM |
| FramePack | — | 6GB VRAM | Lightest long I2V |

System RAM is the hidden requirement: 32GB minimum, 64GB comfortable for 14B on 12–24GB cards; offload trades VRAM for RAM + speed. Tiers: 8GB painful iteration, 24GB real 720p start, 48–96GB full precision or rent. **CPU-only: nothing practical** for current video models (text encoding alone ~32–40min CPU in one report; sampling is hours-class — estimate, unmeasured). Phone: cloud generation + on-phone edit. ComfyUI is the common front end; timings are overwhelmingly NVIDIA.

## Emerging: world models, real-time, Gaussian splatting

World models: interactive video (Genie 3: 720p@24fps, minutes of consistency; Project Genie sessions to ~3min by Nov 2026), 3D world generation (Marble: text/image/video → persistent 3D, export splats/meshes), latent planners (robotics). Late-2026 ceiling ≈720p/24fps, minutes of consistency, no commercial game shipped on one. Use: previz, explorable backdrops, prototyping. Hybrid pattern: engine/scene holds truth, model fills appearance.
Real-time = ≥20–30fps AND input steers output (40ms/frame at 25fps; latent models emit 4 pixel frames per step → ~160ms latency barrier). MirageLSD live V2V restyling claimed <40ms/frame, press ~20fps 768×432 ~100ms end-to-end. Trade resolution/consistency for latency; autoregressive drift is the failure mode.
Gaussian splatting: millions of soft ellipsoids from overlapping photos + SfM solve, 100–300fps research rendering, training 2–5min on RTX 4090 for ~200-image capture, phone capture for small scenes. Production fit: backdrops/LED plates/archviz with real parallax (Unreal/Unity/Blender). Limits: static by default, dynamic/4D research-grade, reflective/transparent hard, relighting immature. Solo-creator route: phone capture → splat backdrop → composite subject/virtual camera. Hero character 3D generation is not production-ready.

## QA scoring

Automated metrics diagnose models, not clips: FVD (distribution distance, needs reference set), CLIPScore (frame-text similarity; weak on order/counting/negation/physics; study-specific correlation far below atomic-question evaluation), VBench (16 dimensions — use to identify *which* failure, not one goodness number).
Human rubric 0–5, any critical failure rejects regardless of total: intent 20%, identity/product 20%, motion/physics 15%, temporal stability 15%, camera/composition 10%, lighting/colour 10%, anatomy/text 5%, editability 5%. Bands: 4.5–5 final, 3.8–4.4 repair/trim, 3.0–3.7 draft, <3 reject. Pairwise blind comparison beats absolute scoring for model/prompt tests (matched duration/resolution/cost, enough shots).
Minimum pass: full speed phone-size; full speed large screen; frame-step first/last second; muted; audio-only; loop/trim points.

## Operating rules

1. Translate the prompt per model; never copy SD syntax into video models.
2. Check negative-prompt pathway before writing one.
3. One subject action, one camera move, one environmental system.
4. Approve identity in a still before paying for motion; animatic before animation.
5. References/first-last frames for consistency; seed is not identity.
6. One-variable iteration, failure codes logged, 3-take cap then redesign.
7. Repair before upscale; temporal upscale real frames before interpolation.
8. Budget cost per accepted second including retakes and expiring credits.
9. Label realistic AI; keep provenance/originals; consent for likeness/voice.
10. Magic words, universal negatives, token-attention percentages = folklore unless vendor/controlled test supports them.

## Confidence

Knows: prompting/workflow/cost/QA system, disclosure/rights summaries (secondary, flagged), open-source floors, emerging ceilings. Can execute: prompt translation, shot design, cheap-test ladder, QA rubric, edit protection. Tested: stills-first + cut-before-drift in production; consistent-character 5-scene assignment and scored QA log pending.
