# Colour Science

Stage 6 bulk study, deepened 2027-01-02. This guide explains what colour numbers mean and how conversions behave. Practical recipes live in [04 Colour Grading](04-colour-grading.md); node order, shot matching and look construction in [40 Grading Workflow](40-colour-grading-workflow.md); platform transcoding and delivery behaviour in [42 Colour + Sound on Platforms](42-colour-sound-platforms.md); sensors, codecs and optical colour defects in [47 Optics and Digital Imaging](47-optics-and-digital-imaging.md). Evidence labels: **[official]** standards/manufacturer documentation, **[consensus]** practitioner agreement, **[unverified]** do not teach as fact.

## 1. A colour space is three things, not a name

An RGB encoding is defined by **primaries** (CIE 1931 xy of pure R, G and B), **white point**, and **transfer function** (gamma, log, PQ, HLG or linear) [official]. Video interchange also needs the Y'CbCr **matrix coefficients**, **range** (limited/full) and **bit depth**. "Rec.709" alone is ambiguous; signal primaries, transfer and matrix separately. RGB numbers without those components are meaningless, and changing a tag does not change the pixels.

| Term | Meaning | Example |
|---|---|---|
| OETF | Scene light to signal (camera side) | BT.709 camera curve, HLG, log |
| EOTF | Signal to display light | BT.1886 gamma 2.4, PQ |
| OOTF | Scene to display, end to end | HLG system gamma; often not identity |
| Scene-referred | Encodes scene light relatively | Log, linear, ACES, HLG |
| Display-referred | Encodes what a screen should show | Rec.709 SDR; PQ, absolutely in nits |
| Gamut | Set of chromaticities a space can represent | 709 triangle inside P3 inside 2020 |
| Colour volume | Gamut multiplied by luminance range | Why 2D gamut % under-describes HDR |

White points: D65 xy (0.3127, 0.3290), about 6504 K; DCI theatrical (0.314, 0.351), about 6300 K and greener; ACES AP0/AP1 white is near D60 (0.32168, 0.33767) [official]. Transfer defines tonal allocation, not gamut: same primaries with a different transfer have the same gamut boundary, which is exactly the sRGB versus Rec.709 relationship.

### Signalling: CICP code points (ITU-T H.273)

Files carry small integer code points for primaries-transfer-matrix, plus a range flag [official]. Read them before grading or converting:

| Encoding | Primaries | Transfer | Matrix | Shorthand |
|---|---:|---:|---:|---|
| Rec.709 SDR | 1 (BT.709) | 1 (BT.709) | 1 (BT.709) | 1-1-1 |
| sRGB still/graphics | 1 | 13 (sRGB) | 0 (RGB) | 1-13-0, full range |
| Display P3 | 12 (P3-D65) | 13 (sRGB) | 0 (RGB) | 12-13-0, full range |
| HDR10 (PQ) | 9 (BT.2020) | 16 (ST 2084) | 9 (2020 non-constant) | 9-16-9 |
| HLG | 9 (BT.2020) | 18 (ARIB STD-B67) | 9 | 9-18-9 |
| Unspecified | 2 | 2 | 2 | Player guesses; a defect, not a space |

Worked check: a file probing as `bt2020 / smpte2084 / bt2020nc / tv` is PQ HDR in a 2020 container. Retagging it 1-1-1 makes it *labelled* SDR while the pixels stay PQ-encoded, so every player then shows it dark and washed out. Convert pixels and tags together, or neither.

## 2. Colour models and luma

| Model | Nature | Trap |
|---|---|---|
| RGB | Additive, space-dependent | Meaningless without primaries/white/transfer |
| HSV/HSL | Cylindrical remap of the RGB cube | Not perceptually uniform; V/L is not luminance |
| Y'CbCr | Matrix of gamma-encoded R'G'B' | Prime means non-linear; software "YUV" usually means this |
| CIE XYZ / xyY | Device-independent reference | xy diagram is not perceptually uniform |
| CIELAB / Oklab | Approximately perceptually uniform | For difference and gamut mapping, not camera encoding |

