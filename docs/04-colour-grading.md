# Colour Grading — Practical Quick Reference

Grade by emotion, not by preset name. This guide is the fast, standalone recipe sheet for
balanced Rec.709 SDR footage (phone, screen capture, AI video already converted to SDR).
It does not repeat the theory: colour spaces, gamma, HDR, log and scopes live in
[39 Colour Science](39-colour-science.md); node workflow, shot matching, secondaries and
look construction live in [40 Colour Grading Workflow](40-colour-grading-workflow.md);
platform compression, HDR delivery and phone-display proofing live in
[42 Colour + Sound on Platforms](42-colour-sound-platforms.md).
All recipes below are starting points for already-balanced footage [consensus], not
corrections for broken exposure or white balance. Apply creative LUTs at 40–70% strength.

## Order of operations (never skip steps 1–2)

```text
1 NORMALISE   log/HDR -> Rec.709 SDR first (guide 39/40); phone SDR skips this
2 BALANCE     exposure + white balance per clip; match shots to one hero shot
3 TONE        curves (toe/shoulder) or eq contrast; saturation AFTER contrast
4 LOOK        colorbalance split tone, hue nudge, or lut3d blended 40-70%
5 PROTECT     skin check (below); pull back whatever broke faces
6 FINISH      halation/glow -> vignette -> grain last -> format=yuv420p + bt709 tags
```

Look before balance bakes the cast in and every clip gets a different effective look
[consensus]. Bypass test: disable step 4 — if exposure/white balance collapses,
correction and look are mixed; separate them before shipping.

## Filter cheat sheet (ranges verified against FFmpeg filter docs [official])

| Filter | Job | Key parameters (neutral) | Useful working range |
|---|---|---|---|
| `eq` | brightness/contrast/saturation/gamma | `brightness` −1..1 (0), `contrast` −1000..1000 (1), `saturation` 0..3 (1), `gamma`/`gamma_r/g/b` 0.1..10 (1) | contrast 0.95–1.20, saturation 0.85–1.15, brightness ±0.04 |
| `curves` | tone shape, per-channel | `all`/`master`/`red`/`green`/`blue` points `x/y`, x and y in 0..1, x strictly increasing; presets incl. `vintage`, `medium_contrast` | see recipes; `interp=pchip` avoids spline overshoot |
| `colorbalance` | split tone shadows/mids/highlights | `rs/gs/bs`, `rm/gm/bm`, `rh/gh/bh`, each −1..1 (0); `pl=1` preserves lightness | ±0.03–0.10 per channel; 0.15+ is a strong cast |
| `colortemperature` | white-balance shift | `temperature` 1000–40000 K (6500), `mix` 0..1 (1), `pl` 0..1 (0) | small shifts only, `mix=0.3–0.6`; test direction on a neutral first (unverified here) |
| `hue` | global hue rotation + saturation | `h` degrees (0), `s` −10..10 (1), `b` −10..10 (0) | `h` ±3–8° maximum; rotates skin too — last resort |
| `vibrance` | saturation boost/alter | `intensity` −2..2 (0), `rbal/gbal/bbal` −10..10 (1) | `intensity=0.15–0.4`; compare against `eq` saturation on skin |
| `huesaturation` | per-colour-family HSL shift | `hue` −180..180 (0), `saturation`/`intensity` −1..1 (0), `colors=r/y/g/c/b/m/a`, `strength` 0..100 (1) | e.g. tame greens only: `colors=g:saturation=-0.15` |
| `lut3d` | 3D LUT (.cube etc.) | `file=`, `interp=tetrahedral` (default; also trilinear/pyramid/prism/nearest) | no native strength — blend (below) |
| `vignette` | edge darkening | `angle` 0..PI/2 rad (default PI/5), `x0/y0` centre (w/2, h/2), `dither` on by default | PI/6 subtle, PI/5 moderate, PI/3.5 strong [consensus] |
| `noise` | film grain | `alls` 0..100 (0), `allf` flags `t` temporal, `u` uniform, `a` averaged, `p` pattern | `alls=5–9:allf=t+u`; above ~12 reads as noise, hurts compression |

RGB filters (`curves`, `colorbalance`, `lut3d`) can output 4:4:4 that phones/browsers
may refuse: always end the chain with `format=yuv420p` (or `-pix_fmt yuv420p`) and tag
`-colorspace bt709 -color_primaries bt709 -color_trc bt709` [consensus].

## Emotion → look recipes (paste-ready `-vf` chains)

