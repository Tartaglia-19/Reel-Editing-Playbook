# 09 · Frame Generation & Upscaling

> Scope: raising frame rate (interpolation) and resolution (super-resolution /
> restoration) of footage that already exists. Generation itself is Guides
> 06/35/38; identity consistency is Guide 37; the base quality order is
> Guide 02; mobile equivalents are Guide 21; CPU-only limits are Guide 26.
> Evidence labels: **[official]** vendor/project docs or licence files,
> **[study]** peer-reviewed or benchmark paper, **[consensus]** repeated
> practitioner workflow, **[heuristic]** a working rule, not measured.
> Model versions and licences below were checked against project pages in
> January 2027; re-verify before commercial use — they change.

## First principle: both operations invent data

- Interpolation invents *time*: frames that were never captured.
- Super-resolution invents *space*: pixels that were never captured.
- **[study]** The perception–distortion trade-off (Blau & Michaeli, CVPR 2018) proves restoration cannot maximise fidelity to the original and perceptual realism at once. Sharper-looking output is, past a point, *less* faithful output: invented texture, invented faces, invented text.
- Practical consequence: choose the mildest enhancement that reaches the delivery size. A clean 2× usually beats a heroic 4× **[consensus]**.
- Never enhance to fix a content defect (wrong face, extra finger, garbled logo). Enhancement makes defects sharper and more confident. Repair or re-stage first (Guide 37), then enhance (Guide 38 operating rule 7).

## Terminology

| Term | Meaning |
|---|---|
| Optical flow | Per-pixel motion vectors between two frames |
| Warping | Moving pixels along flow to a new time/position |
| Occlusion | Background revealed or hidden by a moving object; no source pixel exists for it |
| Ghosting | Semi-transparent double image where two warps were averaged |
| Temporal flicker / boiling | Texture that changes frame to frame although the scene does not |
| Tile | A cropped patch processed alone, then stitched, to bound memory |
| Fidelity weight | A dial trading faithfulness to input against invented detail |
| CFR / VFR | Constant / variable frame rate; interpolate only from CFR |

## Model map — interpolation

### Practical-RIFE (default choice)

- **[official]** MIT licence for code *and* the linked model downloads.
- **[official]** Current checkpoints include 4.26 (Sep 2024) and 4.25.lite; **4.25 remains the authors' default recommendation**, and 4.24+ is noted as suitable for post-processing diffusion-generated video. Older advice naming "RIFE v4.6" as current is stale — 4.6-era models survive mainly inside ncnn/Vulkan ports.
- **[official]** CLI shape: `inference_video.py --multi=2 --video=in.mp4` (2×), `--multi=4` (4×), `--exp` sets multiplier to 2^exp, `--fps` overrides output rate, `--scale=0.5` (or `--UHD`) is recommended for 4K input — flow is estimated at half resolution, which also calms warping.
- **[official]** The repo now publishes a small sampled benchmark (64 cases each: Vimeo, Vimeo7, ATD; LPIPS, CPU latency). In that sample 4.18 scored lowest mean LPIPS and 4.25/4.26 were close behind. Treat this as a 64-case sample, not a universal ranking **[heuristic]**.
- Scene cuts: do not assume any interpolator "handles cuts". Split the clip at cuts, interpolate each shot, rejoin **[consensus]**. Some wrappers add duplicate/cut detection; verify on your exact build.

### FILM (large motion, stills pairs)

- **[official]** Google Research, ECCV 2022, Apache-2.0, TensorFlow 2. The repository is **archived / read-only** and "not an officially supported Google product" — plan for frozen dependencies (old CUDA / TF versions), not updates.
- **[official]** Designed for large motion between near-duplicate photos; one network, no separate flow/depth models. Pretrained variants: L1, Style, VGG (loss type). Style is the usual demo default.
- **[official]** Recursive doubling: `--times_to_interpolate n` produces roughly 2^n intervals, so frame counts jump 2×/4×/8×… — awkward for arbitrary target rates. High-resolution support is patch-based (`--block_height/--block_width`), which can seam **[consensus]**.
- Claims that FILM is simply "smoother than RIFE" or uniquely ghost-prone at cuts are **unverified**; both fail at cuts and occlusions. Choose FILM for large displacement between stills, RIFE for video pipelines.