**Luma is not luminance.** BT.709 luma is `Y' = 0.2126R' + 0.7152G' + 0.0722B'`; BT.601 uses 0.299/0.587/0.114 and BT.2020 uses 0.2627/0.6780/0.0593 [official]. Worked example: pure saturated blue (0, 0, 1) has BT.709 luma of only 0.0722, while pure yellow (1, 1, 0) reads 0.9278, even though both are "100%" in HSV value. That is why blue text on black can look vivid yet measure almost black on a waveform, and why decoding with the wrong matrix shifts hues, especially greens and reds. Constant-luminance BT.2020 exists on paper and is essentially unused in consumer HDR; assume non-constant luminance (matrix 9) unless proven otherwise.

**Measuring difference.** ΔE is a distance in a perceptual space. CIEDE2000 (ΔE00) near 1.0 is a common just-noticeable-difference rule of thumb under controlled viewing; it is a 50% detection threshold, not a guarantee, and values around 2 are safer as "visible on a phone" [consensus]. Oklab/OKLCH (2020) aims for a simpler Euclidean distance (ΔEOK, where roughly 0.01 corresponds to ΔE00 about 1) and behaves better in blues than CIELAB, which is why CSS and modern gamut mapping use it. Neither number survives a change of viewing conditions unchanged; label the formula whenever you quote ΔE.

## 3. Gamuts

Percentages below use the CIE 1931 xy triangle-area method. State the method: percentages from other metrics (for example P3 quoted near 53.6%) are not comparable with these [official primaries; area computed].

| Space | R xy | G xy | B xy | White | Transfer | xy area |
|---|---|---|---|---|---|---|
| Rec.709 / sRGB | .640,.330 | .300,.600 | .150,.060 | D65 | 709 OETF; sRGB piecewise | ~35.9% |
| DCI-P3 | .680,.320 | .265,.690 | .150,.060 | DCI | Gamma 2.6 theatrical, ~48 cd/m² | ~45.5% |
| Display P3 | same | same | same | D65 | sRGB | same primaries |
| Rec.2020 | .708,.292 | .170,.797 | .131,.046 | D65 | SDR 709-like; HDR via BT.2100 | ~75.8% |

- sRGB and Rec.709 share primaries and D65. They differ in transfer, range (full 0-255 versus limited 16-235) and viewing environment, so converting between them is a transfer/range job, not a gamut job.
- P3 extends reds and greens; its blue primary is identical to 709. Most HDR is graded in P3-D65 inside a BT.2020 container: the container is wider than the mastered gamut, which is normal and correct.
- Rec.2020 primaries are near-monochromatic (about 630/532/467 nm). No consumer display covers 100% of it; good OLED/QD-OLED panels reach roughly 70-85% of 2020 xy and 95-100% of P3 **[unverified: model- and measurement-dependent; check the specific panel]**. "BT.2020 display" usually means it accepts the signal.
- Wider gamut without colour management equals oversaturation. Untagged P3/sRGB being misread is a classic phone colour-shift cause; see [42](42-colour-sound-platforms.md) for platform-side handling.

### ICC profiles: the stills/graphics counterpart

ICC profiles (ICC.1, also ISO 15076-1) connect device values through a **profile connection space**: CIE XYZ or CIELAB adapted to a D50 white [official]. A D65 RGB profile therefore contains a chromatic-adaptation step (typically Bradford) to and from D50; skipping it shifts neutrals. Four **rendering intents** decide out-of-gamut handling: *perceptual* compresses the whole gamut preserving relationships (photos to print), *media-relative colorimetric* keeps in-gamut colours exact and clips the rest (most screen work), *saturation* preserves vividness over accuracy (charts), and *ICC-absolute colorimetric* also reproduces the source white (proofing). Video rarely uses ICC; the same four policies reappear as gamut-mapping choices in section 8. ICC.1:2022 adds a CICP tag so video encodings can be described inside a profile.

## 4. Gamma and SDR transfer

Encoding gamma below 1 allocates more codes to shadows; display gamma above 1 expands them. The BT.709 OETF is piecewise, `4.5L` below `L = 0.018`, else `1.099L^0.45 - 0.099`, not a pure 1/2.2 power [official]. BT.1886 is the SDR reference display EOTF: `L = a(max[V + b, 0])^2.4`, where a and b come from the display's white and black luminance; with perfect black it reduces to gamma 2.4 at about 100 cd/m² in a dim room. Gamma 2.2 approximates sRGB/bright-room viewing. The sRGB decode is piecewise (linear toe, divide by 12.92 below 0.04045), effective gamma about 2.2.

