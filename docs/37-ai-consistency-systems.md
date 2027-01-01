# AI Consistency Systems — LoRA, Adapters, ControlNet, Defect Repair (Stage 5 bulk, 2027-01-01)

> Confidence labels: **documented** (vendor/project docs), **consensus** (repeated independent workflows, not benchmarked), **folklore** (precise numbers with no measurement method — do not quote as fact).
> Core principle: approve a still keyframe first, then animate/edit from it. Re-generating identity from text every shot re-rolls the face every time. Branch each shot from the approved master; do not chain ten edits (drift compounds). Change one dimension at a time.

## Five locks, five tool classes

| Lock | Controls | Strongest tools | Weak tools |
|---|---|---|---|
| Identity | Face geometry, marks | Character LoRA, InstantID, PuLID, FaceID, vendor Elements/References | Text description, seed |
| Body/silhouette | Build, proportions, hair mass | Full-body reference, LoRA with full-body data, pose ControlNet | Face-only adapters |
| Outfit/prop | Garment cut, colours, logo, object shape | Outfit reference, in-context edit model, object LoRA, Canny/depth | Face adapter, adjectives |
| Environment | Room layout, background, light direction | Location reference, depth/Canny, approved keyframe | Re-prompting the room |
| Temporal | Identity/texture across frames | Native video model + references, first/last frame, short clips | Per-frame img2img/detailer |

## Character bible spec

- **Identity anchor text**, pasted verbatim, versioned (`CHAR_v3`): five fixed descriptors — hair (colour/length/parting/texture), eyes, one distinguishing feature, face structure, one costume detail if outfit is identity. Synonym swaps between shots are a hidden variable.
- **Turnaround:** front 0°, three-quarter ~45°, profile 90°, back 180°, same scale/ground line, neutral pose, plain background, plus one large neutral close-up (primary face reference).
- **Expression sheet:** 4 minimum (neutral/smile/angry/sad), 8 for production, head-and-shoulders large enough to read eyes/teeth.
- **Outfit sheet:** 3–4 outfits full-body; recurring outfit gets its own front/three-quarter/back + detail callouts (collar, cuffs, shoes, bag, jewellery).
- **Detail callouts + asymmetry register:** mark side, parting side, bag shoulder, watch wrist, fastening counts. Mirror-flips are the most common silent continuity error; no adapter prevents them. This register is the QC checklist.
- **Metadata:** model/version, seed, prompt, reference weights, date. A sheet without provenance cannot be reproduced after a model update.
- **Reference coverage matrix:** angle (front, 3/4 L/R, profile, back) × expression × framing (close/waist/full) × lighting (even, side, low/warm). When a tool allows only 3 references (Veo), spend them on front close-up, three-quarter waist-up, full-body signature outfit — coverage beats redundancy.
- Vendor limits (documented): Kling Element 2–4 images or 3–8s clip; Veo ≤3 references, 8s clips; Runway ≤3 references for stills; FLUX.2 ≤8 API/10 playground references. Folklore: "~95% consistency from one reference", "off-angle drops consistency 30%" — direction plausible, numbers unverified.

## Character LoRA training

Strongest recurring-identity lock (identity in trained weights, captures body/outfit/marks, not just face). Only works on the model family it was trained for.

### Dataset (consensus)

| Subject | Images |
|---|---|
| Person/character | 15–40, working band 20–30 |
| Object/product | 15–30 |
| Style | 20–60 |
| Clothing item | 10–20 |

Vary angle/framing/lighting/background/expression (and outfit if it must change) or identity binds to the shared background/hoodie. One subject per image; remove duplicates, blur, second faces, watermarks. Train at 1024px with aspect bucketing. Synthetic training sets from one master are valid only if every image is QC'd against the master — drift in training data is baked in permanently.

### Captioning — highest-leverage step

