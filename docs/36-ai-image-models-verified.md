# AI Image Models — Verified Matrix (Stage 5 bulk, 2027-01-01)

> USD list snapshots, late Dec 2026; re-verify before publishing a price. **[O]** official page read, **[S]** secondary summary of official docs, **[U]** unverified.
> Headline: every flagship moved in late 2026 — **Nano Banana 3** (8 Dec 2026), **Midjourney V9** (9 Dec 2026), **FLUX 3.1 Image** (3 Dec 2026), **GPT Image 2.6** (4 Nov 2026), **Ideogram 4.6**, **Recraft V4.1**. Only Stable Diffusion is still SD 3.5. Teaching `--cref`, `gpt-image-1`, FLUX.1 Kontext or Ideogram 3.0 as current is teaching retired workflows.

## Matrix

| Model | Resolution | References | Editing | Text | Seed | Consistency mechanism | Price anchor |
|---|---|---|---|---|---|---|---|
| Gemini Nano Banana 3 `gemini-nano-banana-3` [O] | 1K/2K/4K/8K tiers (~1/4/16/67MP); custom ~512²–2048² API; 14 ratios 1:8–8:1 | ≤14 images; also video/PDF/text input | Multi-turn stateful edits, binary mask, upscale task, RGBA transparency, layer decomposition, layered SVG, virtual try-on, search grounding, hex colours | Strong; use 2K for dense/multilingual text | **No seed** (seed/temperature → HTTP 400) | Multi-reference role assignment; `@style` saved styles in app | $0.0336 1K / $0.0504 2K / $0.113 4K / $0.3402 8K + thinking tokens; Batch −50%; no free API tier |
| Midjourney V9 [O/S] | SD ~1024px long side; `--hd` 2048px; 4K upscaler (SD ×4, HD ×2); AR ≤14:1 SD, 4:1 HD, whole numbers | Edit Model ≤4 references; image prompts `--iw 0–3` | Instruction edits (results return as V8.2 images), Editor pan/zoom-out, Vary Region, Remix, `--tile x/y` | Vendor claim: paragraph text/diagrams, prompts 4× longer; no benchmark — verify lettering | `--seed 0–4294967295`, ~99% identical reruns; seed stores no style/character | Edit Model references (character); `--sref` image/code + moodboards/personalization (style) | Subscription GPU-time: Basic $10/mo 3.3h … Mega $120 60h; HD 2.0 GPU-min, 4K upscale 2.5 [S] |
| FLUX 3.1 Image [O] | ≤4K / 16.82MP; exact width+height, no ÷16 rule, min side 177px, AR within 8:1 | ≤10 images (20MB each), position or `<ref_image_0>` tokens | Same endpoint generate+edit; painted masks; 1–32 bounding boxes `[y_min,x_min,y_max,x_max]` 0–1; grounding lookup; **no negative prompt** | Quality mode for typography; quote exact text, hex colours | Seed field unconfirmed in 3.1 docs [U] | Multi-reference roles (subject img1, style img2), box element tables, quality mode | fast $0.015 @1MP → $0.110 @16MP; quality $0.030 → $0.280; edit = generation price [S]; result URL expires 1h |
| Stable Diffusion 3.5 / SDXL [S] | ~1MP native (1024²); SDXL 1024², SD1.5 512²; upscale after | Hosted: single init image img2img `strength 0–1`; local: ControlNet/IP-Adapter/LoRA | Local inpaint/outpaint pipelines; no instruction editing in base models | SD3.5 short text improved (T5-XXL); weakest here for posters | `seed 0–4294967294`; `cfg_scale 1–10` default 4 (Turbo/Flash 1 — negative may do nothing at cfg 1) | LoRA training, ControlNet pose/depth, IP-Adapter, fixed seed+checkpoint | Ultra $0.08, Large $0.065, Turbo $0.04, Medium $0.035, Core $0.03, Flash $0.025 [S] |
| GPT Image 2.6 Sunburst/Flare [O] | 1024², 1536×1024, 1024×1536, custom ÷16, max edge 3840, ≤8.29MP; `n` 1–10; prompt ≤32,000 chars | ≤16 input images (<50MB each); first is primary | Instruction edit, mask inpaint (guidance, not pixel-exact), markup overlay (not with mask), chained `encrypted_edit_state`, transparency, gif/svg output | Strong historically; no quantified 2.6 claim [U] | **No seed parameter** | ≤16 references + Sunburst medium/high quality; chained edit state | 1024² ≈ $0.025 low / $0.043 medium / $0.053 high / $0.094 xhigh / $0.211 max + input tokens [O/S]; Batch support conflicting |
| Ideogram 4.6 [O] | ≤4K (Auto 2K/4K, custom dims); 3.0 ~1K, 15 ratios | 4.6/4.5 ≤5 references; 3.0 style refs (≤3 app, ≤10 API [S]), 62 presets, style codes, palette | Precise Edit mask (4.6/4.5); 3.0 API: character, remix, inpaint, reframe, background, layerize text | Core specialism: design/layout, long stylised text, logos/posters | Seed in app + API; JSON prompts ≤10,000 chars | 3.0 Character Reference endpoint; 4.5/4.6 reference keeping; custom models (base 3.0) | API 4.0 $0.03/$0.06/$0.10; 3.0 $0.03/$0.06/$0.09; character ref $0.10/$0.15/$0.20 [O]; 4.6 API price unconfirmed |
| Recraft V4.1 [O/S] | Base 1K, Pro 2K; 14 ratios; SVG vector models | Style refs 1–10 images → saved `style_id` or one-off style; refs **or** saved style, not both | V3 only: inpaint/outpaint/background ops; tools: bg removal $0.01, vectorize $0.01, crisp upscale $0.004 | V3 long passages + `text_layout` exact placement (removed in V4.1 with negative prompt/curated styles) | `random_seed 0–4294967295`, `n` 1–6 [S] | Saved custom styles + brand colours; no character endpoint found [U] | V4.1 $0.035, Pro $0.21, Flash V2 $0.007, Vector $0.08, Pro Vector $0.30 [O] |