Worked example, 18% grey (`L = 0.18`): BT.709 OETF gives signal 0.409, sRGB encoding gives 0.461. Same card, same primaries, different signal, purely from transfer. Shown on a BT.1886 display at 100 cd/m², the 709 signal produces about 11.7 cd/m², not 18: system gamma above 1 is intentional flare/surround compensation, so never aim for identity end to end.

Grading at 2.4 and viewing at 2.2 washes shadows; the reverse darkens and adds contrast. The mismatch is the error; neither gamma is "wrong" alone. Resolve's "Rec.709-A" is a Mac/QuickTime-matching variant, not an ITU standard. A gamma-tag mismatch (1-1-1 versus 1-2-1) is a top cause of "export looks different": verify tags, range and player before re-grading.

## 5. HDR: PQ, HLG and metadata

BT.2100 equals BT.2020 primaries plus 10/12-bit plus PQ or HLG. BT.2020 alone is not HDR; it even defines an SDR transfer [official].

**PQ (SMPTE ST 2084)** is absolute and display-referred: code values map to 0-10,000 cd/m² with constants m1 = 0.1593, m2 = 78.84, c1 = 0.8359, c2 = 18.8516, c3 = 18.6875 in `E' = ((c1 + c2Y^m1) / (1 + c3Y^m1))^m2`, `Y = L/10000` [official]. Anchors, computed from that formula (10-bit limited code = 64 + 876 x signal):

| Luminance | 0.1 | 1 | 10 | 100 | 203 | 1000 | 4000 | 10,000 cd/m² |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PQ signal | 6.2% | 15.0% | 30.0% | 50.8% | 58.1% | 75.2% | 90.3% | 100% |
| 10-bit code | 119 | 195 | 327 | 509 | 573 | 723 | 855 | 940 |

Half the signal range covers only about 92 cd/m². HDR reference white (diffuse white, graphics white) is 203 cd/m² at 58% PQ (BT.2408) [official]. Mastering peaks are commonly 1000, sometimes 2000/4000 cd/m²; lesser displays tone-map. PQ shown unmapped on SDR looks dark and washed because diffuse white sits at 58%, not near 90%. Never put SDR graphics at PQ 100% (10,000 cd/m²); anchor them at 203 cd/m².

**HLG (BBC/NHK, ARIB STD-B67)** is relative and scene-referred: `E' = sqrt(3E)` for scene light `E <= 1/12`, else `a ln(12E - b) + c` with a = 0.17883277, b = 0.28466892, c = 0.55991073 [official]. The display adds an OOTF system gamma, 1.2 at a 1000 cd/m² peak and `1.2 + 0.42 log10(Lw/1000)` across the 400-2000 cd/m² production range. Reference white is 75% HLG signal, which lands at the same 203 cd/m² on a 1000-nit display. HLG carries no metadata, suits broadcast, and looks acceptable-ish unconverted on SDR. Phone HDR capture is commonly Dolby Vision Profile 8.4 with an HLG base layer **[consensus; verify per device]**.

| Format | Metadata | Notes |
|---|---|---|
| HDR10 | Static: ST 2086 mastering display + MaxCLL/MaxFALL | 10-bit open baseline; one curve for all scenes |
| HDR10+ | Dynamic scene/frame, ST 2094-40 | Samsung-led |
| Dolby Vision | Dynamic RPU + colourist trim passes (e.g. 100/600/1000-nit) | Licensed; trims are creative decisions |
| HLG | None | Adapts via system gamma |

**Reading the metadata.** ST 2086 describes the *mastering monitor*: primaries, white, min/max luminance. MaxCLL is the brightest single pixel in the programme; MaxFALL is the highest frame-average, both in cd/m² (CTA-861.3) [official]. Worked encoding: in x265 `master-display` strings, chromaticities are xy x 50000 and luminance is cd/m² x 10000, so `L(10000000,50)` means a 1000 cd/m² peak and 0.005 cd/m² black, and `max-cll=1000,400` means MaxCLL 1000, MaxFALL 400. Zero means unknown. MaxCLL/MaxFALL in the wild are often wrong or defaulted, and bad static metadata produces bad tone mapping on TVs that trust it. Tone mapping fits luminance; gamut mapping fits colour; HDR displays do both.

## 6. Log profiles

