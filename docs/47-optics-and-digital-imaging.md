# Optics & Digital Imaging — Aberrations, Sensors, Codecs

**Date:** January 2027 · **Scope:** curriculum Part 12 (optics/imaging half). Exposure and depth of field are in [Guide 25](25-photography-and-optics.md) and not repeated.
**Evidence labels:** `[OFFICIAL]` standards/manufacturer/platform · `[STUDY]` peer-reviewed/verification · `[CONSENSUS]` imaging physics · `[PRACTICE]` workflow guidance, numbers vary by device.
**Confidence:** Knows — taxonomy, maths, diagnosis below. Can execute — export presets, bitrate calculations, defect diagnosis, optical prompt language. Tested — not yet on a specific phone/account; readout times and platform encodes need controlled test clips, not copied tables.

> Core thesis: most "quality problems" are diagnosable by shape and location. Corner-only colour fringe, comet streetlights, steps in a sky, and shimmer around text are four different systems failing — lens, lens, quantisation, encoder — with four different fixes.

---

## 1. Optical aberrations

Five classical Seidel aberrations (spherical, coma, astigmatism, field curvature, distortion) plus chromatic aberration from dispersion. [CONSENSUS]

| Aberration | Signature | Worst where | Post fix |
|---|---|---|---|
| Spherical | Glow, veiled highlights, focus shift stopping down | Centre too, wide aperture | Poor — deconvolution limited |
| Coma | Point lights become comets, tails outward | Corners, fast wide lenses, night | Very poor — crop/stop down |
| Astigmatism | Point becomes line, then perpendicular line through focus | Off-axis | Poor — no single focus fixes both |
| Field curvature | Centre sharp/corner soft on flat wall (Petzval surface) | Wide/fast, flat architecture | Poor — focus midway, stop down |
| Distortion | Straight lines bow; sharpness may stay good | Frame edges | Good with lens profile (resample/crop cost) |
| Axial CA (LoCA) | Purple/magenta in front of focus, green behind; coloured bokeh edges | Fast lenses, backlit hair/branches | Partial desaturation; blur remains |
| Lateral CA | Red/cyan fringes growing toward corners, none at centre | Corners, wide lenses | Good — radially rescale channels |

Field-dependence diagnostic [CONSENSUS]: spherical is on-axis; coma grows ~linearly with field height; astigmatism/field curvature ~height²; distortion ~height³; lateral CA grows from centre; axial CA appears at centre and swaps colour through focus. So: centre softness ≠ corner quality; corner fringe = lateral CA; purple/green swap = axial CA; comet streetlight = coma, not "bad bokeh".

**Distortion types:** `D = 100 × (r′ − r)/r`. Barrel (magnification falls at edge, lines bow out; wide/phone ultra-wide, often 3–5%+ uncorrected), pincushion (lines bow in; telephoto zoom ends, ~0.5–2%), moustache (curve changes sign with radius — needs polynomial profile, one slider cannot fix it). [PRACTICE] Perspective convergence and stretched edge faces are **not** lens distortion and occur with a perfect lens; do not "fix" perspective with a distortion slider. Phone video is usually already ISP-corrected/cropped/sharpened; keep faces out of the outer ~15% of a wide frame. [PRACTICE]

**Mistakes:** sharpening coma (makes defect crisper, not smaller); judging corner sharpness on a 3D scene and blaming field curvature without a flat-target test; assuming correction is free; assuming an expensive lens has no aberrations — designers trade them against size, price, aperture, vignetting, flare.

## 2. Focus breathing, flare, diffraction

**Focus breathing:** effective focal length changes with focus distance; some stills primes shorten ~10–25% toward minimum focus, cinema primes are engineered near-zero. [PRACTICE] A rack focus appears to zoom. Mitigate: low-breathing lens, smaller pull, headroom for stabilising crop, in-camera compensation (costs resolution). Prompt: "rack focus with no change in framing, no focus breathing" — or deliberately "subtle breathing, framing tightens slightly" for vintage feel.

**Flare/ghosting:** uncoated air–glass surface reflects ~4% (Fresnel, n≈1.5); single MgF₂ coat ~1–1.5%; modern multilayer/nano <0.2–0.5% per surface. [CONSENSUS/OFFICIAL] Veiling glare lifts blacks and destroys shadow detail before recording — contrast in post cannot restore it. Ghosts are discrete reflected source images aligned through centre; streak flare implies anamorphic/filter/scratches, not a spherical lens. A cheap UV/ND filter adds two reflective surfaces — removing it is a valid night test. Phone rule: wipe the lens first; skin oil is accidental halation. Prompt by type and position: "small warm ghost opposite the streetlight, mild veiling glare, no anamorphic streak".

