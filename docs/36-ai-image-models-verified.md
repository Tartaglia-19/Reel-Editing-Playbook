# 36 · AI Image Models — Verified Matrix

> Snapshot: **2 January 2027**. Prices are USD list prices; re-verify version,
> surface (app / API / third-party host), price and licence before budgeting.
> Evidence labels: **[official]** vendor docs, pricing or licence read for this
> guide; **[study]** peer-reviewed or benchmark paper; **[consensus]** repeated
> practitioner workflow, not benchmarked; **[unverified]** claimed somewhere,
> not confirmed — do not quote it as fact.
> Companions: [Guide 35](35-ai-video-models-verified.md) (video models),
> [Guide 37](37-ai-consistency-systems.md) (identity systems),
> [Guide 38](38-ai-prompting-and-production.md) (prompting and cost),
> [Guide 06](06-ai-video-generation.md) (stills-first workflow),
> [Guide 17](17-prompt-library.md) (templates),
> [Guide 51](51-photorealistic-image-to-video.md) (animating an approved still).

## Headline: every flagship moved in late 2026

- **Nano Banana 3** (`gemini-nano-banana-3`, 8 Dec 2026), **Midjourney V9** (default 9 Dec 2026), **FLUX 3.1 Image** (3 Dec 2026), **GPT Image 2.6** Sunburst/Flare (4 Nov 2026), **Ideogram 4.6** (19 Nov 2026) and
  **Recraft V4.1** are the current lines [official].
- Only Stable Diffusion is still **SD 3.5** (Oct 2024) [official].
- Teaching `--cref`, `gpt-image-1`, FLUX.1 Kontext or Ideogram 3.0 as current is teaching retired workflows. Their replacements are in the matrix.
- The production unit is no longer "a prompt". It is a prompt **plus labelled reference images, plus a mask or boxes, plus an edit state** [consensus].

## Principles

1. **Approve the still before paying for motion.** A still costs cents; a video second costs orders of magnitude more. Fix identity, hands, text and composition in the still ([Guide
   51](51-photorealistic-image-to-video.md)).
2. **References beat adjectives.** "Same woman, red jacket" re-rolls identity every generation; a labelled reference image constrains it ([Guide 37](37-ai-consistency-systems.md)).
3. **Name each reference's role.** Structure vs texture vs character vs outfit vs room. Unlabelled reference piles bleed attributes into each other [consensus].
4. **Mask/box control beats prompt-only** for local edits: a painted mask, bounding boxes or a markup overlay say *where*; the prompt only says *what*.
5. **No-seed models are now normal** (Nano Banana 3, GPT Image 2.6). Reproducibility comes from references + multi-turn/edit state, not seed locking. Do not write seed steps for them [official].
6. **Budget cost per accepted image, not per generation.** Include input tokens, thinking tokens, reference surcharges, upscales and rejects ([Guide 38](38-ai-prompting-and-production.md)).
7. **Native resolution is not the same as an upscale tier.** Check whether a 4K/8K label is generated, upsampled or an upscaler pass before paying.
8. **Licence is per model, per surface, per plan.** Open weights, hosted API and app subscriptions grant different rights. Read the exact grant.

## Terminology

| Term | Meaning |
|---|---|
| Reference image | An input image the model should borrow something from; the prompt must say what |
| Identity / style reference | Borrows a subject's identity, or only colour/medium/texture/light — never confuse them |
| Instruction edit | Change described in words; the model redraws, so untouched areas may drift |
| Mask (inpainting) | Painted region that may change; polarity differs by vendor — check white/black/alpha meaning |
| Bounding box | Normalised rectangle that guides placement; usually guides, does not pixel-lock |
| Markup overlay | Arrows/circles/notes drawn on a transparent copy of the image to point at the edit |
| Edit state | Opaque token returned with an edit; sending it back preserves detail across turns |
| Seed | Random starting point. Stores no style or character; same seed ≠ same image across versions |
| CFG / guidance | How hard the model follows the prompt vs its prior; high values saturate and artefact |
| Native vs upscaled | Pixels generated at that size vs enlarged afterwards; only the first adds real detail |
| Megapixels (MP) | Width × height ÷ 1,000,000; the billing unit for FLUX-class APIs |
| LoRA / ControlNet | Locally trained adapter / structural conditioning; only open-weight routes offer them |

## The matrix (January 2027 snapshot)