**Caption what you want to vary; omit what you want baked in.** Caption clothing/pose/setting/lighting/angle/expression. Do not caption face structure/hair identity/marks unless they should become prompt-variable. Auto-caption (WD14/Florence-2/JoyCaption) then hand-strip identity descriptors. SDXL: comma tags; FLUX: natural sentences. Trigger first. Caption dropout ~5%.

### Trigger word

Rare made-up token, identical in every caption, first position (`ohwx`, `sks_person`). Never a dictionary word or generic noun.

### Settings

SDXL (Kohya/AI Toolkit, consensus): rank 16–32 (128 mostly overfits — folklore-grade for one face), alpha = rank/2, LR 1e-4 UNet / 5e-5 or 0 text encoder, batch 1–2, 1,500–3,000 steps (each image seen ~60–120×), 1024px bucketing, AdamW8bit/Prodigy, cosine, checkpoint every 250 steps, 8GB VRAM possible / 12GB comfortable.

FLUX (AI Toolkit, documented examples): 10 images ~1,000 steps, 20 images ~1,500, 50 images ~2,500; rank/alpha 16/16 (32/32 at 50 images), LR 1e-4 (raise 2e-4 if loss slow, drop 5e-5 if oscillating), batch 1 + grad-accum ≤4, no text-encoder training, bf16, ~24GB comfortable / 12–16GB FP8 + block swap. **Alpha convention trap:** AI Toolkit alpha=rank (full strength); Kohya default alpha=1 trains rank-16 at 1/16 strength. Raise checkpoint retention (example keeps last 4 — can delete the best early checkpoint).

### Evaluation

Same 4 prompts + same seed, every checkpoint, weights 0.6/0.8/1.0. Pick the one holding identity while obeying new pose/outfit/scene; aim to work at ~0.8 with headroom. Inference band 0.6–1.0 (character 0.85 + style LoRA ~0.55 typical stack). Overfit: training poses/backgrounds reappear, outfit unchangeable, waxy identical face → earlier checkpoint or lower weight, not more steps. Underfit: generic person → better data first, then steps.

## Identity adapters (no training)

Licence caveat: InsightFace weights are non-commercial research licence — check before commercial use.

| Tool | Mechanism | Settings | Limits |
|---|---|---|---|
| IP-Adapter (plain) | CLIP-Vision embedding, decoupled cross-attention | Weight 0.5–0.8 working (1.0 image-dominant, 1.2+ artefacts); `weight_type`: linear/style transfer/composition; `start_at`/`end_at` window (end ~0.7 protects detail); square reference (centre-crop); average multi-angle embeds | Appearance/style, no structural map; SD1.5/SDXL only, maintenance mode since Apr 2025 |
| FaceID / Plus V2 | InsightFace embedding + paired LoRA (must match checkpoint) | Ref weight 0.7–0.9, LoRA 0.65–0.85 | Strongest SD1.5, SDXL weaker, no FLUX; profile drift |
| InstantID (SDXL) | InsightFace + IP-Adapter + IdentityNet landmark ControlNet (5 landmarks) | Weight 1.0–1.3 consensus (higher than plain IP-Adapter; landmarks prevent collapse) | Lower prompt flexibility, over-anchors; likeness ceiling needs swap finish; manual antelopev2 install |
| PuLID / PuLID-FLUX | Contrastive identity injection, disturbs base model less | v0.9.0 weight 0.8–0.95, v0.9.1 0.9–1.0; fidelity default 8 (0–32); ID insertion timestep ~4 realistic / 0–1 stylised; FluxGuidance ~4, CFG 1 photoreal; bf16 > fp8 for face detail | FLUX route; beta, lower fidelity on some male inputs |

PuLID weight by shot distance (consensus): wide full-body 0.60–0.70 `start_at` ~0.10; waist-up 0.80–0.85 / 0.05; profile/over-shoulder 0.70–0.78 / 0.08 (delay lets turned silhouette form; full weight from step 0 twists profile faces to camera); tight close-up 0.88–0.95 / 0. Production stack: character LoRA 0.5–0.7 (geometry) + PuLID/FaceID (feature lock).

