# Quality Pipeline

Order matters more than the tool. Every restoration step either removes damage or amplifies whatever it is fed — run them in the wrong order and you
polish the noise, sharpen the compression blocks and upscale the shake. This guide is the practical reference for taking any source to a clean
1080×1920 upload master. Colour science: [39](39-colour-science.md) · grading workflow: [40](40-colour-grading-workflow.md) · platform colour/ sound:
[42](42-colour-sound-platforms.md) · upscaling/frame generation: [09](09-frame-generation-upscaling.md) · optics/codecs:
[47](47-optics-and-digital-imaging.md) · commands: [16 FFmpeg Recipes](16-ffmpeg-recipes.md).

Evidence labels: **[study]** peer-reviewed/large-sample · **[official]** publisher or standards documentation · **[consensus]** convergent
professional practice · **[heuristic]** working rule of thumb. Anything else is flagged **unverified** where it appears.

## 1. The pipeline at a glance

| # | Stage | Why here | Skip when |
|---|---|---|---|
| 1 | Probe & diagnose | You cannot fix unnamed damage | Never |
| 2 | Deinterlace (if interlaced) | Every later filter assumes whole frames | Progressive source |
| 3 | Stabilise | Introduces crop/zoom; do it before scaling decisions | Locked-off or intentional shake |
| 4 | Denoise / deblock / deband | Upscalers and sharpeners amplify noise and blocks | Clean source |
| 5 | Colour-space conversion (HDR→SDR if needed) | Tone mapping needs the original range intact | Already SDR BT.709 |
| 6 | Scale / upscale to target | One resampling, as late as practical | Already 1080×1920 |
| 7 | Grade & shot-match | Consistent exposure/white balance across clips | Single clip, already matched |
| 8 | Sharpen (mild, last spatial step) | Sharpening earlier bakes halos into every later stage | Source already crisp |
| 9 | Grain (optional, very light) | Masks banding after platform recompression | Clean gradients, no banding risk |
| 10 | Loudness-normalise audio | Independent of picture; measure the final mix | — |
| 11 | Encode + QC | CRF master, then verify what you actually made | Never |

Hard rules behind the table: stabilise before upscale (crop), denoise before upscale (else you manufacture HD noise), sharpen last, and state the
source limit plainly — a soft 720p clip will never match a real photo's detail, and pretending otherwise wastes hours. [consensus]

## 2. Probe and diagnose

```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,\
color_space,color_transfer,color_primaries,color_range,field_order \
  -of default=noprint_wrappers=1 in.mp4
```

Read: resolution, frame rate (constant or variable?), pixel format/bit depth, colour tags, interlacing. Untagged colour (`unknown`) is a finding, not
a detail — decide what the source most likely is before converting. [official: ffprobe fields]

Diagnose damage before choosing filters [consensus]:

| Damage | Looks like | Repair stage |
|---|---|---|
| Sensor noise | Speckle changing every frame, worst in shadows | Denoise (§5) |
| Compression blocks | Grid of squares in gradients/motion | Deblock, then denoise |
| Ringing / mosquito noise | Ripples crawling around edges and text | Denoise (mild) |
| Banding | Visible steps in skies, walls, fades | Deband + grain, 10-bit path |
| Interlace combing | Teeth on moving edges | Deinterlace (§3) |
| Shake | Whole-frame jitter | Stabilise (§4) |
| Softness | Edges without snap | Sharpen (§8) or AI upscale (guide 09) |
| Colour cast / mismatch | Whites orange, blue or green; clips disagree | Grade/match (§7) |

Measure, don't guess: `idet` reports interlacing, and test encodes on a 5–10 s representative sample (hardest motion, darkest shadows) beat committing
a slow filter to a full clip. [consensus]

## 3. Deinterlace

Only if `field_order` or `idet` says the source is interlaced. `bwdif` is the quality default; `mode=send_frame` keeps the original frame rate,
`send_field` doubles it (50i → 50p) for smoother motion. [official]

```bash
ffmpeg -i in.mp4 -vf "bwdif=mode=send_field:parity=auto" -c:v libx264 -crf 16 out.mp4
```

Never deinterlace progressive footage "just in case" — it softens detail for zero benefit. [consensus]

## 4. Stabilise (two-pass)

`vidstabdetect` analyses motion into a transform file; `vidstabtransform` applies a smoothed camera path. `smoothing=10` low-pass filters over 21
frames (10 each side); larger = smoother but slower to follow deliberate pans. `optzoom=1` zooms just enough to hide borders — that crop is why
stabilising precedes upscaling. [official]

