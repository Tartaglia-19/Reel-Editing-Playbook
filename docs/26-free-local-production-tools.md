# 26 · Free Local Production Tools (CPU-Verified)

> Snapshot: **2 January 2027**. A production stack that runs free and locally
> on a modest Linux VM (4 CPU cores, ~7–8 GB RAM, no GPU). Evidence labels:
> **[official]** project docs/licence read for this guide; **[study]**
> peer-reviewed or benchmark paper; **[consensus]** repeated practitioner
> workflow; **[unverified]** claimed, not confirmed here.
> Companions: [Guide 09](09-frame-generation-upscaling.md) (interpolation and
> super-resolution theory), [Guide 16](16-ffmpeg-recipes.md) (FFmpeg cookbook),
> [Guide 36](36-ai-image-models-verified.md) (hosted image models),
> [Guide 37](37-ai-consistency-systems.md) (identity repair),
> [Guide 51](51-photorealistic-image-to-video.md) (finishing AI stills).

## Principles

1. **Local tools process; they do not generate truth.** Segmentation, depth, transcription and separation extract structure from existing media. They cannot fix face drift, extra fingers or broken physics from
   generation.
2. **Model choice beats model tuning.** Pick the checkpoint trained for your subject before touching edge, threshold or guidance settings [consensus].
3. **Licence lives in the weights, not the wrapper.** A MIT tool can ship a non-commercial default model. Check the exact checkpoint every time.
4. **CPU budget is a design constraint.** ~7 GB RAM excludes heavy diffusion and large segmentation models; choose small or quantised checkpoints and process in chunks.
5. **Render frames, not movies.** Image sequences survive a crash; a half-written MP4 does not. Encode once at the end with FFmpeg.
6. **Verify on the final file.** Sync, loudness, captions and edges are checked on the exported video at phone size, not on the timeline.
7. **Pin versions.** Local stacks break silently when a library majors. Record tool + model + version in the project notes [consensus].

## Terminology

| Term | Meaning |
|---|---|
| ONNX / ONNX Runtime | Portable model format + inference engine; runs the same weights on CPU anywhere |
| Quantisation (int8) | Storing weights/compute in 8-bit; roughly 4× smaller than fp32, small accuracy cost |
| Alpha matte | Per-pixel opacity 0–1; soft values are what make hair and fur edges believable |
| Alpha matting | Refining a coarse mask into a matte using foreground/background colour statistics |
| Relative (inverse) depth | Near/far ordering without units; larger usually means nearer — never quote metres |
| Metric depth | Distance in metres, capped by the checkpoint (e.g. 20m indoor / 80m outdoor) |
| VAD | Voice-activity detection; skips silence before transcription |
| Word timestamps | Per-word start/end times; the input to caption highlighting and beat sync |
| Stem | One separated source (vocals, drums, bass, other) from a finished mix |
| SDR (dB) | Signal-to-distortion ratio for separation; higher is cleaner, dataset-bound |
| Optical flow | Per-pixel motion vectors between frames; interpolation warps along them |
| Headless | Running without a display/GUI (`blender -b`, CLI tools) — the only safe server mode |

## The stack (January 2027 versions)