| Model | Output | References | Editing | Seed | Price anchor |
|---|---|---|---|---|---|
| Gemini Nano Banana 3 [official] | 1K/2K/4K/8K tiers; 14 ratios 1:8–8:1 | ≤14 images (≤10 object + ≤4 character); video/PDF/text input | Multi-turn edits, binary mask, upscale task, RGBA transparency, 3–6 layer decomposition, layered SVG, search grounding | **None** — seed/temperature rejected | $0.0336 1K / $0.0504 2K / $0.113 4K / $0.3402 8K + thinking tokens; Batch −50%; no free API tier |
| Midjourney V9 [official] | Draft 512px, SD ~1024px, HD 2048px long side; 4K upscaler to 4096px; AR ≤14:1 SD, ≤4:1 HD, whole numbers | Edit Model ≤4 images; image prompts `--iw 0–3`; `--sref` style image/code | Instruction edits return as V8.2 images; pan/zoom-out, Vary Region, Remix, `--tile x/y` | `--seed 0–4294967295`, ~99% identical reruns | Subscription GPU-time: Basic $10/mo ≈3.3h … Mega $120 ≈60h; SD 1.0, HD 2.0, 4K upscale 2.5 GPU-min |
| FLUX 3.1 Image [official] | ≤4K / 16.82MP; exact width+height, min side 177px, AR within 8:1 | ≤10 images ≤20MB each (9 with a mask), addressed as image 1, 2, … | One endpoint generate+edit; painted mask pixel-locks black areas; 1–32 boxes `[y_min,x_min,y_max,x_max]` 0–1; web grounding; **no negative prompt** | Field unconfirmed in 3.1 docs [unverified] | fast $0.015 @1MP → $0.110 @16MP; quality $0.030 → $0.280; edit = generation price; result URL expires ~1h |
| GPT Image 2.6 Sunburst/Flare [official] | Custom sizes, edges ÷16, max edge 3840, 655,360–8,294,400px, AR 1:3–3:1; `n` 1–10; prompt ≤32,000 chars | ≤16 input images <50MB each; first is primary | Instruction edit, alpha mask (<4MB, same size), markup overlay (not with mask), `encrypted_edit_state`, transparency, GIF/SVG output | **None** | Token-billed: $8 image-in / $30 image-out / $5 text-in per 1M; 1024² output ≈ $0.025 low / $0.044 medium / $0.053 high, more at xhigh/max, plus input tokens |
| Ideogram 4.6 [official] | Native ≤4K (2K/4K tiers, custom dims) | ≤5 source/reference images; first is edited | Precise Edit endpoint, optional mask, preserves input dimensions; design/layout and long stylised text are the specialism | Seed in app + API | Generate 2K $0.008/$0.03/$0.06/$0.10 (Very low→High), 4K $0.06/$0.12/$0.20; edit/reference High jumps to $0.22 @2K, $0.60 @4K |
| Recraft V4.1 [official] | Raster 1K, Pro 2K (1024² / 2048² square); SVG vector variants; prompt ≤10,000 chars | Style references 1–10 images → saved `style_id` ($0.005 to create) **or** one-off refs, not both; Flash V2 has no style support | V3 line only: inpaint/outpaint/background; tools: bg removal $0.01, vectorize $0.01, crisp upscale $0.004, erase region $0.002 | `random_seed 0–4294967295`, `n` 1–6 | V4.1 $0.035, Pro $0.21, Flash V2 $0.007, Vector $0.08, Pro Vector $0.30; $1 = 1,000 API units, no expiry, no free units |
| Stable Diffusion 3.5 / SDXL [official] | ~1MP native (1024²); SDXL 1024², SD1.5 512²; upscale after | Hosted: single init image, img2img `strength 0–1`; local: ControlNet / IP-Adapter / LoRA | Local inpaint/outpaint pipelines; no instruction editing in base models | `seed 0–4294967294`; `cfg_scale 1–10`, default 4 (Turbo/Flash 1 — negative may do nothing at cfg 1) | Hosted: Ultra $0.08, Large $0.065, Turbo $0.04, Medium $0.035, Core $0.03, Flash $0.025 (1 credit = $0.01) |

## Per-model rules that change workflow

### Nano Banana 3
- References split by role: up to 10 object + 4 character images inside the 14 cap [official]. Spend character slots on coverage (front, three-quarter, full body), not near-duplicates ([Guide
  37](37-ai-consistency-systems.md)).
- Mask polarity: white = edit, black = keep; the mask must be a lossless PNG at the base image's pixel size. Edge pixels may still blend light/shadow — it is a hard region, not a pixel-perfect lock [official].
- Transparency needs PNG/RGBA; requesting transparent JPEG errors. Layer decomposition returns 3–6 full-canvas layers; layer 0's inpainted background is synthesised — review before reuse [official].
- Use 2K for dense or multilingual text; quote exact strings and hex colours, then verify every letter by eye [consensus].
- Thinking tokens bill on top of the image price; Batch halves image cost but can take up to 24h. Original `gemini-2.5-flash-image` shuts down 15 Mar 2027 [official].

