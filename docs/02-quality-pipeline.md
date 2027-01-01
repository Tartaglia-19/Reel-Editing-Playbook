# Quality Pipeline

Order matters more than the tool. A reliable sequence:

1. **Probe** the source (resolution, fps, codec, colour space).
2. **Undo artifacts** — deinterlace, denoise, stabilize.
3. **Upscale** — lanczos or AI super-resolution.
4. **Grade** — consistent exposure and white balance across clips.
5. **Sharpen last** — `unsharp` or contrast-adaptive `cas`.
6. **Encode** — CRF 16–18, preset slow/medium, `yuv420p`, faststart.

## Hard rules
- **Stabilize before upscale** (stabilization introduces crop).
- **Denoise before upscale** — an upscaler on a noisy source produces HD noise.
- **Scale to at least 2160×3840 before `zoompan`** so the zoom has resolution headroom.
- Consistent exposure/white balance: nothing reads cheaper than one cool-blue clip next to a warm-orange one.
- Eased motion everywhere: push-ins and pans accelerate and decelerate, never glide linearly.
- State the source limit plainly. A 720p AI clip will never match a real photo's sharpness.

## Denoise ladder
| Filter | Speed | Use |
|---|---|---|
| `hqdn3d` | Fast | Mild, real-time-ish |
| `nlmeans=s=1.0:p=7:r=15` | Medium | Better quality |
| `bm3d` | Slow | Archival |
| `atadenoise` | Medium | Static backgrounds |

Start mild, A/B a 5–10 second sample, then commit. Every denoise trades detail for noise — you cannot un-denoise.

## Stabilize (two-pass)
```bash
ffmpeg -i in.mp4 -vf "vidstabdetect=result=transforms.trf" -f null -
ffmpeg -i in.mp4 -vf "vidstabtransform=smoothing=10:input=transforms.trf" out.mp4
```

## Numbers that matter
- Instagram recompresses everything; upload the cleanest master you can (CRF 16–18) so their encoder has detail to keep.
- 1080×1920 at CRF 17, preset slow ≈ 8–15 Mbps for busy footage — healthy for upload.
- Loudness −14 LUFS integrated, true peak −1 dBTP. Two-pass `loudnorm` beats single-pass.
- Grain hides banding after platform compression; a light `noise=alls=6` is cheap insurance.

## Filter order cheat sheet
`crop → denoise → scale (lanczos) → grade → sharpen (cas/unsharp) → grain → encode`
Sharpening before upscale amplifies artifacts; grading before denoise bakes noise into colour.