```bash
# Menace / problem — dark teal cinematic: cool shadows, restrained colour, hard vignette
-vf "curves=all='0/0.02 0.25/0.18 0.75/0.80 1/0.96',colorbalance=rs=-0.06:bs=0.09:rm=-0.03:bm=0.04,eq=contrast=1.12:saturation=0.85,vignette=PI/4.5,noise=alls=6:allf=t+u,format=yuv420p"
# Nostalgia / origin — warm fade: lifted blacks, rolled whites, warm mids
-vf "curves=all='0/0.06 0.25/0.26 0.75/0.80 1/0.94',colorbalance=rs=0.05:bs=-0.04:rh=0.04:bh=-0.03,eq=gamma_r=1.05:gamma_b=0.95:saturation=0.92,vignette=PI/6,noise=alls=7:allf=t+u,format=yuv420p"
# Shock / reveal — high-contrast punch (short beats only; skin clips fast)
-vf "curves=all='0/0 0.25/0.15 0.5/0.5 0.75/0.86 1/1',eq=contrast=1.18:saturation=1.12:brightness=0.01,format=yuv420p"
# Win / aspiration — golden glow: warm highlights, gentle lift, glow added separately below
-vf "colorbalance=rh=0.07:gh=0.02:bh=-0.05:rm=0.03:bm=-0.02,eq=gamma_r=1.06:saturation=1.08:brightness=0.02,format=yuv420p"
# Technical / data — clean neutral: almost nothing, consistency is the look
-vf "eq=contrast=1.03:saturation=0.96,format=yuv420p"
# Calm / scenic mood — soft shoulder, muted greens, air in the shadows
-vf "curves=all='0/0.04 0.25/0.24 0.75/0.82 1/0.96',huesaturation=colors=g:saturation=-0.12,eq=saturation=0.94,vignette=PI/6,format=yuv420p"
# Romance / dreamy — warm mids, soft contrast, low saturation ceiling
-vf "curves=all='0/0.03 0.5/0.53 1/0.95',colorbalance=rm=0.04:bm=-0.03:rh=0.03,eq=contrast=0.97:saturation=1.04,format=yuv420p"
# Comedy / office relatable — bright, honest skin, tiny saturation lift, no cast
-vf "eq=contrast=1.06:saturation=1.06:brightness=0.015,vibrance=intensity=0.2,format=yuv420p"
# Night / neon city — deep blacks, cool shadows, protect saturated reds/blues from clipping
-vf "curves=all='0/0.01 0.25/0.16 0.75/0.82 1/0.98',colorbalance=bs=0.08:rs=-0.04:bm=0.03,eq=contrast=1.10:saturation=1.05,vignette=PI/5,noise=alls=5:allf=t+u,format=yuv420p"
# Bleach / harsh realism — desaturated, dense blacks, chalky highlights (war/crime, not beauty)
-vf "curves=all='0/0 0.25/0.13 0.75/0.88 1/1',eq=contrast=1.15:saturation=0.55,noise=alls=8:allf=t+u,format=yuv420p"
```

Tuning rules: change one number at a time; halve any value that touches skin before
touching the background value; if two recipes fight across a cut, match exposure/white
balance first and re-apply one shared look to both clips.

## LUT at partial strength (lut3d has no strength knob — blend it)

```bash
# 60% LUT: original 0.4 + lutted 0.6. For 40%: A*0.6+B*0.4. 70%: A*0.3+B*0.7.
-filter_complex "[0:v]split=2[orig][tolut];[tolut]lut3d=file=look.cube:interp=tetrahedral[lutted];[orig][lutted]blend=all_expr='A*0.4+B*0.6',format=yuv420p[vout]"
```

A `.cube` carries no reliable input-space metadata [official-adjacent: guide 39]: name
files by expected input (`look_rec709_33.cube`), feed creative LUTs balanced Rec.709
only, and never feed log footage to a Rec.709 LUT (washed) or Rec.709 to a log LUT
(crushed). Technical conversion LUTs run at 100%; creative looks at 40–70% [consensus].

## Halation / glow (finish step, highlights only)

Halation is the red-orange bleed around bright highlights on film; bloom is the neutral
version. Compose it: threshold highlights, blur, tint warm, screen-blend back.

```bash
# Halation: keep luma >180, blur sigma=12, tint red-orange, screen at 0.35-0.6 opacity
-filter_complex "[0:v]split=2[base][bright];[bright]lutyuv='y=if(gt(val,180),val,0)',gblur=sigma=12,colorchannelmixer=rr=1:gg=0.35:bb=0.2[glow];[base][glow]blend=all_mode=screen:all_opacity=0.45,format=yuv420p[out]"
# Neutral dreamy bloom: whole-frame blur screened back weakly (no threshold)
-filter_complex "[0:v]split=2[base][soft];[soft]gblur=sigma=25[glow];[base][glow]blend=all_mode=screen:all_opacity=0.15,format=yuv420p[out]"
```

Hard thresholds flood high-key skies pink — raise the threshold toward 200–210 or lower
opacity until only true highlights (bulbs, windows, chrome, sun) glow [consensus].
`gblur` sigma 0..1024, steps 1..6 [official]; `blend` `all_opacity` 0..1 [official].
Grain goes after glow so grain stays crisp; vignette before grain.

## Skin-tone protection checks (run after every look)

1. Balance first: most "skin problems" are white-balance problems — neutralise a known
   grey/white on the RGB parade before touching skin [consensus].