A log curve has no dynamic range; stops belong to the sensor plus the measurement criterion, so cross-brand stop claims are not comparable. Middle grey is 18% reflectance. The convention trap: percent of full code range versus percent on a legal-range (IRE) scope differ by several points, and most published conflicts come from mixing them. Both are given here, computed from manufacturer formulas [official formulas; values computed].

| Profile | 18% grey, 10-bit code | % full | % legal scope | 90% white code | Black code |
|---|---:|---:|---:|---:|---:|
| S-Log3 | 420 | 41.1% | 40.6% | ~598 | ~95 |
| V-Log | 433 | 42.3% | 42.1% | ~602 | ~128 |
| C-Log3 | ~351 | ~34.3% | ~32.8% | ~578 | ~128 |
| LogC3 (EI 800) | 400 | 39.1% | 38.4% | ~572 | ~95 |
| LogC4 | ~285 | 27.8% | ~25.2% | ~428 | ~95 |
| RED Log3G10 | ~341 | 33.3% | ~31.6% | n/a here | n/a here |

Legal-scope percent is `(code - 64) / 876 x 100`. LogC4 places grey deliberately lower, reserving more codes for highlights (about 11.3 stops of code space above grey to full scale, versus about 7.7 for S-Log3, by the published curves). Log blacks sit above code 0, so milky blacks before the transform are correct, not a fault. Exposing +1 to +2 stops (rating a lower ISO) trades highlight headroom for shadow signal-to-noise: a trade, not a rule. Log needs 10-bit minimum; 8-bit log bands severely. Each curve pairs with a gamut (S-Gamut3.Cine, V-Gamut, Cinema Gamut, AWG3/4, REDWideGamutRGB); the right curve with the wrong gamut gives hue errors white balance cannot fix. Reject SEO log tables that contradict manufacturer formulas, for example "S-Log3 grey at 61% IRE" (61% is roughly its 90% white).

Steps: (1) identify curve *and* gamut from camera metadata, not the file name; (2) place grey by the table for that curve, on the scope scale your monitor actually shows; (3) convert with a CST/IDT or manufacturer LUT at 100% strength (section 7); (4) only then balance and look, per [40](40-colour-grading-workflow.md).

## 7. LUTs: types and strength

A **1D LUT** applies per-channel curves only (gamma, contrast, gains); it cannot rotate hue or change saturation. A **3D LUT** is an RGB-to-RGB lattice and can encode any per-pixel colour transform, but no spatial operation: no grain, glow, vignette or sharpening. Sizes: 17³ = 4,913 entries for monitoring, 33³ = 35,937 as the professional standard, 65³ = 274,625 for extreme/HDR work. Tetrahedral interpolation beats trilinear near the neutral axis and costs little; set it where the host offers the choice [consensus].

Strength is a blend, not a property of the file: `out = (1 - s) x in + s x LUT(in)`. At s = 0.6 a pixel the LUT would move from 0.40 to 0.70 lands at 0.58. In Resolve this is node Key Output Gain 0.6; in FFmpeg `lut3d` has no strength option, so blend two branches with `blend`/`mix` or bake a half-strength cube. Working ranges: technical conversions (log to 709, camera LUTs) at **100%**, because lowering them leaks flat log back in; creative looks at **40-70%** as a starting point [consensus; see 04](04-colour-grading.md).

Traps: a `.cube` file carries no reliable input-space metadata, so document the expected input yourself (`DOMAIN_MIN/MAX` only state the numeric range, usually 0-1). LUTs clamp outside their domain: an early LUT in a float pipeline destroys headroom a CST/ACES transform preserves. Prefer CST/RCM for technical conversion and a LUT for the look, late, at known range. CDL is portable slope/offset/power plus saturation primaries, not a LUT; CLF is the Academy interchange format with explicit input/output description.

## 8. Colour management: ACES and Resolve RCM

Rule: **convert once in, grade wide, convert once out.**

**ACES.** Camera to IDT (input transform) to ACES2065-1 (AP0 primaries, scene-linear, near-D60 white), then look (LMT), then output transform to the display [official]. Working spaces: ACEScg (AP1 linear, VFX) and ACEScct (AP1 log-like with a toe, grading). ACES 2.0 output renders in JMh, a simplified Hellwig colour-appearance model: tonescale on J (lightness), chroma compression on M (colourfulness), gamut compression on J and M at constant hue h, parametric from 100 to 10,000 cd/m². It fixes the saturated blue/red hue shifts of 1.x. Reference Gamut Compression (1.3+) tames LED/laser/neon extremes before they break the output. ACES 2.0 output does not match 1.x; finish a project on the version it started on [official].