| Job | Tool + version | Licence | Notes |
|---|---|---|---|
| Edit/render core | FFmpeg 9.1 "Gauss" (20 Nov 2026) [official] | LGPL/GPL per build | Cuts, captions, grade, loudness, beat sync. Check your build: `ffmpeg -version`, `-filters`, `-encoders` |
| Real 3D + render | Blender 5.3 (10 Nov 2026); 5.2 LTS to Jul 2028 [official] | GPL; your renders are yours | Headless Cycles CPU is the safe engine; EEVEE needs a GPU context. Vulkan is now the default backend on Linux/Windows |
| Background removal | rembg 2.0.100 + ONNX Runtime [official] | Tool MIT; **models differ** | Default `bria-rmbg` is non-commercial — always pass `-m` explicitly (see below) |
| Depth maps | Depth-Anything-V2-Small, 24.8M params [official] | Apache-2.0 (Small only) | Base/Large/Giant are CC-BY-NC-4.0. Depth Anything 3 exists; verify per-size licence before switching |
| Transcription | faster-whisper 1.2.1 on CTranslate2 [official] | MIT | int8 on CPU, word timestamps, Silero VAD. No diarisation built in |
| Text-to-speech | Piper `piper-tts` 1.9.x (OHF-Voice) [official] | Engine GPL-3.0-or-later; voices per-dataset | Draft/timing voice. Kokoro-82M (Apache-2.0) is the cleaner-licence alternative |
| Light upscale | OpenCV `dnn_superres` (FSRCNN/ESPCN/EDSR/LapSRN) [official] | Apache-2.0 (OpenCV) | Mild 2×; OpenCV 5.x uses ONNX models, classic `.pb` models need 4.x |
| Frame interpolation | FFmpeg `minterpolate` [official] | As FFmpeg build | Motion-compensated, no model. RIFE (MIT) is the GPU-quality step up |
| Audio separation | Demucs v4.1.0, `htdemucs` [official] | Code MIT; **weights licence unclear** | 4 stems at 44.1kHz WAV; CPU ≈1.5× track length per upstream estimate |

## Tool-by-tool rules

### FFmpeg 9.1 — the core everything passes through
- Recipes live in [Guide 16](16-ffmpeg-recipes.md); this guide only sets policy: probe first (`ffprobe`), master export 1080×1920, CRF 17–18, `yuv420p`, 30fps, faststart, −14 LUFS [official]/[consensus].
- 9.1 adds e.g. `fruc_vulkan` (NVIDIA optical-flow interpolation — GPU only, irrelevant on this VM) and security fixes; older branches got backports (9.0.3, 8.1.4, 8.0.4). Do not run an unpatched pre-9.1 build
  on untrusted media [official].
- `minterpolate=fps=60` is slow even at 720p (tens of seconds for a 3s clip in one published test [unverified] for your hardware): interpolate short clips, gentle motion only; fast occlusion tears.

### Blender 5.3 / 5.2 LTS — real geometry, CPU Cycles
- Prefer **5.2 LTS** for a pipeline you will not touch for months; 5.3 is the current feature release (Gaussian Splat import, Cycles glass dispersion, Vulkan default) [official].
- CLI flags execute **left to right**: file, engine, output path, format and frame range before `-a`/`-f`; Cycles device goes after `--`: `blender -b shot.blend -E CYCLES -o //out/frame_##### -F PNG -s 1 -e 90 -a
  -- --cycles-device CPU` [official].
- Render PNG/EXR sequences, assemble with FFmpeg. Some distro builds lack OpenImageDenoiser — if denoising errors, disable it or use the official build; do not silently ship noisy frames [consensus].
- Cycles CPU handles simple geometry, product turntables and text-in-3D well; photoreal city-scale scenes at 1080×1920 are hours, not minutes.

### rembg — always name the model
- **Correction to earlier versions of this guide:** since rembg 2.0.80 the default model is `bria-rmbg` (BRIA RMBG-2.0, ~1.0GB), licensed **non-commercial** (CC BY-NC 4.0 / paid agreement) and heavy enough to
  OOM on ~7GB RAM. Running bare `rembg i in.jpg out.png` is a licence and memory trap [official].
- Commercial-safe defaults: `u2net` (~176MB, Apache-2.0, fast batch), `u2net_human_seg` (people), `isnet-general-use` (~179MB, Apache-2.0, fine edges/hair), `u2netp` (~4MB, fastest), BiRefNet variants
  (MIT) where RAM allows [official].
- Edge workflow: model first, then one refinement — `-a` alpha matting (foreground threshold 240, background 10, erode 10 defaults), `-dc` colour decontamination for halos, or `-vm` ViTMatte where available.
  Stacking `-a` + `-dc` adds nothing; post-process-mask kills soft hair pixels [official]/[consensus].
- One independent CPU test (Oct 2026, AIM-500 mattes) found ISNet + ViTMatte the cleanest commercial-safe option at ~1.7s/image and u2net ~0.12s/image [unverified] on this VM — measure on your own frames.