### FFmpeg minterpolate (no-model fallback)

- **[official]** Built into FFmpeg; `mi_mode=mci` is motion-compensated, `blend` cross-fades, `dup` repeats. Scene-change detection `scd=fdiff` is on by default with `scd_threshold=10` (0–100): raise it if fast pans stutter (mistaken for cuts), lower it if cuts smear.
- CPU-only and slow; quality below RIFE on fast/occluding motion, fine for gentle moves and for machines with no GPU (Guide 26) **[consensus]**.

## Model map — super-resolution and restoration

### Real-ESRGAN (general-purpose default)

- **[official]** BSD-3-Clause repository. Released weights include `RealESRGAN_x4plus` (photos, 4×), `RealESRGAN_x2plus` (2×), `RealESRGAN_x4plus_anime_6B` (anime/illustration), `RealESRNet_x4plus` (smoother, less invented texture), `realesr-general-x4v3` / `-wdn-x4v3` (small, denoise-strength blend), `realesr-animevideov3` (anime video frames, ncnn build).
- **[official]** `--outscale` arbitrary factors are a Lanczos resize *after* the network, not native arbitrary-scale inference.
- **[official]** Python inference defaults: `tile=0` (no tiling), `tile_pad=10`, `pre_pad=10`. The ncnn-Vulkan build defaults tile to auto (`-t 0`, minimum 32) and runs on Intel/AMD/NVIDIA via Vulkan. **Correction:** "tile 400" found in older notes is GFPGAN's background tile default, not a Real-ESRGAN default.
- Per-frame Real-ESRGAN on video invents texture independently each frame → boiling/shimmer. Prefer temporal/video models for moving footage; if per-frame is the only route, keep scale ≤2× and add grain after (Guide 38) **[consensus]**.

### SwinIR and HAT (fidelity-leaning transformers)

- **[official]** Both Apache-2.0 repositories (SwinIR also builds on Swin Transformer and KAIR code — their licences apply too). Neither page states separate terms for pretrained weights or training data; that gap is a commercial-use question, not a clearance.
- **[study]** SwinIR (2021) covers classical SR (×2/×3/×4), lightweight SR, real-world SR, denoising and JPEG-artefact removal. It is not specifically a "text/graphics" model; text often survives better because these models invent less than GAN restorers **[heuristic]**.
- **[study]** HAT (CVPR 2023; journal extension 2025) beats SwinIR on classical SR benchmarks at similar size (e.g. about +0.5 dB PSNR on Urban100 ×4 in the paper). PSNR leadership ≠ best-looking reels: benchmark SR is trained on bicubic-downsampled clean images, unlike compressed phone footage. "Best quality, slowest" is **unverified** as a blanket claim; test on your footage class.
- Use case: stills, posters, thumbnails, and footage where invented texture would be a defect (product labels, documents, faces at rest).

### GFPGAN and CodeFormer (face restoration — handle with care)

- **[official]** GFPGAN v1.4 exists ("slightly more detail and better identity than V1.3"); v1.3 is more natural but softer and can shift identity, v1.2 sharper but sometimes unnatural. Note the README inference options have lagged the model zoo — check the exact script accepts the version you pass.
- **[official]** GFPGAN code is Apache-2.0 *except listed third-party components* (including a StyleGAN2 licence and CC BY-NC-SA material), and no separate weights licence is clearly stated. Do not describe it as unconditionally commercial-safe; read the LICENSE file in full.
- **[official]** CodeFormer (NeurIPS 2022) is **NTU S-Lab License 1.0 — non-commercial**. Paying a hosted API for GPU time does not change the model licence. Its fidelity weight `w` runs 0–1: smaller `w` = higher invented quality, larger `w` = closer to input; authors' examples use 0.5 (aligned) and 0.7 (whole image). Working band for real people 0.6–0.85, blended back, never full-frame replacement (Guide 37) **[consensus]**.
- Both operate on an aligned ~512×512 face crop and paste back. On video, per-frame restoration flickers and can drift identity; use sparingly, on locked-off shots, or not at all **[consensus]**. `--only_center_face` (GFPGAN) limits damage in multi-face frames.