**Diffraction:** Airy disk `d = 2.44λN`; at 550 nm, `d(µm) ≈ 1.34N` — f/1.8 = 2.4 µm, f/8 = 10.7 µm, f/16 = 21.5 µm. [CONSENSUS] Gradual, not a cliff; relevant when the disk spans ≥~2 pixel pitches. Phone pixels ~1.0–1.4 µm native mean f/1.8 is already near diffraction scale, masked by computational sharpening. Myth rejected: "never beyond f/8" — optimum depends on pitch, output size, aberrations, focus error, motion. Stopping down trades aberrations against diffraction; peak MTF ("sweet spot", often 2–3 stops down) is where curves cross. [PRACTICE]

## 3. Sensor noise

Pixel converts photons to electrons (quantum efficiency), stores charge (full-well capacity), readout adds noise. EMVA 1288 standardises QE, saturation, dark noise, dynamic range, DSNU/PRNU. [OFFICIAL]

| Type | Scaling | Fix |
|---|---|---|
| Photon shot noise | σ = √N electrons; SNR = √N shot-limited | More light; fundamental |
| Read noise | ~fixed e⁻/read; good sensors ~1–5 e⁻ RMS | Analogue gain can help input-referred |
| Dark current | Grows with time; ~doubles every 5–10 °C | Shorter exposure, cooling, dark frame |
| Fixed-pattern (DSNU/PRNU) | Offset fixed; gain error grows with signal | Calibration; avoid extreme shadow lifts |
| Quantisation | Variance 1/12 DN² | Dither/grain masks banding |
| Chroma noise | Worse where a channel is starved (blue under tungsten) | Denoise chroma stronger than luma |

SNR examples [CONSENSUS]: 100 e⁻ → 20 dB; 1,000 e⁻ → 30 dB; 10,000 e⁻ → 40 dB. Quadrupling electrons only doubles SNR (+6 dB) — "just denoise" never equals collecting light. Dynamic range ≈ `20·log₁₀(saturation/noise floor)`; 10,000/2.5 e⁻ ≈ 72 dB ≈ 12 stops simplified. Raising ISO creates no photons: it amplifies, may reduce input-referred read noise, costs highlight headroom. ISO-invariance is camera/mode-specific — test, do not recite. Night phone video stacks frames and tone-maps: waxy skin + crunchy edges. Add light before denoise; lock exposure/focus so noise texture does not pump. Prompt: "fine luminance grain in shadows, no chroma blotches, natural skin texture" beats "ultra clean" (plastic skin).

## 4. Rolling shutter

Readout time (first row to last) ≠ exposure time. Effects: skew, jello, partial flash exposure, propeller deformation. Top-to-bottom shift `Δx = v × t_readout` (500 px/s × 20 ms = 10 px). [CONSENSUS] Bands [PRACTICE]: >25 ms obvious skew; 15–25 ms typical consumer; 8–15 ms good; <5 ms excellent; global shutter none (motion blur still set by exposure). Published per-camera millisecond tables often omit mode/crop and contradict each other — do not publish a precise value without mode, resolution, frame rate, method. Faster shutter reduces blur, **not** readout skew. Stabilisation moves the frame; it does not resample time. Pan slower, avoid tapping the phone mid-take. Prompt: "slight rolling-shutter skew on vertical poles during fast pan" or "global-shutter look, verticals stay vertical".

## 5. Moiré, aliasing, Nyquist, Bayer

Nyquist `f_N = 1/(2p)` = 0.5 cycles/pixel; p = 3.76 µm → ~133 lp/mm. [CONSENSUS] Detail above Nyquist folds back as false low-frequency pattern — moiré on fabric, brick, tiles, LED walls, screens. Bayer records ~50% green / 25% red / 25% blue; red/blue Nyquist is ~half the luma limit, causing false colour. An optical low-pass filter trades a little sharpness for far less moiré; phones rely on small pixels, binning, downsampling, computation. Video line-skipping and poor post downscaling create moiré absent in the master; sharpening before downscale worsens it. Capture fixes: change distance 5–10%, angle, focal length, focus slightly, wardrobe. More bitrate cannot remove sampled moiré. Prompt: "plain unpatterned clothing, no pinstripes/herringbone, no moiré; LED wall smooth, no pixel-grid interference".

## 6. Bit depth and chroma subsampling

8-bit = 256 levels/channel; 10-bit = 1,024; 12-bit = 4,096. More bits ≠ more dynamic range; they reduce quantisation steps (gradients, log, keys, HDR). An 8-bit final can be excellent; a 10-bit file still bands if the encoder starves gradients. [CONSENSUS]