2. Vectorscope: skin hue clusters near the skin-tone line between red and yellow at
   every complexion; distance along the line is saturation, waveform height is
   brightness [consensus]. Toward red/magenta = sunburnt; toward yellow/green = sallow.
3. Brightness guides, never one target: very fair skin ~65–75% waveform, light–medium
   ~50–65%, deeper ~30–50% [consensus]. Forcing one level greys deep skin, ruddies fair.
4. If skin goes orange after the look, cut orange-family saturation 5–15% first
   (`huesaturation=colors=y:saturation=-0.1` is a blunt FFmpeg approximation — verify on
   the face, it also moves yellows) before global saturation [consensus].
5. Check the shadow side of the face separately: teal shadows grey-blue deeper skin.
6. Check every face in frame, not just the lightest; play across cuts, not stills.
7. FFmpeg has no qualifier/window: if skin still breaks, halve the look strength or
   move to a node editor (guide 40 secondaries) instead of stacking global fixes.

## Phone-proofing (60-second pass before export)

- View at 100%, ~50% and low brightness; dark-room-rich grades die outdoors, lifted
  blacks go grey on OLED [consensus, detail guide 42].
- Toggle True Tone / Night Shift on for audience simulation, off while judging balance.
- Check a second phone, ideally Android with vivid mode; check thumbnail size.
- Saturated red/blue text and thin coloured lines break under 4:2:0: thicken strokes,
  add luminance contrast or a dark plate (guide 42).
- Export 1080x1920, CRF 17–18, `yuv420p`, bt709 tags; grain needs the higher bitrate
  end or platform transcode smears it into mosquito noise.

## Common mistakes

Look before balance; LUT at 100% on mixed lighting; log LUT on Rec.709 (or reverse);
saturation before contrast; white balance taken from skin (skin is warm — neutralising
it greys the face); teal in midtones (grey-green faces — keep teal in shadows);
orange highlights unprotected (sunburn); `hue` rotation to fix one colour (rotates
skin too); grain before scaling/look; halation threshold so low midtones glow;
vignette centred on frame when subject is off-centre (set `x0/y0` on the subject);
forgetting `format=yuv420p` after RGB filters; grading on one uncalibrated screen
with Night Shift on; chasing a reference still shot under different light/design.

## Advanced moves

- Channel-crosstalk curves: blue toe up (`curves=blue='0/0.08 0.5/0.5 1/0.92'`) = teal
  shadows + warm highlights with mid-grey anchored — split tone without colorbalance.
- Per-channel vintage (official docs example): `curves=r='0/0.11 .42/.51 1/0.95':g='0/0 0.50/0.48 1/1':b='0/0.22 .49/.44 1/0.8'`.
- `curves=interp=pchip` when natural spline overshoots into banding/clipping.
- Animated grade beat: `eq`/`hue` accept per-frame expressions (`eval=frame`, `t`
  seconds) — e.g. saturation swell on a reveal; keep moves ≤0.1 saturation or it pulses.
- Series consistency: freeze one look chain/LUT + grain + vignette as a text snippet,
  apply identically to every clip, vary only step-2 balance per clip.
- Density over saturation: darken saturated colours slightly via curves instead of
  pushing `eq` saturation — reads filmic, survives compression better [consensus].

## When to leave this guide

Colour-space/HDR/log/scope confusion → [39](39-colour-science.md). Shot matching,
qualifiers, windows, print emulation, teal-orange construction → [40](40-colour-grading-workflow.md).
Upload specs, HDR-per-platform, caption contrast, colour psychology evidence →
[42](42-colour-sound-platforms.md). This guide assumes SDR in, SDR out, one look.

## References

- FFmpeg filter docs (8.1 mirror of official docs), eq/colorbalance/curves/hue/lut3d/vignette/noise/colortemperature/vibrance: https://ayosec.github.io/ffmpeg-filters-docs/8.1/Filters/Video/
- FFmpeg Cookbook, colour correction with curves/eq/colorbalance: https://www.ffmpeg-cookbook.com/en/articles/color-correction/
- Halation with FFmpeg filter_complex (threshold/blur/tint/screen): https://hance.video/blog/halation-ffmpeg/
- Skin tones in the grade (vectorscope line, waveform guides, 5–15% saturation fix): https://www.skyroketproductions.com/articles/skin-tones-in-the-grade-making-people-look-human-on-screen

## Confidence

Knows: filter names, parameter ranges and defaults verified against FFmpeg 8.1 filter
docs [official]; order, LUT-strength and skin-check practice [consensus].
Can execute: paste-ready chains above for balanced Rec.709 SDR input.
Tested: NOT render-tested this run — recipes are documented starting points, not
measured results. Unverified: `colortemperature` shift direction per Kelvin value,
`vibrance` skin behaviour vs `eq` saturation, `huesaturation` yellows as skin proxy.
Verify those three on a test clip with a face and a neutral before production use.