### Depth-Anything-V2-Small — relative depth only
- Small (24.8M) is Apache-2.0; Base (97.5M), Large (335.3M) and Giant are CC-BY-NC-4.0. The encoder decides the licence, not the family [official].
- Output is relative inverse depth: white/large = nearer, no units. Use it for parallax, haze, depth-of-field masks and text-behind-subject; never quote distances [official].
- ONNX input sides must be multiples of 14; normalise RGB with ImageNet mean (0.485, 0.456, 0.406) / std (0.229, 0.224, 0.225); default inference size 518 on the long side [official].
- Video: normalise depth range across the whole clip (or smooth per-frame min/max) or the effect pumps frame to frame [consensus]. Metric-depth fine-tunes cap at 20m indoor / 80m outdoor and carry training-data
  licence caveats [official].

### faster-whisper — word timing for captions
- `WhisperModel("small", device="cpu", compute_type="int8")`, then `transcribe(path, word_timestamps=True, vad_filter=True)`. Segments are a generator — nothing runs until you iterate [official].
- Model sizes (OpenAI figures): tiny 39M, base 74M, small 244M, medium 769M, large-v3 1,550M, large-v3-turbo 809M; reference VRAM ~1/1/2/5/10/6GB. int8 CPU needs far less; small is the 7GB-RAM sweet spot, turbo the
  accuracy step if time allows [official].
- Feed 16kHz mono audio; set `OMP_NUM_THREADS=4` to match cores. Small models are rough on Hindi/Hinglish and code-switching — verify names and numbers against the audio, and lock language when you know it
  [consensus].
- No speaker diarisation: pair with pyannote/WhisperX only if the format needs speakers. Caption timing method: [Guide 05](05-captions.md) via [Guide 16](16-ffmpeg-recipes.md).

### Piper vs Kokoro — draft voice, licence first
- **Correction:** Piper is no longer the archived MIT `rhasspy/piper`. The maintained engine is `OHF-Voice/piper1-gpl`, **GPL-3.0-or-later**, package `piper-tts` 1.9.x; v1.9.0 renamed the import to
  `piper_tts` [official].