**Resolve RCM.** Three sane modes: (1) unmanaged YRGB with a manual CST sandwich (camera to DWG/Intermediate, grade, to Rec.709 gamma 2.4); (2) YRGB Colour Managed, input set per clip, timeline DWG/Intermediate, output transform with tone/gamut mapping; (3) ACEScc/cct. DaVinci Wide Gamut primaries are deliberately unrealisable (R .8000,.3130; G .1682,.9877; B .0790,-.1155; D65 white) and DaVinci Intermediate is its log encoding, placing 18% grey at 0.336 and encoding over 9 stops above grey [official, Blackmagic specification]. Disasters: RCM plus a log LUT plus a CST together (double/triple transform); a mistagged input (phone 709/HLG, screen recordings, graphics); a creative LUT at the wrong pipeline stage.

**Gamut mapping choices** mirror the ICC intents: clipping keeps in-gamut colours exact but destroys saturated gradation and shifts hue when channels clip unequally; compression preserves relationships while moving in-gamut colours; hue-preserving chroma compression at constant hue/lightness (ACES 2.0, OKLCH-based) is preferred for neon, LED and flowers. Saturated colour also shifts hue with luminance (Abney effect) and gains colourfulness when brighter (Hunt effect), so HDR and SDR versions need supervised trims, not a scale factor. White-point changes need chromatic adaptation (Bradford/CAT02), not naive RGB scaling. Negative RGB in AP0/ACEScg/DWG is valid working data; gamut-compress late at output, not early.

## 9. Bit depth, chroma subsampling and range

Three independent things; each can be wrong separately.

**Bit depth.** 8-bit = 256 levels per channel, 10-bit = 1024 (HDR/log minimum), 12-bit = 4096 (RAW, Dolby Vision), float for EXR/ACES. Banding is a smooth gradient (sky, wall, vignette) with too few steps; causes multiply: 8-bit plus log plus strong contrast plus a coarse LUT plus compression. Fixes: 10-bit capture and grade, gentler stretches, fine grain or dither before quantisation, higher bitrate. Grain masks banding; it does not restore steps. An 8-bit source in a 10-bit timeline gains processing headroom, not new detail. Sensor-side noise and quantisation are covered in [47](47-optics-and-digital-imaging.md).

**Chroma subsampling.** 4:4:4 keeps full chroma (24 bits/pixel at 8-bit; VFX, graphics), 4:2:2 halves it horizontally (16 bpp; broadcast, ProRes 422), 4:2:0 halves both axes (12 bpp; streaming, phones, HDR10 delivery). Worked data rate: 1080x1920 at 30 fps uncompressed is about 746 Mbit/s in 8-bit 4:2:0, about 995 Mbit/s in 4:2:2 and about 1.49 Gbit/s in 4:4:4; 10-bit 4:2:0 is 15 bpp, about 933 Mbit/s. Subsampling is invisible in natural video and obvious in red/blue text, LED walls and key edges. Key and grade from the least-subsampled source; deliver 4:2:0 only at final encode. **Siting matters too:** MPEG-2/H.264/HEVC 4:2:0 (`left`) co-sites chroma horizontally and centres it vertically; JPEG/MPEG-1 (`center`) centres both; BT.2020 4:2:0 (`topleft`) co-sites both. Converting with the wrong siting shifts colour edges by half a pixel, which no grade can undo [official conventions; many players ignore the flag, so encode it correctly anyway].

**Range.** Limited: Y' 16-235 and chroma 16-240 at 8-bit, 64-940 and 64-960 at 10-bit. Full: 0-255 / 0-1023. Video delivery is limited; graphics and sRGB are full. Worked conversion: limited code 128 becomes full code `(128 - 16) x 255/219 = 130`; limited 16 and 235 become 0 and 255. Limited shown as full looks washed; full shown as limited looks crushed and oversaturated. Fix tags or interpretation; do not re-grade around it. 100 IRE is limited white and 0 is limited black; excursions beyond are processing headroom, not automatically illegal.

## 10. Scopes: reading the signal

