# Free Local Production Tools (CPU-Verified)

A production stack that runs free and locally on a modest Linux VM
(4 CPU cores, ~7 GB RAM, no GPU). Every tool below was installed and
smoke-tested on that class of machine; anything that needs a GPU or a
paid account is listed as a limit, not a promise.

## The stack

| Job | Tool | Notes |
|---|---|---|
| Real 3D geometry + render | Blender (headless, Cycles CPU) | EEVEE needs a GPU context; Cycles CPU is the headless-safe engine. Render PNG sequences, assemble with FFmpeg. Some distro builds lack OpenImageDenoiser — disable denoising or the render errors out. |
| Background removal | rembg + ONNX Runtime | People: `u2net_human_seg`. Fine edges/hair: `isnet-general-use` with alpha matting. Fast batch: `u2netp`. Check the default model's licence before commercial use; U2Net/ISNet weights are Apache-2.0. |
| Depth maps | Depth-Anything-V2-Small (ONNX, Apache-2.0) | Relative inverse depth, not metres. Input sides must be multiples of 14; ImageNet normalisation. Smooth the depth range across video frames to stop pumping. |
| Transcription + word timing | faster-whisper (int8 CPU) | Word timestamps drive caption/beat sync. Feed 16 kHz mono float audio. Small models are fast but rough on Hindi/Hinglish — verify against the final file. |
| Text-to-speech | Piper TTS | Fully local voices. Fine for drafts and timing; not a replacement for expressive narration or voice cloning. |
| Light image upscale | OpenCV dnn_superres (FSRCNN x2) | Fast and mild. Pin OpenCV 4.x — the classic .pb super-resolution models break on OpenCV 5.x. |
| Frame interpolation | FFmpeg `minterpolate` | Motion-compensated, no model. Works on gentle motion; artefacts on fast occlusion. |
| Audio separation | Demucs (htdemucs, CPU) | Vocals/instrumental stems for mashups and clean dialogue. Slow on CPU; use short clips. |
| Edit/render core | FFmpeg | Cuts, captions, grade, loudness normalisation, beat sync. |

## Workflow rules learned

1. **Model choice beats model tuning** in segmentation: pick the model
   trained for your subject before touching edge settings.
2. **Alpha matting is the last 5%**: halos and hair edges are fixed by
   matting/colour decontamination, not by a bigger model.
3. **Depth is relative**: use it for parallax, haze and blur masks;
   never quote distances from it.
4. **Render frames, not movies**: image sequences survive a crash;
   a half-written MP4 does not. Encode once at the end.
5. **CLI flags execute left to right** in Blender: output path, format
   and frame range go before the render flag.
6. **Verify on the final file**: sync, loudness and captions are
   checked on the exported video, not on the timeline.

## Honest limits on CPU-only hardware

- Real-ESRGAN video upscaling and RIFE interpolation need a Vulkan/CUDA
  GPU for production speed; CPU paths take minutes per frame.
- Cycles CPU renders simple geometry well; photoreal city-scale scenes
  at 1080×1920 are hours, not minutes.
- ~7 GB RAM excludes heavy segmentation/diffusion models; choose
  small or quantised checkpoints.
- Local post tools do not fix AI-generation defects (face drift, hands,
  physics); they only process what generation produced.

## Confidence

Installed and smoke-tested 2027-01-01 on the machine class above:
Blender Cycles still, rembg cutout, depth map, word-timestamp
transcription, Piper voice, FSRCNN upscale, minterpolate clip.
Audio source separation (Demucs htdemucs CPU) verified: vocals +
instrumental stems, roughly 6 seconds of compute per second of audio
on 4 cores — short clips fine, full songs are a coffee break.