### SeedVR2 (temporal diffusion restoration — the modern video route)

- **[official]** Real, current: ByteDance Seed, ICLR 2026, Apache-2.0 for code and 3B/7B weights. One-step diffusion restoration, so it sees time, unlike per-frame image models — the right shape for video.
- **[official]** The authors warn it can *over-generate detail* on lightly degraded input (their example: 720p AI-generated video), giving oversharpened results, especially at small resolutions such as 480p; heavy degradation and very large motion can also fail. More enhancement is not automatically better — A/B against 2× Real-ESRGAN and against no enhancement **[heuristic]**.
- **[official]** Reference inference assumes data-centre GPUs: one H100-80G for 100 frames at 720×1280; four for 1080p/2K with sequence parallelism. Consumer-GPU routes exist via community ComfyUI nodes (quantised FP8/GGUF, block offload, VAE tiling; roughly ≤8 GB with heavy offload, 12–16 GB FP8, ≥24 GB FP16) — those tiers are **[consensus]**, not vendor guarantees, and node version numbers (e.g. "2.5.x") are the node's, not a SeedVR2.5 model. No official SeedVR2 successor was verified at writing; treat successor claims as **unverified** until the project page shows them.
- Temporal chunking can seam at chunk boundaries: overlap chunks and inspect joins frame by frame **[consensus]**.

## Frame-rate maths (get this exact)

- Integer multipliers keep every original frame and space invented frames evenly: 24→48, 25→50, 30→60, 16→32. Prefer them **[consensus]**.
- Non-integer targets (24→60 = 2.5×) force uneven invented-frame spacing or resampling; motion cadence pulses. If 60 fps delivery is mandatory, generate/capture at 30 and double, rather than 24→60.
- Slow motion: `slowdown = interpolated_fps ÷ playback_fps`; `output_duration = input_duration × slowdown`. Example: 30 fps clip, interpolate ×4 → 120 fps of motion, play at 30 fps → 4× slow motion, 4× duration. Play the same file at 60 fps → 2× slow motion. Interpolate first, retime second; never ask an editor's speed ramp to invent the missing frames implicitly.
- Frame-count check: N input frames at multiplier m give about (N−1)×m + 1 frames (endpoints shared). A 5 s, 30 fps clip (150 frames) at ×2 is 299 frames ≈ 4.98 s at 60 fps — trim handles accordingly instead of discovering drift against audio.
- Broadcast rates are fractions (23.976 = 24000/1001, 29.97, 59.94). Doubling 23.976 gives 47.952, not 48. Keep the fraction through the pipeline or audio sync walks **[official]** (container timebase).
- Motion blur: real 24 fps at a 180° shutter exposes each frame for ~1/48 s. Interpolated frames are usually sharp, so 24→48 can look "video-like" (soap-opera effect) even when artefact-free. Adding a touch of motion blur / frame blending after interpolation, or simply delivering at the native rate, is often the honest fix **[consensus]**. Do not auto-convert cinematic 24 fps to 60 fps (Guide 38).

## Interpolation artefacts — taxonomy and first repairs