| Format | Samples/pixel | 8-bit bpp | 10-bit bpp | Chroma vs luma |
|---|---:|---:|---:|---|
| 4:4:4 | 3.0 | 24 | 30 | Full |
| 4:2:2 | 2.0 | 16 | 20 | Half horizontal |
| 4:2:0 | 1.5 | 12 | 15 | Half both axes |

Raw bitrate = `W × H × fps × bpp`. 1080×1920@30: 8-bit 4:2:0 = 746.5 Mbps raw; 10-bit 4:2:2 = 1,244 Mbps. UHD@30 10-bit 4:4:4 = 7.46 Gbps. File size: `GB/hour ≈ Mbps × 0.45`. At 1080×1920 4:2:0 each chroma channel is effectively 540×960 — fine white text survives (full-res luma), fine saturated red text bleeds. Subsampling hurts red/blue text, chroma keys, neon, HUDs, secondary grades. Myth rejected: "4:2:0 = half resolution" — luma is full; chroma sample count is quarter.

## 7. Codecs and GOP structure

Codec ≠ container (MP4/MOV/MKV). "MP4 quality" is meaningless without codec, bitrate, resolution, frame rate, profile, encoder settings.

| Codec | Use | Efficiency vs H.264 at equal quality |
|---|---|---|
| H.264/AVC (2003) | Universal playback/upload | Baseline |
| H.265/HEVC (2013) | Phone recording, HDR | ~30–50% lower bitrate [STUDY/CONSENSUS] |
| AV1 (2018) | Streaming, royalty-free | ~45–55% below H.264, ~15–30% below HEVC, encoder-dependent |

Myth rejected: "HEVC always halves size" — gap shrinks at high bitrate, simple content, fast hardware presets. Slow lab encodes are not phone-export performance.

**Intraframe editing codecs** (every frame independent; large, scrub/reverse/multicam friendly): ProRes 422 HQ 1080p30 = 220 Mbps, UHD30 = 884 Mbps (~398 GB/h); 4444 XQ UHD30 = 1,989 Mbps. [OFFICIAL] DNxHR HQX (10/12-bit) 1080p29.97 ≈ 220 Mbps, UHD ≈ 873 Mbps; DNxHR 444 ≈ 440/1,747 Mbps. Check the NLE profile — "HQ" does not guarantee 10-bit.

**Upload references:** YouTube SDR 1080p30 = 8 Mbps, 1080p60 = 12, 2160p = 35–45; H.264 High, 4:2:0, closed GOP of half frame rate, 2 B-frames, AAC-LC 48 kHz. [OFFICIAL] Instagram API spec caps Reels at VBR 25 Mbps, 23–60 fps, H.264/HEVC, closed GOP, 4:2:0, moov at front, no edit lists [OFFICIAL via secondary]; no single in-app target is published, so "magic bitrate" claims are [PRACTICE]. Working reel export: 1080×1920, constant frame rate, H.264 High, yuv420p, BT.709 tags, ~10–16 Mbps VBR at 30 fps detailed motion, ~16–24 at 60 fps, AAC ≥128 kbps.

**GOP:** I-frame independent; P predicted from earlier; B bi-predictive (smallest, adds latency). Closed GOP cuts cleanly; open GOP slightly more efficient; all-intra easiest editing; long-GOP (12–30 frames consumer cameras) efficient delivery, harder editing. YouTube: keyframe every half frame rate (15 @30). [OFFICIAL] Longer GOP is not automatically worse — fewer expensive I-frames leave bits for P/B; scene-cut keyframes matter. QP 0–51; +6 QP ≈ double quantiser step, ~half bitrate. CRF is a quality target, not comparable across codecs. Never generation-chain long-GOP H.264: keep an intraframe/high-bitrate master, encode delivery once.

## 8. Compression artefacts — diagnose by shape

| Artefact | Cause | Prevention |
|---|---|---|
| Blocking | Coarse transform quantisation | Bitrate, preset, clean source |
| Banding | Too few tonal levels | 10-bit path, dither/grain, bitrate |
| Ringing / mosquito noise | Truncated high frequencies, temporally varying | Bitrate, less pre-sharpening |
| Blur/smearing | Encoder discards texture; prediction failure | Bitrate, scene keyframes, denoise first |
| Colour bleeding | 4:2:0 + quantisation | Bigger text, luma contrast, 4:2:2 master |
| Pumping | Bit allocation at GOP rhythm | 2-pass VBR, sane GOP |
| Stair-stepping | Poor scaling | Quality downscale, sharpen after |