Retired/shutdown dates that break old recipes: `gpt-image-1` shut down 23 Oct 2026; DALL·E 2/3 retired 12 May 2026; `gpt-image-2` shutdown 10 Feb 2027; original `gemini-2.5-flash-image` shutdown 15 Mar 2027 [S]; Recraft V2 off 31 Dec 2026; Midjourney `--cref`/`--oref`/`::` weights/`--q`/`--turbo` do not work in V8/V9.

## Rules that matter

1. **No-seed models are now normal** (Nano Banana 3, GPT Image 2.6). Reproducibility comes from reference images + multi-turn/edit state, not seed locking. Do not write seed steps for them.
2. **Name each reference's role** in the prompt: [reference images] + [relationship instruction] + [new scenario] — structure vs texture vs character vs outfit vs room. Unlabelled reference piles bleed attributes.
3. **Mask/box control beats prompt-only** for local edits: FLUX 3.1 painted mask + boxes, GPT Image mask/markup, Nano Banana binary mask, Ideogram Precise Edit.
4. **Quote exact text** and specify hex colours for typography; still verify every letter by eye. Recraft V3 `text_layout` is the only exact-placement system; it is not in V4.1.
5. **Check native vs upscaled tiers.** Nano Banana 4K/8K described as upscale in one source [S/U]; Ideogram Transparent above 2K is upscaled; Midjourney HD is native 2048px, 4K is an upscaler pass costing ~2× generation GPU time.
6. **Mode defaults cost money:** FLUX 3.1 defaults to `quality` (forgetting `mode` doubles 1MP cost); GPT Image `quality` + `complexity` are independent dials; Nano Banana thinking tokens always bill on top.
7. **Local control is a different product:** SDXL/SD3.5 and open FLUX.1 [dev]/[schnell] are the only routes here to trained LoRAs and ControlNet locks (Guide 37) — at ~1MP native. Hosted multi-reference editors cannot be LoRA-trained.
8. **Licences differ:** SD3.5 Stability Community License (non-commercial above thresholds); FLUX.1 [dev] non-commercial, [schnell] Apache 2.0; Ideogram 4.6 Dev open weights non-commercial, fits 24GB GPU quantized. Commercial-use rights are contractual, per plan/model.

## Choosing by job

| Need | First choice |
|---|---|
| Multi-reference character + scene edit | Nano Banana 3 (14 refs) or GPT Image 2.6 (16 refs) |
| Masked local edit / layout boxes | FLUX 3.1, GPT Image 2.6, Nano Banana 3 |
| Poster typography | Ideogram 4.6/3.0, Recraft V3 text_layout, FLUX 3.1 quality |
| Editable vector/logo | Recraft Vector/Pro Vector, Ideogram Vector, Nano Banana layered SVG, GPT Image SVG |
| Aesthetic exploration / style codes | Midjourney V9 `--sref`, moodboards, `--s 0–1000`, `--raw`, `--thinking` |
| Local control / LoRA / privacy | SDXL or SD3.5 Large, FLUX.1 [dev]/[schnell] |
| Cheapest API draft | Recraft Flash V2 $0.007, FLUX 3.1 fast $0.015 @1MP, SD3.5 Flash $0.025 |
| Largest native output | Nano Banana 3 8K tier, FLUX 3.1 16.82MP, GPT Image 3840×2160 |

## Mistakes

- Copying SD syntax (`(word:1.5)`, negative piles) into FLUX/Runway/Veo-class models (Guide 38).
- Using `--cref`/`--oref` in Midjourney V9 (silently wrong route), or combining `--sw/--sv` with a moodboard.
- Budgeting GPT Image Batch rates while model pages show Batch unsupported for 2.6.
- Letting FLUX signed result URLs expire (1h in 3.1, 10 min older) before downloading.
- Treating a style reference as a character lock (Recraft/Ideogram 3.0 style systems do not pin a face).

## Confidence

Knows: matrix with [O]/[S]/[U] flags. Can execute: model selection, reference-role prompting, mask/box edit design. Tested: no paid generation run for this guide; stills assignment pending.

## References

- Nano Banana 3: https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3
- Midjourney V9: https://www.midjourney.com/updates/version-9
- FLUX 3.1: https://docs.bfl.ai/flux_3_1/flux31_image_overview
- GPT Image: https://developers.openai.com/api/reference/resources/images/methods/generate
- Ideogram: https://docs.ideogram.ai/create/models · https://ideogram.ai/blog/ideogram-api-pricing/
- Recraft pricing: https://www.recraft.ai/docs/api-reference/pricing