| Artefact | Cause | First repair |
|---|---|---|
| Ghost / double edge | Flow error; two warps averaged | Lower multiplier; `--scale=0.5` on 4K; try other model |
| Warped limbs, melting hands | Non-rigid motion, occlusion | Shorten shot; cut before failure; re-stage (Guide 51) |
| Background swim around subject | Occlusion boundary flow | Mask subject/background separately; reduce motion |
| Cut smear / morph through edit | Interpolating across a cut | Split at cuts; enable scene detection |
| Flicker on text, fences, water | Fine repeating detail, aliasing | Avoid interpolation; upscale-only; add grain |
| Cadence pulse | Non-integer fps conversion | Integer multiplier; CFR source |
| Duplicate-frame stutter | VFR source, dropped frames | Conform to CFR first; fix duplicates before model |
| Sharp-but-wrong slow motion | No motion blur in invented frames | Post motion blur; lower slowdown factor |

- **[study]** Ghosting and blur in interpolation trace to unavoidable motion-estimation errors plus averaging misaligned features; errors grow with displacement, occlusion and resolution. Expect failure first at hands, hair, spokes, rain, confetti and fast pans.
- Inspect invented frames specifically: step through at 100% and look only at frames that did not exist in the source **[heuristic]**.

## Order of operations (reconciles Guides 02 / 21 / 26 / 38)

Quality-first order for AI or phone footage destined for a reel:

1. Probe: resolution, fps (exact fraction), codec, colour space (02).
2. Conform to CFR; split at scene cuts.
3. Stabilise, then denoise (02: stabilisation crops; upscaling noise makes HD noise). Mild denoise, A/B a 5–10 s sample.
4. Repair content defects (Guide 37) — before any enhancement.
5. Temporal restoration/upscale of the *real* frames (SeedVR2-class), or per-frame SR for stills/locked shots. 2× before 4×.
6. Face restoration only if needed, blended, after background upscale.
7. Interpolate last, from the cleanest real frames, integer multiplier, only if higher fps or slow motion is actually required (38). Interpolate-first is cheaper (fewer pixels per invented frame) and is acceptable for previews, not masters **[consensus]**.
8. Grade, then sharpen lightly, then grain (grain after enhancement hides banding and boiling; sharpening before upscale amplifies artefacts — Guide 02).
9. Encode once: 1080×1920, CRF 17–18, `yuv420p`, faststart, −14 LUFS (repo export standard). Force `yuv420p` after AI stages, which may output RGB or 4:4:4 that platforms handle badly **[consensus]**.
10. Mobile route (Guide 21): if editing on-phone, export the cleanest master the app allows and do enhancement before import; phone "AI enhancement" toggles on export usually oversharpen — disable and compare.

## Tiles, memory and speed

- Memory scales roughly with tile area × scale². Halving tile side quarters per-tile activations but quadruples tile count and seams.
- **[official]** Real-ESRGAN: start `tile=0`; on out-of-memory, tile 512 → 256 → 128, keeping `tile_pad≈10` (raise pad if seams show, at memory cost). Half precision (`half=True`) roughly halves activation memory on supported GPUs; verify no banding on skin.
- **[official]** RIFE at 4K: `--scale=0.5`. FILM at high resolution: `--block_height/--block_width` patches. SeedVR2: quantisation + block offload + VAE tiling trade speed for VRAM (tiers above).
- Seams are a QC item, not a surprise: check tile borders on flat areas (sky, walls) and chunk joins on faces **[heuristic]**.
- CPU-only reality (Guide 26): minterpolate and small SR models run; RIFE/Real-ESRGAN video and SeedVR2 are GPU jobs. Budget render time per finished second, including failed passes, before promising a deadline **[consensus]**.
- Preview discipline: run the exact pipeline on 2 s (or the hardest 2 s: fastest motion + face + text) before the full render. A pipeline that fails the hard 2 s will fail the minute **[heuristic]**.

## Quality control — and why VMAF does not belong here