Encoder-breakers: confetti, rain, water sparkle, wind-blown foliage, smoke, grain, flashing lights, dark gradients, saturated neon. Grain paradox: fine grain hides banding but is expensive to encode and can become mosquito noise — add late, fine, monochrome, test at platform bitrate.

## 9. Sharpening, denoising, upscaling

Sharpening adds edge overshoot, not detail: `I_sharp = I + A(I − I_blur)`. ~1 px overshoot at final size = crisp; 2–4 px white outline = halo. Three stages [PRACTICE]: capture (gentle; phones already aggressive), creative (selective, mask skin/sky), output (after final resize — resize first, sharpen last). Sharpen luma only; denoise before sharpening; render text at final size. Prompt: "natural micro-contrast, no sharpening halos, no crunchy HDR glow".

Denoise: spatial (fast, erases pores/fabric), temporal (aligns frames; ghosting if motion estimation fails), chroma (can be stronger), AI (learned prior — removes and invents texture). Order: least-compressed source → exposure/colour → conservative denoise masked from hero detail → stabilise/upscale → grain/dither if plastic → output sharpen → encode once → inspect the encoded file. Over-denoise signs: waxy skin, watercolour hair, airbrushed face with sharp eyes.

Upscaling: classical interpolates; AI super-resolution predicts plausible detail — invented eyelashes/text/jewellery are hallucination, not recovery. Cannot undo motion blur, missed focus, rolling-shutter geometry, moiré, or make illegible text true. Temporal crawling texture is the tell. 2× upscale = 4× pixels, not 4K detail. Generate at highest genuine native resolution and downscale; "8K ultra-detailed" in a prompt changes no raster.

## 10. Metadata, timecode, colour tags

SDR reels: BT.709 primaries/transfer/matrix, limited range, correctly tagged — mismatched tags wash out or crush blacks after upload. HDR needs PQ/HLG + BT.2020 + platform support; HDR→SDR without tone mapping clips highlights. [OFFICIAL/PRACTICE] Phone clips may carry rotation flags and variable frame rate (audio drift — convert to constant frame rate); EXIF may hold GPS/device data — strip before publishing, do not rely on platforms. Fast-start moov, no edit lists. [OFFICIAL]

Timecode `HH:MM:SS:FF` is a frame address, not a clock. Drop-frame at 29.97 skips frame **numbers** 00/01 on non-tenth minutes (108/hour) — no picture frames dropped; 23.976 has no standard DF. Matching timecode aids sync only with controlled clocks; waveform sync is still the check. AI clips may have no meaningful timecode — inspect the file.

## 11. Integrated phone-reel workflow

1. Capture: clean lens, lock focus/exposure, main lens for faces, light before gain, avoid moiré patterns, pan smoothly.
2. Format: highest practical native resolution/rate; 10-bit/HDR/log only if the whole path handles it.
3. Master: constant frame rate, correct rotation, BT.709 SDR or deliberate HDR, intraframe/high-bitrate intermediate.
4. Clean: chroma/shadow denoise first, protect skin/hair, local moiré fix, no blanket sharpening.
5. Resize: quality downscale to 1080×1920, mild luma output sharpen, text rendered at final size.
6. Encode once: H.264 High, yuv420p, VBR, closed GOP, AAC-LC 48 kHz, fast-start, correct tags.
7. Verify the exported file at phone size (gradients, faces, text, fast motion, sync), then the platform-processed version. Timeline preview is not delivery.

## 12. Myths rejected

"Export 4K and Instagram cannot compress it" (platforms re-encode; larger raster only changes the ladder) · "10-bit = more dynamic range" · "sharpening adds detail" · "AI upscale recovers the original" · "drop-frame drops frames" · "faster shutter fixes rolling shutter" · "more megapixels prevent moiré" · "f/8 always sharpest" · "flare proves cinematic quality" · numeric AI prompts ("0.3% distortion, 12 ms readout, 4:2:2") set physical parameters — models are not optical simulators; describe the visible result and verify frames.

## References

Photonica aberrations glossary · Britannica astigmatism · ZEISS T* coating article · EMVA 1288 / Hamamatsu sensor note · MDPI rolling-shutter readout study · Nyquist/video sampling (Fora Soft) · Apple ProRes white paper rates · Avid DNxHR data rates · MDPI codec comparison (VVC/AV1/HEVC/AVC) · YouTube recommended upload encoding settings [OFFICIAL] · Instagram Reels API specification summary · Encode Wiki artifacts · SMPTE timecode references. Full URLs in research log, January 2027.