- Voices are **not** blanket-MIT (the Hugging Face tag conflicts with the project's own licensing docs). Each voice's MODEL_CARD names its dataset licence and fine-tuning chain; commercial use needs the whole
  chain permissive — check the project's commercial-use list per voice [official].
- Voice files: low 16kHz, medium/high 22.05kHz; a medium voice is ~60MB, high ~115MB. Fine for drafts, timing and scratch narration; not expressive narration or voice cloning [official].
- Kokoro-82M is the alternative when licence clarity matters: 82M params, Apache-2.0 code and weights, 54 preset voices, 24kHz output, ONNX builds ~88MB int8 / ~310MB fp32, CPU faster than real time [official].
  No cloning either; preset voices only.

### OpenCV super-resolution — mild, honest 2×
- `dnn_superres` implements EDSR, ESPCN, FSRCNN and LapSRN [official]. FSRCNN ×2 is fast and mild; EDSR is heavier and cleaner; none invents believable texture like diffusion upscalers ([Guide
  09](09-frame-generation-upscaling.md)).
- **Version trap:** classic tutorials use TensorFlow `.pb` models on OpenCV 4.x; OpenCV 5.x documentation uses `.onnx` models. Pin the pair (library + model format) together or the load fails [official].
- Upscale stills and short clips; per-frame video upscale on CPU is a batch job. A clean 2× beats a heroic 4× [consensus]; the perception–distortion trade-off means sharper past a point is less faithful [study].

### Demucs — stems, with a weights warning
- Maintained fork is `adefossez/demucs` (Meta repo archived 1 Jan 2025); v4.1.0 (Jul 2026), Python ≥3.10, models on Hugging Face [official].
- `htdemucs` (default) writes drums/bass/other/vocals as stereo 44.1kHz WAV; `--two-stems=vocals` gives vocals + no_vocals at the same compute; `htdemucs_ft` is ~4× slower for a small gain; `htdemucs_6s` adds
  guitar/piano (piano quality is poor per upstream) [official].
- Upstream CPU estimate ≈1.5× track length; GPU needs ≥3GB VRAM, ~7GB with defaults. On 4 cores, short clips are fine; full songs are a coffee break [official]/[consensus].
- Code is MIT, but upstream states the **pretrained weights licence is unclear** (research-only training data in the mix). Commercial release of stems is your legal call, not a settled permission [official].
- Reported quality (SDR 9.00dB, MUSDB HQ) is a 2022 benchmark on that dataset, not a promise on dense modern mixes [study].

## Step-by-step workflows

### A. Cutout over a new background (still or clip)
1. Extract frames if video (`ffmpeg -i in.mp4 frames/%05d.png`).
2. `rembg i -m isnet-general-use -a frame.png cutout.png` (people: `u2net_human_seg`; batch: `u2net`). Never rely on the default model.
3. Inspect hair/fur edges at 100% over both black and white; fix halo with `-dc`, chopped hair by dropping post-process-mask [consensus].
4. Composite over the background plate in FFmpeg/Blender; check edge colour spill against the new background, not the old one.

### B. Depth parallax / text-behind-subject
1. Run Depth-Anything-V2-Small once per keyframe (or per frame with a locked normalisation range for video).
2. Threshold depth into subject mask + background; place text between layers.
3. Displace layers by a few pixels only (2–8px at 1080×1920); large shifts tear edges where depth is wrong [consensus].
4. Feather mask edges 1–2px; verify no halo on the subject outline.

### C. Captions from word timestamps
1. Extract 16kHz mono WAV; transcribe with faster-whisper int8, `word_timestamps=True`, `vad_filter=True`.
2. Correct the transcript text first; keep the timings. Re-time only words you changed materially.
3. Build ASS/SRT with phrase grouping per [Guide 05](05-captions.md); burn or mux via [Guide 16](16-ffmpeg-recipes.md).
4. Watch the export muted: caption onset should land on the spoken word, not the segment start.

### D. Scratch narration and stem prep
1. Draft voice: Piper medium voice (licence-checked) or Kokoro preset; render per-sentence WAVs so retakes stay local.
2. Stems: `demucs --two-stems=vocals -d cpu clip.wav` for mashup/dialogue work; keep clips short on CPU.
3. Loudness-normalise the final mix in FFmpeg (two-pass loudnorm, [Guide 16](16-ffmpeg-recipes.md)); verify −14 LUFS on the export.

### E. Headless 3D insert
1. Build/animate the scene; set Cycles, CPU device, PNG sequence output.
2. Test-render 3 frames (first/middle/last) before the full range.
3. Render the sequence, assemble and grade in FFmpeg; keep the `.blend` and version note with the project.

## Decision table

| Situation | Choose | Avoid |
|---|---|---|
| Commercial cutout, 7GB RAM | rembg `isnet-general-use` / `u2net` | Default `bria-rmbg` (non-commercial, OOM risk) |
| Hair/fur edges | ISNet + alpha matting or ViTMatte | Post-process-mask (kills soft pixels) |
| Depth for parallax | Depth-Anything-V2-Small (Apache-2.0) | Base/Large weights in paid work (CC-BY-NC) |
| Captions, Hindi/Hinglish | faster-whisper small/turbo + manual correction | tiny/base; trusting raw output |
| Draft narration, paid project | Kokoro-82M, or licence-checked Piper voice | Any Piper voice without reading its MODEL_CARD |
| Stems for release | Demucs with legal review of weights | Assuming MIT code = MIT weights |
| 2× upscale, CPU | FSRCNN ×2 (pinned OpenCV+model pair) | Real-ESRGAN video on CPU (minutes/frame) |
| Frame-rate lift | `minterpolate` short gentle clips | Interpolating fast occlusion/action |
| 3D insert, no GPU | Blender Cycles CPU, PNG sequence | EEVEE headless; direct-to-MP4 renders |

## Common mistakes

- Running rembg without `-m` and shipping the non-commercial default model.
- Quoting depth values as metres, or letting per-frame normalisation pump.
- Treating Piper voices as MIT because a hub tag says so.
- Assuming Demucs stems are commercially cleared because the code is MIT.
- Mixing OpenCV 5.x with `.pb` super-resolution models (or 4.x with ONNX).
- Blender flags after `-a`, or `--cycles-device` before the `--` separator.
- Transcribing with tiny/base and publishing uncorrected names/numbers.
- Enhancing to fix a content defect — repair first, enhance after ([Guide 09](09-frame-generation-upscaling.md)).

## Advanced techniques

- **Batch with resumability:** process frame folders with skip-if-exists so a crash costs one frame, not the job [consensus].
- **Quantised everything:** int8 Whisper, int8 Kokoro, small depth and segmentation checkpoints keep the whole stack inside ~7GB if run sequentially, not concurrently.
- **Depth + matte fusion:** intersect the rembg matte with a depth threshold to reject background objects the segmenter kept [consensus].
- **Two-pass loudness and true-peak check** on every export ([Guide 16](16-ffmpeg-recipes.md)); local tools make this free — no excuse to skip it.
- **Version manifest:** one text file per project listing tool, model, checkpoint hash and licence; future-you is the auditor [consensus].

## Honest limits on CPU-only hardware

- Real-ESRGAN (BSD-3-Clause) and RIFE (MIT) are licence-clean but need a Vulkan/CUDA GPU for production speed; CPU paths take minutes per frame ([Guide 09](09-frame-generation-upscaling.md)).
- No local diffusion generation in this stack: hosted models are [Guide 36](36-ai-image-models-verified.md); local LoRA/ControlNet needs a GPU-class machine ([Guide 37](37-ai-consistency-systems.md)).
- TTS here is preset-voice only. Expressive narration and cloning are different tools with different consent/licence questions.

## Corrections to the previous version of this guide

- rembg's default model changed (2.0.80): `bria-rmbg`, non-commercial and ~1GB — the old "check the default model's licence" warning is now a hard rule to always pass `-m`.
- Piper moved and relicensed: GPL-3.0-or-later engine at OHF-Voice, voices licensed per training chain, not MIT.
- Demucs moved to the author's fork (v4.1.0); weights licence explicitly unclear upstream.
- Blender is at 5.3 (5.2 LTS current); FFmpeg at 9.1; faster-whisper remains 1.2.1 (Oct 2025) with CTranslate2 moving underneath it.
- OpenCV 5.x super-resolution uses ONNX models; `.pb` models are the 4.x era.

## Confidence

- **Knows:** January 2027 versions, model sizes, licence boundaries and CLI contracts above, each labelled [official]/[study]/[consensus]/[unverified].
- **Can execute:** cutouts, depth parallax, word-timed captions, scratch TTS, stem separation, headless Cycles sequences, FFmpeg finishing.
- **Actually tested:** the stack was installed and smoke-tested 2027-01-01 on this machine class (Blender Cycles still, rembg cutout, depth map, word-timestamp transcription, Piper voice, FSRCNN upscale,
  minterpolate clip, Demucs stems at roughly 6s compute per second of audio on 4 cores). Re-checked 2027-01-02: FFmpeg 9.1 is on the system PATH; Blender and the Python packages are not in the system
  environment, so the smoke tests stand as recorded, not re-run, for this rewrite.

## References

- FFmpeg: https://ffmpeg.org/
- Blender 5.3 release: https://www.blender.org/press/blender-5-3-release/
- rembg: https://github.com/danielgatis/rembg
- Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Piper (maintained): https://github.com/OHF-Voice/piper1-gpl
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- OpenCV dnn_superres: https://docs.opencv.org/5.x/extra_modules/dnn_superres.html
- Demucs (maintained): https://github.com/adefossez/demucs
- Companions: [Guide 09](09-frame-generation-upscaling.md), [Guide 16](16-ffmpeg-recipes.md), [Guide 36](36-ai-image-models-verified.md)