```bash
ffmpeg -i in.mp4 -vf "vidstabdetect=shakiness=5:accuracy=9:result=transforms.trf" -f null -
ffmpeg -i in.mp4 -vf "vidstabtransform=smoothing=10:input=transforms.trf:optzoom=1,\
unsharp=5:5:0.8:3:3:0.4" -c:v libx264 -crf 18 -pix_fmt yuv420p out.mp4
```

The trailing mild `unsharp` compensates resampling softness from the transform. Watch edges for warping on strong shake; if borders swim, reduce
smoothing or accept some shake — over-stabilised footage with breathing edges looks worse than honest handheld. [consensus] Smoke-tested on synthetic
media (FFmpeg 9.1): both passes run, output valid. Quality on real shake is **not** verified by that test.

## 5. Denoise ladder

| Filter | Method | Speed | Use |
|---|---|---|---|
| `hqdn3d=4:3:6:4.5` | Spatial + temporal low-pass | Fast | Mild noise, default first try |
| `atadenoise` | Adaptive temporal averaging | Medium | Static backgrounds, locked shots |
| `nlmeans=s=1.0:p=7:r=15` | Non-local means: average similar patches | Slow | Better detail retention |
| `bm3d=sigma=3` | Block-matching + 3D transform shrinkage | Slowest | Heavy noise, archival |

Why the order of quality: non-local means weights pixels by patch similarity instead of neighbourhood distance, so edges survive averaging that would
blur them locally [study]; BM3D groups similar blocks and shrinks transform coefficients collaboratively, long a state-of-the-art baseline for
Gaussian denoising [study]. Caveats: FFmpeg's `bm3d` does no block matching unless `group` > 1 (its default), so default settings act more like a
transform filter than full BM3D [official]; `nlmeans` at 1080p can run near 1 frame/second on CPU — always sample first. [consensus]

Rules: start mild, A/B a 5–10 s sample at 100% zoom, protect skin texture and text. Every denoise trades detail for smoothness and cannot be undone
downstream. Temporal filters can ghost on fast motion — check the fastest pan, not just a still frame. [consensus] Smoke-tested: all four filters
above, chained into scale+sharpen+grain, ran cleanly on a noisy synthetic clip (FFmpeg 9.1).

## 6. Scale and upscale

- One resampling step, at the end of spatial processing. Repeated scaling compounds softness and ringing. [consensus]
- `scale=1080:1920:flags=lanczos+accurate_rnd` — Lanczos (windowed sinc, 3 taps by default) keeps edges crisper than bicubic on downscale and mild
  upscale, at some risk of ringing on hard graphics; bicubic is the softer, safer choice for noisy or text-heavy sources. `accurate_rnd` enables
  accurate rounding. [official]
- Upscaling adds pixels, not information. Classical scaling of a 540×960 source to 1080×1920 is presentational; AI super-resolution can synthesise
  plausible detail but can also invent wrong detail (faces, text) — methods and risks in guide 09. [consensus]
- `zoompan` needs headroom: scale to at least 2160×3840 before a zoom so the crop region still holds ≥1080×1920 real pixels; integer crop rounding at
  low resolution causes visible jitter. [consensus] Recipe and a corrected expression: guide 01 §8.

## 7. Colour: conversion, then grade

- Identify before converting: HDR sources report `color_transfer= smpte2084` (PQ/HDR10) or `arib-std-b67` (HLG) with `bt2020` primaries; SDR is
  `bt709`. Re-encoding HDR as if it were SDR gives washed-out, grey results — tone mapping is a conversion, not a re-tag. [official]
- HDR→SDR chain (needs an FFmpeg built with libzimg for `zscale`): linearise, float format, convert primaries, tone-map, re-encode as BT.709 with
  matching output tags. [official/consensus]

```bash
ffmpeg -i hdr.mp4 -vf "zscale=t=linear:npl=100,format=gbrpf32le,\
zscale=p=bt709,tonemap=tonemap=hable:desat=0,\
zscale=t=bt709:m=bt709:r=tv,format=yuv420p" \
-c:v libx264 -crf 18 -preset slow \
-color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
-c:a copy sdr.mp4
```

  `hable` preserves shadow/highlight detail at slight overall darkening; `mobius` keeps in-range colours closer; `reinhard` flattens detail.
  [official] This exact chain was **not** smoke-tested here (no HDR synthetic source prepared); verify on a 5 s sample before full renders.
- Grade after conversion, match before look: exposure and white balance consistent across clips first — nothing reads cheaper than a cool-blue clip
  beside a warm-orange one — then any creative look. Node order and scopes: guide 40. Eased motion for push-ins/pans (never linear): guide 22.
  [consensus]