- **[official]** VMAF is a *full-reference* metric: it compares a distorted video against a pristine reference of the same content, frame-aligned, under a named viewing model (1080p at 3H, phone, 4K…), and was designed around compression/scaling artefacts.
- Therefore "VMAF 80–95 vs source is healthy" (older note) is **invalid for enhancement**: an upscaled/interpolated file differs in resolution and frame count from its source, there is no pristine reference of the *enhanced* result, and sharpening-style enhancement can inflate VMAF without improving fidelity (the reason Netflix publishes a no-enhancement-gain variant). Never quote a VMAF number without its model name; never compare scores across models.
- Legitimate VMAF use here: comparing *encodes of the same enhanced master* (CRF/bitrate choices) against that master **[official]**.
- Enhancement QC instead: side-by-side at 100% and phone size; blink comparison (toggle before/after) on faces, text and hands; frame-step invented frames and chunk/tile joins; play muted at full speed for boiling; check identity against the approved still (Guide 51).
- Score with the Guide 38 rubric (any critical failure rejects); record model, version, weights file, settings and licence check in the project log so the result is reproducible after model updates.

## Mistakes that waste renders

- Upscaling 4× then downscaling to 1080×1920 "for quality" without an A/B — often just slower, sometimes worse (oversharpening).
- Interpolating an already-smooth 30 fps reel to 60 fps by default.
- Face-restoring every frame of a moving shot (flicker + identity drift).
- Treating a community node's version, a hosted API, or a model-card badge as the licence. Read code licence, weights terms and dataset terms separately; CodeFormer stays non-commercial on any host.
- Quoting PSNR/LPIPS benchmark wins as proof a model suits compressed vertical footage. Benchmarks rank methods on their datasets only.
- Enhancing before cutting: enhance only the shots that survive edit.

## Advanced notes

- **Blend, don't replace:** composite enhanced over original at 50–80% opacity, or mask enhancement to faces/subject only; the original's grain and micro-contrast often read as "real" **[consensus]**.
- **Downscale finish:** upscale 2×, then downscale to delivery size with Lanczos — a cheap anti-aliasing/sharpening balance; A/B it.
- **Selective interpolation:** interpolate only the slow-motion beat; keep dialogue/action at native cadence to avoid soap-opera drift.
- **Flow-guided repair:** drop individually failed invented frames and duplicate neighbours; one held frame beats one melted frame.
- **Colour first:** fix white balance/exposure mismatches before enhancement; restorers bake colour errors into invented texture.

## Assignment (pass criteria)

Take one 5–10 s clip with a face, fast motion and a hard cut. Produce:
(a) native-rate 2× temporal/per-frame upscale, (b) integer 2× interpolation, (c) 4× slow motion from the same source. Log model, version, licence, settings, render time and every artefact found. Pass: cuts are clean (no smear), no ghosting visible at phone size, identity unchanged in blink comparison, frame counts match the maths above, and you can state which version you would ship and why — or that none should ship.

## Confidence

Knows: model map, licences and limits above with evidence labels; frame-rate/slow-motion maths; order of operations across Guides 02/21/26/38. Can execute: pipeline design, artefact diagnosis, QC. Tested: CPU fallback path (Guide 26); GPU models not run on local hardware for this guide — settings are documented/consensus, and the assignment above is the test that would change that.

## References

- Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- RIFE paper: https://arxiv.org/abs/2011.06294
- FILM: https://github.com/google-research/frame-interpolation · https://arxiv.org/abs/2202.04901
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- SwinIR: https://github.com/JingyunLiang/SwinIR
- HAT: https://github.com/XPixelGroup/HAT
- GFPGAN: https://github.com/TencentARC/GFPGAN
- CodeFormer: https://github.com/sczhou/CodeFormer
- SeedVR / SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Perception–distortion trade-off: https://arxiv.org/abs/1711.06077
- VMAF: https://github.com/Netflix/vmaf
- FFmpeg minterpolate scene detection: https://mediacoding.dev/library/create-slow-motion-with-minterpolate-frame-interpolation