### Midjourney V9
- `--cref` is V6/Niji 6 only; `--oref` is V7 only. In V9 both are the wrong route — character/object work goes through the Edit Model (≤4 images), style through `--sref`/`--sw 0–1000` (default 100), moodboards
  and personalization [official].
- `--q`, `--turbo` and `::` multi-prompt weights do not work in V8/V9. Resolution is the dial instead: Draft (24 × 512px, 0.5 GPU-min, web-only) → SD (1.0) → HD (2.0) → 4K upscale (2.5) [official].
- `--s 0–1000` (default 100) also scales personalization/moodboard strength; `--c 0–100` spreads composition; `--raw` reduces house styling; `--thinking` trades speed for prompt adherence [official].
- A seed is a comparable starting point for A/B wording tests. It stores no character or style, and ~99% identical is not identical [official].
- Vendor claims of paragraph-length lettering are unbenchmarked [unverified]: proof text at 100% zoom before delivery.

### FLUX 3.1 Image
- `mode` defaults to `quality`; forgetting it doubles the 1MP price versus `fast`. Draft in fast, finish typography/multi-reference/4K in quality — same prompt, same features [official].
- Three steering levels: instruction edit (light/shadow may spread), boxes (placement guide, no pixel lock), painted mask (black = pixel-identical, grey = alpha-blend). Pad masks for cast shadows and reflections
  [official].
- No negative prompt and no SD weighting syntax; write the positive opposite ([Guide 38](38-ai-prompting-and-production.md)).
- Download results immediately: signed URLs expire (~1h in 3.1; 10 min on older lines) [official]. Launch discounts (50% then 25% in Dec 2026) have ended — budget list price [official].
- Open-weight FLUX.1 [dev] is non-commercial, [schnell] Apache 2.0; FLUX.2 klein-4B is Apache 2.0 while klein-9B/32B dev are non-commercial for serving. Hosted API outputs are commercially usable per BFL terms
  [official]. No open weights announced for 3.1 [unverified].

### GPT Image 2.6
- Flare = quick iteration; Sunburst = fine detail and multi-turn consistency at medium/high quality [official]. `quality` (low→max) and `complexity` (low/medium/high planning) are independent dials — dense
  text wants high complexity, not just high quality [official].
- Mask polarity is inverted versus FLUX/Nano Banana: **fully transparent** alpha = edit area, opaque = keep; mask <4MB, same dimensions as the first image. Unmasked areas can still change — composite over the
  original when pixels must not move [official]/[consensus].
- Chain edits with the latest image first plus its `encrypted_edit_state` unchanged; stored-edit request IDs expire 30 days after the first edit and are ignored under Zero Data Retention [official].
- Batch conflict: the pricing page lists Batch token rates (half of Standard) while model pages show Batch unsupported for 2.6. Treat 2.6 Batch as **unconfirmed**; do not budget it [unverified].
- Shutdowns: `gpt-image-1` 23 Oct 2026, DALL·E 2/3 12 May 2026, `gpt-image-1.5`/`-1-mini` 1 Dec 2026, `gpt-image-2` 10 Feb 2027 [official].

### Ideogram 4.6
- Two endpoints: Generate (text-to-image, or edit-first-image with ≤5 references) and Precise Edit (change part, preserve the rest and the exact input dimensions, optional mask) [official].
- The price cliff is the trap: High-quality edits/references cost $0.22 @2K and $0.60 @4K versus $0.10/$0.20 text-only. Quote with a dry run before automating [official].
- 3.0-era systems (Character Reference endpoint, 62 style presets, style codes, layerize-text) are a different surface; do not assume they exist on 4.6 [official]. Custom models are based on 3.0.
- Ideogram 4.6 Dev open weights are gated and non-commercial above US$1M annual revenue, and lack the hosted Precise Edit extras; a 24GB GPU fits a quantised build [official]/[unverified] for the exact VRAM figure.
- Leaderboard scores quoted by the vendor (e.g. Rapidata edit ranking) are vendor-posted snapshots, not independent benchmarks [unverified].

### Recraft V4.1
- Pick by output type: raster 1K $0.035, Pro 2K $0.21, Flash V2 $0.007 for volume drafts, Vector $0.08 / Pro Vector $0.30 for editable SVG [official].
- V4.1 removed `negative_prompt`, curated `style`, `text_layout`, `artistic_level` and `no_text`. Exact text placement (`text_layout`) and inpaint/outpaint/background ops live on the **V3** line ($0.04 raster)
  [official]. Correction to earlier drafts: V3, not V4.1, is the exact-placement system.