Selection: fastest try FaceID Plus V2; tightest SDXL lock InstantID; FLUX + prompt adherence PuLID; style transfer plain IP-Adapter `style transfer` 0.6–0.8; recurring series train a LoRA; no GPU use vendor References/Elements.

## ControlNet: pose / depth / Canny

Two knobs: strength and guidance window (`start_percent`/`end_percent`). Family matters more than type: diffusers_xl 0.25–0.5 (1.0 goes flat), kohya controllllite 0.75–1.0, sai_xl control-lora 0.75+. General: 0.0–0.3 suggestion, 0.4–0.7 working, 0.8–1.0 strong lock, >1.2 overwhelms. **End at 0.6–0.85** — early steps set composition, late steps add texture; releasing late removes the traced look. Starting late weakens structure (opposite of identity adapters).

- Pose (DWPose full incl. hands): choreography/action matching; copies keypoints only, not clothes/body shape.
- Depth: most forgiving; environment continuity, photo→illustration; fine shapes not preserved.
- Canny/lineart: strictest; product/architecture/outfit silhouette. SoftEdge is looser.
- Stack pose+depth for stubborn compositions, each lowered. Classic errors: feeding the raw photo instead of the preprocessed map; SD1.5 ControlNet on SDXL checkpoint.

## Outfit / prop / environment continuity

Face tools do not lock garments. In-context edit models (FLUX Kontext/3.1, Qwen-Image-Edit) are currently strongest: input tokens sit in the same sequence, unedited regions copy rather than re-imagine — but chained edits still drift. Edit grammar: name what changes + what stays, one change per edit, never re-describe the whole scene (triggers full redraw). Multi-reference: assign roles by position, keep hero reference in the set every round. Prop: Canny/depth from clean product shot, or object LoRA; logos/freckles drift even with references. Environment: location reference + depth of approved room; animate from approved still. Colour: same words every time + palette/style reference drifts less than colour words alone.

## Seed locking: hard limits

Seed = starting noise only. Same seed reproduces only with identical model/prompt/negative/size/sampler/steps/CFG/LoRA weights in the same app; neighbouring seeds are unrelated. Correct use: controlled one-variable experiments. Incorrect: identity across scenes, copied "good seeds". Reproducibility not guaranteed across platform/GPU/library versions; Midjourney and Veo docs both warn seed ≠ determinism. Archive the full recipe, not the seed alone. Several current models have no seed at all (Guide 36).

## Multi-character scenes

Two global character LoRAs blend (loader patches whole model); regional prompting alone does not separate them. Weakest→strongest: prompt-only separation; regional conditioning boxes/masks; attention-couple/regional LoRA hooks; IP-Adapter `attn_mask` per character; generate separately + inpaint/composite each person (most reliable); vendor multi-element binding (Kling ≤3 elements start/end, ≤7 reference characters; Veo/Runway ~3 locked identities cap). Staging: maximise visual distinctness, minimal overlap in base generation, fixed screen side per character across shots, QC attribute assignment (who has the mole) every frame set.

## Temporal consistency and flicker

Diagnose by signature: independent-frame boiling (per-frame img2img), window-seam pulse every `context_length − overlap` frames (AnimateDiff), identity drift (extension/profile), per-frame enhancement shimmer (detailer/restoration per frame), luminance pumping, interpolation warping (flow failure), codec blocking.

Prevention: short clips cut before drift; first+last approved frames; same references + fixed text every shot; no per-frame diffusion detailer on video (FaceDetailer denoise 0.20–0.32 stills, lower/off video); generate at target fps.