Scopes measure signal; eyes adapt, scopes do not, but scopes do not know intent. Diagnose in this order: waveform for level, parade for balance, vectorscope for hue/saturation, histogram for distribution.

- **Waveform (luma):** x is picture position, y is 0-100 IRE. Meaningful black near 0-5, diffuse white 90-100. A flat line at 100 is clipped, a flat shelf at 0 is crushed, a gap at the bottom means lifted/log, a gap at the top means underexposed or HDR shown in SDR. 18% grey is about 41% signal in Rec.709 before creative contrast (section 4). Finished skin key often falls around 45-75 IRE depending on skin, lighting and look **[consensus sanity range, never one target for all faces]**.
- **RGB parade:** neutrals must align R = G = B separately in shadow, mid and highlight. It is the first white-balance/split-tone diagnostic and reveals single-channel clipping that luma hides.
- **Vectorscope:** angle is hue, radius is saturation, centre is neutral. The skin-tone line sits between the red and yellow targets; use the drawn line, not memorised degrees, because conventions differ. Skin hue clusters near it across ethnicities; distance along the line is saturation (taste and consistency), waveform level is brightness. Use 2x magnification for skin and neutrals. The scope matrix setting must match the signal (601/709/2020 target boxes move).
- **Histogram:** shows how much, not where. Edge spikes are crush/clip masses; comb gaps are posterisation from an earlier stretch or LUT.
- **False colour and zebras:** level overlays with **no universal legend**. ARRI's stop-based scale runs purple (noise floor), blue (shadow-detail edge), green (18% grey), pink (+1 stop), yellow (2/3 stop below clip), red (1/3 stop below) [official, ARRI]. SmallHD/Atomos IRE presets differ; read the device legend. Zebras near 70 IRE are a rough skin check and 100 is clip [consensus]; for HDR, reference white is 58% PQ or 75% HLG.
- **CIE/gamut/diamond scopes:** direct gamut-boundary and RGB-legality checks when a colour will not fit the delivery space.

Symptom table: washed blacks plus dull whites = range mismatch (section 9); flat image with grey at 41% = log without conversion (section 6); neon clipping to a different hue = gamut clip, compress instead (section 8); neutrals aligned in mids but split in shadows = split tone or flare, not white balance; comb histogram after a LUT = 8-bit source stretched too far.

## 11. White balance in grading

Temperature (blue-amber, along the Planckian locus) and tint (green-magenta, off-locus Duv) are orthogonal; Kelvin cannot fix an LED green spike. Setting white balance higher than the source warms the image, lower cools it: the inversion beginners miss. White balance is channel gains, ideally applied in linear/RAW/managed space before clipping; display-referred 8-bit correction cannot recover a clipped channel. Order: exposure and black/white, then neutralise a known grey (parade plus vectorscope centre), then skin-line check, then creative split. Do not neutralise golden hour, neon or mixed practicals globally; balance key and skin, let the background go complementary, fix locally. Mixed light has no single correct balance. Lock white balance for video; auto drift mid-shot is worse than fixed and slightly off. Tint slider numbers do not transfer between apps; scope readings do.

## 12. Colour management in FFmpeg

Probe first, convert second, verify last. `ffprobe` fields map directly to section 1: `color_primaries`, `color_transfer`, `color_space` (matrix) and `color_range`. PQ reports `smpte2084`, HLG reports `arib-std-b67`, SDR reports `bt709`. Tagging options (`-color_primaries`, `-color_trc`, `-colorspace`, `-color_range`) only label; filters change pixels. A label change without a pixel change is correct only when the label was wrong.

HDR10 to SDR, the standard `zscale` plus `tonemap` chain (needs an FFmpeg build with libzimg; check `ffmpeg -filters | grep zscale`):

```bash
ffmpeg -i hdr.mp4 -vf "zscale=t=linear:npl=100,format=gbrpf32le,\
zscale=p=bt709,tonemap=tonemap=hable:desat=0,\
zscale=t=bt709:m=bt709:r=tv,format=yuv420p" \
  -c:v libx264 -crf 18 -color_primaries bt709 -color_trc bt709 \
  -colorspace bt709 -color_range tv -movflags +faststart sdr.mp4
```