- Style references cost +$0.005 per request and return a reusable `style_id`; create the style once, reuse the ID, and never send ID + references together [official].
- A style reference is not a character lock: no character endpoint was found [unverified]. Recraft V2 switched off 31 Dec 2026 — V2 requests now error [official].
- API units do not expire and API images are owned/commercially usable (except training AI models); Studio Free-plan terms differ [official].

### Stable Diffusion 3.5 / SDXL (local control)
- The only route here to trained LoRAs, ControlNet pose/depth locks and full privacy — at ~1MP native. Hosted multi-reference editors cannot be LoRA-trained ([Guide 37](37-ai-consistency-systems.md)).
- SD3.5 Large is 8.1B parameters, Medium 2.5B; T5-XXL text encoding improves short text, but it remains the weakest here for posters [official].
- Licence: Stability Community License — free research/non-commercial and free commercial use below US$1M annual revenue **with registration**; above that, an Enterprise licence. SDXL/SD1.5 are OpenRAIL-family
  [official]. Correction: "non-commercial above thresholds" understated it — commercial use under the threshold is explicitly allowed.
- Hosted API is flat per successful image regardless of aspect ratio; 25 free credits on signup; credits bought from Sep 2026 expire after 12 months [official].

## Step-by-step workflows

### A. Recurring character still (then animate)
1. Build the character bible and turnaround once ([Guide 37](37-ai-consistency-systems.md), [Guide 17](17-prompt-library.md)).
2. Pick a multi-reference editor: Nano Banana 3 (14 refs) or GPT Image 2.6 Sunburst (16 refs). Label every reference's role in the prompt.
3. Generate at 2K, `n` small; approve identity, hands, outfit asymmetry (mark side, parting, watch wrist) at 100% zoom.
4. Fix one defect per edit turn; branch each shot from the approved master, never chain ten edits — drift compounds [consensus].
5. Animate only the approved still ([Guide 51](51-photorealistic-image-to-video.md), [Guide 35](35-ai-video-models-verified.md)).

### B. Poster / typography
1. Draft layout cheap: Ideogram Very low $0.008, Recraft Flash V2 $0.007 or FLUX fast $0.015 @1MP.
2. Quote exact text, specify hex colours, cap text per generation; dense copy belongs in a design tool over a generated background [consensus].
3. Finish on Ideogram 4.6 High, FLUX quality mode, or Recraft V3 `text_layout` when placement must be exact.
4. Proof every letter, number and logo by eye; regenerate or typeset — never ship near-miss lettering.

### C. Masked local repair
1. Choose the strictest tool that fits: FLUX painted mask (pixel lock), Ideogram Precise Edit (dimension lock), Nano Banana binary mask, GPT Image alpha mask (guidance only — composite afterwards).
2. Paint generously: include the shadow/reflection footprint, feather grey at the boundary where the vendor supports it.
3. Describe only the change plus what must stay identical; one defect per pass.
4. Diff the result against the original outside the mask before delivery.

### D. Style-consistent set (icons, thumbnails, brand)
1. Collect 1–10 clean style references; create a saved style once (Recraft `style_id`, Midjourney `--sref` code/moodboard, Nano Banana saved `@style` in-app).
2. Lock palette as hex values in every prompt; keep composition prompts literal and short.
3. Generate the set in one session at one size; reject outliers instead of re-rolling the whole set [consensus].

## Decision table: choosing by job

| Need | First choice | Why / watch-out |
|---|---|---|
| Multi-reference character + scene | Nano Banana 3, GPT Image 2.6 Sunburst | 14 vs 16 refs; no seed on either |
| Pixel-locked local edit | FLUX 3.1 mask, Ideogram Precise Edit | GPT mask is guidance; composite if needed |
| Layout boxes / element placement | FLUX 3.1 (≤32 boxes) | Boxes guide; they do not clip light/shadow |
| Poster typography | Ideogram 4.6, FLUX quality, Recraft V3 `text_layout` | Watch Ideogram High-edit price cliff |
| Editable vector / logo | Recraft Vector, Nano Banana layered SVG, GPT Image SVG | Check text stays editable, not outlined paths |
| Aesthetic exploration | Midjourney V9 Draft → HD, `--sref`, moodboards | GPU-minutes, not per-image pricing |
| Transparency / cutouts / layers | Nano Banana 3 RGBA + decomposition | Review synthesised background layer |
| Local control / LoRA / privacy | SDXL, SD3.5 Large, FLUX.1 [schnell]/[dev] | ~1MP native; licence per checkpoint |
| Cheapest API draft | Recraft Flash V2 $0.007, Ideogram Very low $0.008, FLUX fast $0.015 | Drafts only; finish at production tier |
| Largest output | Nano Banana 3 8K tier, FLUX 3.1 16.82MP, GPT Image 3840×2160 | Verify native vs upsampled before paying |