- AnimateDiff: native 16-frame window; `context_length=16, overlap=4, stride=1`; clean frame counts 28/40/52/64; zero overlap is the classic flicker cause; do not raise context far above 16; reduce motion scale first. Order: motion → upscale → interpolate → mux.
- EbSynth propagation: stylise sparse keyframes, propagate via patch synthesis + optical flow; motion from source footage. Keyframe every 10–20 frames (10–15 smooth), add at breaks/cuts; alignment critical; split tracks when face/background move differently.
- FFmpeg `deflicker` fixes **luminance only**: `deflicker=size=10` mode `am` default; cannot fix boiling/drift/colour. Numeric-mode recipes (`mode=2`) conflict with tested results — folklore. Force CFR with `fps` filter first if timing irregular.
- RIFE 2× default repair (4× available, `--scale=0.5` at 4K); warps on fast motion/thin structures — inspect and drop failed interpolated frames.
- Temporal upscalers beat per-frame image upscalers (which add a second flicker layer).

## Defect taxonomy and repair

Root cause: models paint statistical plausibility, not rules — finger count, spelling, counting, reflection geometry fail first.

| Defect | First repair |
|---|---|
| Hands (extra/fused fingers, thumb side, melt into props) | Inpaint one hand at a time incl. wrist; DWPose/HandRefiner scaffold |
| Anatomy (extra limbs, crossed eyes, teeth) | Face/eye detailer; region inpaint; pose ControlNet re-gen |
| Physics (floating, melting, wrong cause-effect) | Re-stage simpler; first/last frame; cut before failure |
| Occlusion fusion | Separate subjects in staging; mask boundary; depth control |
| Reflections/shadows contradicting light | Avoid mirror hero shots; inpaint reflection; composite real reflection |
| Text/logo garble | Text-strong model, or blank surface + typeset in post; blur small background text deliberately |
| Counting >3–4 | Generate fewer, composite; regional prompts |
| Mark/jewellery flips | Asymmetry register QC; inpaint detail; detail callout reference |

Inpaint recipe: mask broken region + context (wrist/jawline), expand keypoint masks 15–20%; prompt only the region simply; denoise 0.3–0.5 touch-up, 0.5–0.75 replace, hands start 0.4–0.6 (0.65–0.85 rebuild under ControlNet); only-masked crop at full resolution; soft masks feather seams; 3–4 variations, then widen mask/change model instead of re-rolling. ADetailer/FaceDetailer + hand detectors for small faces/routine cleanup; manual inpaint for hero defects. Folklore: "negatives cut hand defects 50–60%", "inpainting fixes 90%" — unsourced.

Face swap/restoration: inswapper_128 is fixed 128×128 (soft, needs restore). GFPGAN v1.4 safe default; CodeFormer stronger, `codeformer_weight` 0–1 default 0.5 (lower = stronger restoration/less faithful; 0.6–0.75 keep texture); GPEN for large faces. `face_restore_visibility` start 0.8–0.9, 0.65–0.80 after swaps. Restoration invents detail — heavy restore drifts likeness. Hybrid: adapter/LoRA → swap → moderate restore → low-denoise detailer (stills only). Consent + licence rules apply.

Prevention staging beats prompting: hands in pockets/holding large objects, no interlocked fingers or hand-to-face contact, hands larger in frame.

## QC checklist and escalation

Stills: face vs master at 100% (eyes/jaw/marks/parting side), hands (count/thumb/wrist/contact), outfit (colour/fastenings/asymmetry/footwear), prop/logo, shadow direction vs light, reflections, every text string read aloud, recipe archived.
Video: sample 0/25/50/75/100% + head-turn moments; identity at profile/expression peaks; seam pulse; outfit/prop stability; occlusion boundaries; background boiling; mark usable duration (drift start = cut point).

Escalation when identity will not hold: better reference coverage → adapter weight/window by shot distance → low-strength LoRA under adapter → train/re-train LoRA with corrected captions → separate generation + inpaint/swap finish → re-stage the shot. Some shots are outside the tool's envelope; no setting fixes them.

## Confidence

Knows: stack, settings, defect/repair system with documented/consensus/folklore flags. Can execute: bible design, reference sets, QC, repair design; LoRA/adapter execution needs a suitable GPU (not available locally — Guide 38 open-source limits). Tested: drift observed and edited around in production; 5-scene consistent-character assignment not yet passed.