## 8. Sharpen, then grain

- `cas=strength=0.4` (contrast-adaptive sharpening, strength 0–1) is a good default: it sharpens low-contrast detail more than hard edges, so halos
  are rarer than with `unsharp`. `unsharp=5:5:0.8:5:5:0` (luma amount 0.8, chroma untouched) is the classic alternative. [official]
- Order is measurable, not folklore: on a synthetic noisy clip, denoise-then-sharpen scored PSNR 22.90 dB vs 22.71 dB for sharpen-then-denoise against
  the clean reference (this guide's test, FFmpeg 9.1, test pattern — directional, not a universal constant).
- Grain last, light: `noise=alls=6:allf=t+u` (temporal + uniform) dithers gradients so platform recompression banding is less visible. It also costs
  bitrate — grain is high-frequency detail the encoder must pay for — so keep it subtle or skip it on clean sources. [consensus]

## 9. Encode: the upload master

Platform facts first: Meta's publishing API specifies 9:16 recommended, H.264/HEVC in MP4/MOV, progressive, 4:2:0, 23–60 fps, VBR ≤25 Mbps, AAC ≤48
kHz/128 kbps, ≤300 MB via API [official, as documented]. No official organic-upload bitrate is published; every upload is re-encoded regardless, so
the goal is a clean master, not a huge file. [official]

```bash
ffmpeg -i in.mp4 -vf "<pipeline>" -c:v libx264 -crf 17 -preset slow \
-pix_fmt yuv420p -r 30 -c:a aac -b:a 128k -movflags +faststart out.mp4
```

- CRF is constant-quality: 0 lossless, 23 default, 51 worst; 17–28 is the sane range and ~17–18 is visually near-lossless for most content. ±6 CRF
  roughly halves/doubles bitrate. [official]
- Preset trades encode time for compression efficiency at the same CRF: `slow` is a good master default, `medium` when iterating. [official]
- Correction to earlier versions of this guide: "CRF 17 ≈ 8–15 Mbps" is **not a property of CRF** — bitrate depends entirely on content (a static shot
  may use 2 Mbps, grainy action 25+). Quote bitrate only after measuring your file. **Unverified** as a general claim.
- Keep frame rate constant and native (30 or 60); do not convert 25 fps footage to 30 by duplication. `+faststart` moves the index to the front for
  progressive playback. [official/consensus]

## 10. Loudness

- Integrated loudness (LUFS, gated, whole programme) and true peak (dBTP, inter-sample) are the two numbers that matter. Broadcast delivery (EBU R
  128) is −23 LUFS ±0.5, max −1 dBTP [official]; short-form/social practice targets about **−14 LUFS, −1 dBTP** [consensus — platform targets are not
  all officially published; guide 42 tracks what is known per platform].
- Two-pass `loudnorm` measures first, then applies a linear gain when possible, preserving dynamics; single-pass dynamic mode can pump. Always append
  `aresample=48000` (loudnorm internally upsamples). [official]

```bash
ffmpeg -i in.mp4 -vn -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
# read input_i / input_tp / input_lra / input_thresh, then:
ffmpeg -i in.mp4 -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=<i>:\
measured_TP=<tp>:measured_LRA=<lra>:measured_thresh=<th>:linear=true,\
aresample=48000" -c:v copy -c:a aac -b:a 128k out.mp4
```

Smoke-tested: synthetic tone measured −21.75 LUFS, two-pass output re-measured at −14.00 LUFS, true peak −10.0 dBTP (FFmpeg 9.1). [tested]

## 11. QC: prove it, don't eyeball it once

1. Re-probe the output: 1080×1920, constant fps, yuv420p, BT.709 tags, duration and audio present. [official fields]
2. Watch at phone size, muted and with sound: banding in gradients, halos on text, ghosting after denoise, warped edges after stabilise.
3. If comparing encodes against a master, use a perceptual metric properly: VMAF is full-reference (needs the original), 0–100, and a score is
  meaningless without its model/viewing condition named [official]. PSNR/SSIM are cheaper sanity checks, weaker predictors of perceived quality.
  [study/consensus]
4. Check loudness on the final file, not the timeline (§10).
5. Keep the master; platform copies are disposable derivatives.

## 12. Worked example: noisy 540×960 phone clip → master

```bash
ffmpeg -i phone.mp4 -vf "hqdn3d=4:3:6:4.5,\
scale=1080:1920:flags=lanczos+accurate_rnd,cas=strength=0.4,\
noise=alls=6:allf=t+u" -c:v libx264 -crf 17 -preset slow \
-pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart master.mp4
```

Read it as the pipeline: denoise at native size (cheaper, and noise is not yet enlarged) → single Lanczos upscale → mild adaptive sharpen → light
grain → CRF 17 master. Add stabilise before `hqdn3d` if shaky (§4), swap in `nlmeans` if the sample test justifies the render time (§5), and run
loudnorm as its own measured step (§10) rather than guessing gain. This exact chain was smoke-tested end-to-end on synthetic noisy media (FFmpeg 9.1)
with each denoise variant substituted in turn.

## 13. Common mistakes

- **Sharpening before denoise/upscale:** amplifies noise and blocks into permanent halos. Fix: §1 order (measured in §8).
- **Grading before denoise:** bakes noise into colour decisions; shadows lifted in the grade reveal noise you then cannot remove cleanly.
- **Upscaling first "for quality":** every later filter runs 4× slower on enlarged artifacts. Process native, scale once, late.
- **CRF as a bitrate promise** (§9 correction) or CRF 12 masters that balloon file size for invisible gain. [official]
- **Re-tagging HDR as SDR** instead of tone mapping (§7): washed-out upload, blamed on the platform.
- **Single-pass loudnorm pumping**, or −14 LUFS applied to a broadcast deliverable that wanted −23 (§10).
- **Judging on a desktop monitor at 200%:** the audience sees a phone. QC at delivery size (§11).

## 14. Advanced

- **10-bit intermediates:** keep processing in 10-bit/float (`format=yuv420p10le` or `gbrpf32le` for tone mapping) and dither down to 8-bit only at
  encode; banding often originates in early 8-bit rounding, not the source. [consensus]
- **Deband before grain:** `deband`/`gradfun` smooth existing steps, grain then masks what remains; grain alone over strong banding just makes noisy
  steps. [consensus]
- **Per-shot settings:** denoise strength and sharpening that suit a daylight exterior will destroy a night interior. Sample per lighting setup, not
  per video. [consensus]
- **AI restoration order:** learned denoise/upscale models belong at stages 4/6 and obey the same ordering logic; evaluate faces/text for invented
  detail before trusting them (guide 09). [consensus]

## 15. Practical assignment

Take one flawed clip (noisy, shaky, soft or HDR — ideally two flaws).

1. Probe it and write the diagnosis table (§2) before filtering.
2. Build the chain in §1 order; A/B a 5–10 s sample for denoise and sharpen choices, with settings recorded.
3. Encode a CRF 17 master, loudness-normalise two-pass to −14 LUFS.
4. QC per §11 and re-probe the output.

**Pass criteria:** every stage justified by a diagnosed flaw (no cargo- cult filters); output verified 1080×1920/yuv420p/BT.709, constant fps;
measured loudness −14 ±0.5 LUFS, true peak ≤−1 dBTP; no visible halos, ghosting or warped edges at phone size; settings and sample comparisons
documented so the chain is reproducible.

## 16. Confidence

- **Knows:** pipeline ordering rationale, denoise algorithm differences, scaler/CRF/loudness standards, platform API limits — sourced above.
- **Can execute:** probe/diagnose, stabilise, denoise ladder, scale, sharpen/grain, CRF master, two-pass loudnorm, QC.
- **Tested:** FFmpeg 9.1 on synthetic media — all four denoisers, vidstab two-pass, Lanczos scale, `cas`/`unsharp`, grain, CRF encode, loudnorm
  measure→apply→re-measure (−14.00 LUFS), denoise-before- sharpen PSNR comparison. **Not tested here:** HDR tone-map chain, AI upscaling, and
  perceived quality on real footage — sample-test before production use.

## References

- FFmpeg filters documentation: https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/
- FFmpeg H.264 encoding guide (CRF/presets): https://trac.ffmpeg.org/wiki/Encode/H.264
- FFmpeg scaler documentation: https://www.ffmpeg.org/ffmpeg-scaler.html
- EBU R 128 loudness recommendation: https://tech.ebu.ch/docs/r/r128-2014.pdf
- Non-local means / BM3D overview: https://comp-photo-book.pages.dev/13-denoising-06-non-local-means-and-bm3d
- BM3D analysis and implementation:
  https://www.researchgate.net/publication/289990721_An_Analysis_and_Implementation_of_the_BM3D_Image_Denoising_Method
- VMAF (perceptual quality metric): https://github.com/Netflix/vmaf
- Instagram Reels export specifications summary: https://ercumentsaritas.com/en/blog/export-settings-for-instagram-reels/