Read it as: linearise PQ with nominal peak 100 cd/m², work in float RGB, convert primaries 2020 to 709, tone-map in linear light, then encode BT.709 transfer/matrix/limited range and tag the output. For HLG input add `tin=arib-std-b67` to the first `zscale` if the tag is missing. The `colorspace` filter converts matrix/primaries/transfer for SDR but does not tone-map and rejects PQ/HLG input; use it for 2020-SDR to 709-SDR, not HDR. `tonemap` operators: `hable` (film-like, preserves detail, darkens slightly), `mobius` (keeps in-range colours), `reinhard` (brighter, washes highlights), `clip` (fast, clips), plus `desat` for highlight desaturation (default 2; 0 keeps saturated highlights). `scale` (libswscale) centres chroma by default, half a pixel off from video convention; prefer `zscale` and set `chromal=left` for SDR 4:2:0, `chromal=topleft` for BT.2020/HDR10 delivery, `chromal=center` only for JPEG/MJPEG. Creating HDR instead: encode 10-bit (`yuv420p10le`), tag 9-16-9, and pass mastering metadata to the encoder (section 5 strings for x265); metadata you invent is worse than metadata you omit. Always re-probe the output and view a frame: tags correct plus picture wrong means the conversion, not the label, is at fault. Platform-specific upload behaviour is in [42](42-colour-sound-platforms.md); grading recipes that assume SDR input are in [04](04-colour-grading.md).

## 13. Accessibility: contrast and colour-vision deficiency

Captions, titles and graphics are colour decisions too. WCAG 2.2 contrast ratio is `(L1 + 0.05) / (L2 + 0.05)` on relative luminance, from 1:1 to 21:1 (black on white) [official, W3C]. Level AA requires 4.5:1 for normal text and 3:1 for large text (about 24 px, or 18.7 px bold) and for essential graphics; AAA requires 7:1 and 4.5:1. Worked examples: white on #767676 is 4.54:1 (passes AA normal text); pure yellow on white is 1.07:1 (fails everything, despite looking "bright"); red on green is about 1.28:1 and also collapses for red-green colour-vision deficiency. Over moving video, measure against the brightest/darkest background the text crosses, or add a plate, outline or shadow and re-measure; a ratio computed on one frame is not a promise for the clip [consensus].

Colour-vision deficiency affects roughly 1 in 12 men and 1 in 200 women in Northern-European-descent populations, mostly red-green (deuteran/protan); rates vary by population **[official-adjacent estimates; treat as order of magnitude]**. Rules that survive it: never carry meaning by hue alone (add label, icon, position or pattern); separate by luminance first, hue second; avoid red/green as the only distinction in charts, captions highlights and before/after cues; check a deuteranopia/protanopia simulation before delivery. Luminance contrast survives most deficiencies, which is why WCAG measures luminance rather than hue difference.

### Applications: choosing an encoding by job

| Job | Capture/working | Delivery | Why |
|---|---|---|---|
| Phone SDR reel | Phone 709 or log 10-bit, grade DWG/Intermediate | 1-1-1 limited, 8-bit 4:2:0 | Matches every player; see [42](42-colour-sound-platforms.md) |
| Log camera to SDR | Curve+gamut IDT/CST into DWG/Intermediate or ACEScct | Rec.709 gamma 2.4 | Convert once, look after balance ([40](40-colour-grading-workflow.md)) |
| HDR master | Scene-referred wide gamut, P3-D65 grade | 9-16-9 PQ 10-bit + ST 2086/MaxCLL/MaxFALL | Absolute luminance, supervised SDR trim |
| Broadcast/live HDR | HLG cameras, reference white 75% | 9-18-9, no metadata | Relative signal adapts to display peak |
| Graphics/captions | sRGB or Display P3, full range | Convert to timeline space, anchor white (203 cd/m² in PQ) | Prevents oversaturation and blown graphics |
| VFX/keying | ACEScg or DWG linear/log, 4:4:4 or 4:2:2 source | Composite before output transform | Chroma resolution and headroom survive |
| Archive | RAW/ACES2065-1 + CDL/AMF + project | Display master as one render, not the only copy | Future trims start from scene data |
| Print/stills | ICC profiled, D50 PCS | Perceptual or relative intent by image type | Gamut policy chosen explicitly |

### Pre-delivery colour check (in order)

