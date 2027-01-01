# Frame Generation & Upscaling

## The enhancement pipeline
```
Base generation (16 fps, 768×1360)
  → Real-ESRGAN super-resolution (2×–4×)
  → GFPGAN face restoration
  → RIFE frame interpolation (→ 60 fps)
  → FFmpeg encode (CRF 17–19, preset slow)
```

## Model choices
- **Real-ESRGAN x4plus** — live-action default. **anime6b** — animation. **SwinIR** — text/graphics. **HAT** — best quality, slowest.
- **GFPGAN** — eyes, teeth, skin micro-detail on bounded faces.
- **RIFE** — handles scene cuts. **FILM** — slightly smoother, but ghost frames on cuts.
- Target integer multiples for clean math (24 → 48 fps, not 24 → 60).

## Slow motion
Interpolate first, then retime 2×/4×/8×. Hold frames across detected scene cuts instead of morphing through them.

## Quality control
- Preview 2 seconds of the exact pipeline before the full render.
- VMAF against source: 80–95 is the expected range.
- Force `-pix_fmt yuv420p` after AI upscale.
- Check model licenses before commercial use; pin exact model versions.

## Practical settings
- Real-ESRGAN tile size 400 default; drop to 200 when VRAM-bound.
- GFPGAN v1.4, `--only_center_face` for portraits; blend restored face back, never replace the whole frame.
- RIFE v4.6 handles scene cuts; check FILM output for ghost frames at cuts.
- VMAF 80–95 vs source is healthy; below 80 means a stage is hurting more than helping.