## Common mistakes

- Copying SD syntax (`(word:1.5)`, negative piles) into FLUX/GPT/Nano Banana prompts ([Guide 38](38-ai-prompting-and-production.md)).
- Using `--cref`/`--oref` in Midjourney V9, or combining `--sw`/`--sv` with a moodboard and expecting both to apply cleanly.
- Mixing up mask polarity between vendors (white-edit vs transparent-edit).
- Budgeting GPT Image 2.6 Batch rates, FLUX launch discounts, or Ideogram text-only prices for reference edits.
- Letting FLUX signed result URLs expire before downloading.
- Treating a style reference as a character lock (Recraft/Ideogram style systems do not pin a face).
- Paying 4K/8K tiers for a 1080×1920 deliverable that a clean 2K still plus mild upscale would serve ([Guide 09](09-frame-generation-upscaling.md)).
- Quoting vendor leaderboard/Elo claims as independent quality proof.

## Advanced techniques

- **Reference budgeting:** allocate slots by failure risk — identity coverage first, then outfit/prop, then environment; drop decorative references [consensus].
- **Two-model pipeline:** explore composition where taste is cheapest (Midjourney Draft, Recraft Flash), then rebuild the winner with labelled references on an editor model for consistency [consensus].
- **Layer-first design:** decompose once (Nano Banana 3), then edit layers independently and recompose; background inpainting stays reviewable.
- **Box tables:** pre-plan FLUX box coordinates on a grid (background boxes first, foreground last) instead of nudging prompts [official]/[consensus].
- **Edit-state branching:** keep the approved master + its edit state; fork variants from it so every branch shares one identity anchor.
- **Cost ladder:** draft tier → 2K approval → single 4K/8K finish; log cost per accepted image per model for a month before standardising ([Guide 38](38-ai-prompting-and-production.md)).
- **Provenance log:** model + version + surface + prompt + reference files + mask + date for every delivered still; model updates silently change behaviour [consensus].

## Corrections to the previous version of this guide

- Ideogram 4.6 API pricing was "unconfirmed"; it is now documented above, including the High-edit cliff ($0.22/$0.60) [official].
- Recraft exact text placement belongs to V3 `text_layout`; V4.1 removed it (and negative prompts). V2 is now switched off, not merely retiring.
- SD3.5 licence clarified: commercial use is free below US$1M revenue with registration; it is not simply "non-commercial above thresholds".
- GPT Image 2.6 Batch remains conflicting between pricing and model pages — still flagged [unverified], not resolved.
- FLUX 3.1 seed support remains unconfirmed in vendor docs [unverified].

## Confidence

- **Knows:** the January 2027 matrix, reference/mask/box mechanisms, mask polarities, shutdown dates and list prices, each labelled [official]/[consensus]/[unverified] above.
- **Can execute:** model selection by job, reference-role prompting, mask/box edit design, cost-ladder budgeting, provenance logging.
- **Actually tested:** no paid generation was run for this rewrite; quality rankings, lettering claims and leaderboard scores are vendor claims until a scored stills assignment is run. Local SD behaviour is
  covered in [Guide 26](26-free-local-production-tools.md) and [Guide 37](37-ai-consistency-systems.md).

## References

- Nano Banana 3 model docs: https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3
- Midjourney V9 announcement: https://www.midjourney.com/updates/version-9
- FLUX 3.1 Image overview: https://docs.bfl.ai/flux_3_1/flux31_image_overview
- FLUX 3.1 in ComfyUI (partner node): https://docs.comfy.org/tutorials/partner-nodes/black-forest-labs/flux-3-1-image
- OpenAI image edit API: https://developers.openai.com/api/reference/python/resources/images/methods/edit
- Ideogram models: https://docs.ideogram.ai/create/models
- Recraft API pricing (updated 2026-12-28): https://www.recraft.ai/docs/api-reference/pricing
- Recraft API for agents: https://www.recraft.ai/docs/api-reference/agents
- Depth/consistency companions: [Guide 37](37-ai-consistency-systems.md), [Guide 38](38-ai-prompting-and-production.md)