1. Probe tags (primaries/transfer/matrix/range) and confirm they match the pixels, not the intention.
2. Confirm exactly one technical conversion happened: no RCM + log LUT + CST stack.
3. Waveform: black and diffuse white placed deliberately; no accidental flat shelf at 0 or 100.
4. Parade: known neutrals aligned in shadow, mid and highlight separately.
5. Vectorscope: skin near the skin-tone line, saturation consistent across cuts.
6. Histogram: no comb gaps from an 8-bit stretch or coarse LUT in skies/walls.
7. HDR only: reference white at 58% PQ / 75% HLG, metadata measured, SDR trim viewed.
8. Graphics: WCAG ratio checked against the actual background range; meaning not hue-only.
9. Export re-probed and one frame viewed in a second player before upload.

## 14. Mistakes

RGB treated as absolute; gamut confused with transfer ("Rec.2020 gamma"); double transform (RCM plus LUT plus CST); 8-bit log; range mismatch re-graded instead of re-tagged; gamma 2.2/2.4 blamed on the grade; a `.cube` applied without a known input; technical LUT weakened below 100%; forcing 0-100 IRE and one skin IRE on every shot; neutralising creative colour; fake HDR (SDR pixels in a 2020/PQ container); SDR graphics at PQ peak; MaxCLL copied from the mastering peak; keying saturated detail from 4:2:0 8-bit; chroma siting ignored on stills-to-video conversions; believing stop, gamut or coverage marketing percentages without the method; hue-only meaning in captions and graphics.

## 15. Advanced notes

Narrowband primaries (laser, QD, Rec.2020) increase observer metamerism: two viewers, or a camera and an eye, can disagree more than with broadband sources. Dither before any bit-depth reduction, and keep the dither fine enough that platform encoders do not spend the bitrate on it. Archive the scene-referred master (RAW/ACES) plus CDL/AMF/project file, not only the display master, so future trims start from scene data. Professional multi-delivery is a hero master (for example P3-D65 PQ at 1000 cd/m²) plus supervised trims (600-nit, SDR), because Hunt/Abney shifts make derivation by formula alone unreliable. Colour-appearance models (CIECAM02/16, Hellwig JMh) are the direction of travel: manage lightness, colourfulness and hue as perceived, not RGB channels as stored.

## 16. Confidence

- **Knows:** the definitions, formulas and code points above, from the standards and manufacturer documents cited; arithmetic anchors (PQ table, grey levels, range and contrast examples) computed from those formulas.
- **Can execute:** CICP/tag diagnosis, log identification and grey placement, LUT strength and placement decisions, ACES/RCM pipeline setup choices, scope-based balance checks, and the FFmpeg HDR-to-SDR chain in section 12.
- **Tested:** the section 12 chain was run on a synthetic 10-bit PQ file (BT.2020 primaries, ST 2086/MaxCLL metadata) and the output re-probed as 8-bit 1-1-1 limited, as intended. Not yet tested: a scope-verified grade and shot-match on real camera log, HDR trim passes, and platform upload behaviour for HDR masters (assignment pending; platform claims stay in [42](42-colour-sound-platforms.md) with their own labels).
- **Unverified flags in this guide:** consumer display 2020/P3 coverage percentages, phone HDR profile per device, skin IRE and zebra ranges (consensus), LUT strength ranges (consensus), CVD prevalence outside the quoted population, and any ΔE threshold treated as a guarantee.

## References

ITU-R BT.709, BT.2020, BT.2100, BT.1886, BT.2390, BT.2408; ITU-T H.273 (CICP); SMPTE ST 2084, ST 2086, ST 2094, RP 431-2, ST 2065; CTA-861.3 (MaxCLL/MaxFALL); Academy ACES documentation and ACESCentral (including ACES 2.0 JMh output transform and Reference Gamut Compression); BBC/NHK HLG via ARIB STD-B67 and EBU; ICC.1:2022 / ISO 15076-1 (PCS, rendering intents, CICP tag); Blackmagic DaVinci Resolve manual and Wide Gamut/Intermediate specification; Sony S-Log3, Panasonic V-Log, Canon Log, ARRI LogC and RED Log3G10 manufacturer formulas; ARRI/SmallHD/Atomos false-colour specifications; FFmpeg filter documentation (`zscale`, `tonemap`, `colorspace`, `lut3d`); Academy Software Foundation encoding guidelines (chroma siting); W3C WCAG 2.2 (contrast) and CSS Color 4/5 (Oklab/OKLCH).
