# Colour Science

Stage 6 bulk study, 2027-01-01. Confidence: knows documented (standards-level), can execute colour-management decisions and scope reading, NOT yet tested (scope-verified grade + shot-match assignment pending). Companion: [40 Grading Workflow](40-colour-grading-workflow.md), [42 Colour + Sound on Platforms](42-colour-sound-platforms.md).

## A colour space is three things, not a name
Primaries (CIE 1931 xy of pure R/G/B) + white point + transfer function (gamma/log/PQ/HLG/linear). Video interchange also needs Y'CbCr matrix coefficients, range and bit depth. "Rec.709" alone is ambiguous; signal primaries/transfer/matrix separately (H.273/CICP). RGB numbers without primaries/white/transfer are meaningless.
- White points: D65 xy (0.3127, 0.3290) ~6504K; DCI theatrical (0.314, 0.351) ~6300K greener; ACES near D60 (0.32168, 0.33767).
- Transfer defines tonal allocation, not gamut. Same primaries + different transfer = same gamut boundary (that is sRGB vs Rec.709).
- Scene-referred (log/linear/ACES/HLG) encodes scene light relatively; display-referred (Rec.709 SDR, PQ absolutely in nits) encodes what the screen shows.

## Models
| Model | Nature | Trap |
|---|---|---|
| RGB | Additive, space-dependent | Numbers meaningless without the 3 components above |
| HSV/HSL | Cylindrical remap of RGB cube | Not perceptually uniform; Value/Lightness is not luminance (pure blue and yellow both V=100%) |
| Y'CbCr | Matrix of gamma-encoded R'G'B' | Prime = non-linear. "YUV" in software usually means this; true YUV is analogue |
| CIE XYZ/xyY | Device-independent reference | xy diagram not perceptually uniform; equal distance ≠ equal difference |
| CIELAB/Oklab | ~Perceptually uniform | Gamut mapping, ΔE difference (~1 = just noticeable); not a camera encoding |

Luma is not luminance. BT.709: Y' = 0.2126R' + 0.7152G' + 0.0722B' (green dominates; saturated blue contributes almost no luma). BT.601: 0.299/0.587/0.114. BT.2020: 0.2627/0.6780/0.0593. Decoding with the wrong matrix shifts hues, especially greens/reds. Constant-luminance 2020 is essentially unused in consumer HDR.

## Gamuts (CIE 1931 xy area method — state the method, percentages differ by metric)
| Space | R xy | G xy | B xy | White | Transfer | xy area |
|---|---|---|---|---|---|---|
| Rec.709 / sRGB | .640,.330 | .300,.600 | .150,.060 | D65 | 709 OETF γ≈0.45, display BT.1886 γ2.4; sRGB piecewise ≈2.2 | ~35.9% |
| DCI-P3 | .680,.320 | .265,.690 | .150,.060 | DCI | γ2.6 theatrical, ~48 cd/m² | ~45.5% |
| Display P3 | same | same | same | D65 | sRGB | same primaries |
| Rec.2020 | .708,.292 | .170,.797 | .131,.046 | D65 | SDR 709-like; HDR via BT.2100 PQ/HLG | ~75.8% |

- sRGB and Rec.709 share primaries + D65; they differ in transfer, range (full 0–255 vs limited 16–235) and viewing environment. Converting is transfer/range, not gamut.
- P3 extends reds/greens; blue primary identical to 709. Most HDR is graded P3-D65 inside a BT.2020 container — container wider than mastered gamut.
- Rec.2020 primaries are near-monochromatic (~630/532/467nm). No consumer display covers 100%; good OLED/QD-OLED ~70–85% of 2020 xy, ~95–100% P3. "BT.2020 display" = accepts signal.
- Wider gamut without colour management = oversaturation. Untagged P3/sRGB misread is a classic phone colour-shift cause. P3 also quoted 53.6% by other metrics — never compare percentages across methods.

## Gamma
Encoding γ<1 allocates more codes to shadows; display γ>1 expands. BT.709 OETF is piecewise (4.5L below L=0.018, else 1.099L^0.45−0.099), not pure 1/2.2. BT.1886 = SDR reference display ≈γ2.4, ~100 cd/m², dim room. γ2.2 ≈ sRGB/bright room. Grade 2.4 viewed 2.2 = washed shadows; reverse = darker/contrasty. Mismatch is the error, neither is "wrong" alone. sRGB decode is piecewise (linear toe /12.92 below 0.04045), effective ~2.2. System gamma >1 is intentional (flare/surround compensation) — do not aim for identity end-to-end. Resolve "Rec.709-A" is a Mac/QuickTime-matching variant, not an ITU standard; gamma-tag mismatch (1-1-1 vs 1-2-1) is a top cause of "export looks different" — verify tags/range/player before re-grading.

## HDR: PQ, HLG, metadata (BT.2100 = 2020 primaries + 10/12-bit + PQ or HLG; 2020 alone is not HDR)
PQ (ST 2084): absolute display-referred, code = luminance 0–10,000 cd/m². Anchors (normalised signal): 100 nits ≈50.8%, HDR reference white 203 nits ≈58% (BT.2408), 1000 ≈75.2%, 4000 ≈90.3%. Half the signal range covers only ~92 nits. Mastering peaks commonly 1000, sometimes 2000/4000; lesser displays tone-map. PQ shown unmapped on SDR looks dark/washed (diffuse white at 58%, not ~90%).
HLG (BBC/NHK): relative scene-referred, sqrt lower half + log upper; display OOTF system gamma 1.2 at 1000-nit peak. Reference white = 75% HLG signal. No metadata, broadcast-friendly, acceptable-ish on SDR. iPhone HDR = Dolby Vision Profile 8.4 with HLG base.
| Format | Metadata | Notes |
|---|---|---|
| HDR10 | Static whole-title: ST 2086 mastering display + MaxCLL/MaxFALL | 10-bit, open baseline; one curve for all scenes |
| HDR10+ | Dynamic scene/frame ST 2094-40 | Samsung-led |
| Dolby Vision | Dynamic RPU + colourist trim passes (100/600/1000-nit targets) | Licensed; trims are creative decisions, not just stats |
| HLG | None | Adapts via system gamma |

Tone mapping fits luminance, gamut mapping fits colour — both happen in HDR TVs. MaxCLL/MaxFALL are often wrong/default; bad static metadata = bad tone mapping. Never put SDR graphics at PQ 100% (10,000 nits); anchor at 203-nit reference white.

## Log profiles (curve has no DR; stops belong to sensor + criterion — cross-brand claims not comparable)
Middle grey = 18% reflectance. Convention trap: % of full code range vs % IRE legal scope differ by several points; most published conflicts come from this.
| Profile | 18% grey 10-bit full code | % full | 90% white | Black code |
|---|---|---|---|---|
| S-Log3 | 420 | 41.1% | ~598 | ~95 |
| V-Log | 433 | 42.3% | ~602 | ~128 |
| C-Log3 | ~351 | ~34.3% | ~578 | ~128 |
| LogC3 EI800 | 400 | 39.1% | ~572 | ~95 |
| LogC4 | ~285 | 27.8% | ~428 | ~95 |

LogC4 grey deliberately lower = more highlight codes. Log blacks sit above code 0 (milky before transform = correct). Exposing +1 to +2 stops (lower ISO rating) trades highlight headroom for shadow SNR — a trade, not a rule. Log needs 10-bit minimum; 8-bit log bands severely. Each curve pairs with a gamut (S-Gamut3.Cine, V-Gamut, Cinema Gamut, AWG3/4); right curve + wrong gamut = hue errors WB cannot fix. Reject SEO log tables contradicting manufacturer formulas (e.g. "S-Log3 grey 61% IRE").

## LUTs
1D LUT: per-channel curves only (gamma/contrast/gains); cannot rotate hue or change saturation. 3D LUT: RGB→RGB lattice; can encode any colour transform, no spatial ops (no grain/glow/sharpening). Sizes: 17³ monitoring/simple, 33³ professional standard (~1MB .cube), 65³ extreme/HDR. Tetrahedral interpolation beats trilinear near neutral axis. .cube carries no reliable input-space metadata — document expected input yourself. LUTs clamp outside 0–1 domain: early LUT in float pipeline destroys headroom a CST/ACES transform preserves. Prefer CST/RCM for technical conversion, LUT for look, late, known range. CDL = portable slope/offset/power + saturation primaries, not a LUT. CLF = Academy interchange with explicit in/out description.

## Colour management: convert once in, grade wide, convert once out
ACES: camera → IDT → ACES2065-1 (AP0, scene-linear, ~D60) → LMT/show look → RRT+ODT → display. Working: ACEScg (AP1 linear, VFX), ACEScct (AP1 log-like with toe, grading). ACES 2.0 output renders in JMh (Hellwig CAM): tonescale on J, chroma compression M, gamut compression J+M, hue-preserving, parametric 100–10,000 nits; fixes 1.x saturated blue/red hue shifts. Reference Gamut Compression (1.3+) tames LED/laser/neon extremes.
Resolve RCM modes: (1) YRGB unmanaged + manual CST sandwich (camera→DWG/Intermediate→grade→Rec.709 γ2.4); (2) YRGB Colour Managed — input per clip, timeline DWG/Intermediate, output transform with tone/gamut mapping; (3) ACEScc/cct. Disasters: RCM + log LUT + CST together (double/triple transform); mistagged input (phone 709/HLG, screen recordings, graphics); creative LUT at wrong pipeline stage.
Gamut mapping: clipping (exact in-gamut, destroys saturated gradation, hue shifts on unequal channel clip) vs compression (relationships survive, in-gamut moves) vs hue-preserving chroma compression at constant hue/lightness (modern: ACES 2.0, OKLCH) — preferred for neon/LED/flowers. Saturated colour also shifts hue with luminance (Abney) and gains colourfulness when brighter (Hunt) — HDR/SDR versions need trims, not scaling.

## Bit depth, subsampling, range (three independent things, each can be wrong separately)
8-bit 256 levels/ch; 10-bit 1024 (HDR/log minimum); 12-bit 4096 (RAW/DV); float EXR/ACES. Banding = smooth gradient (sky/wall/vignette) with too few steps; causes multiply (8-bit + log + strong contrast + coarse LUT + compression). Fixes: 10-bit capture/grade, gentler stretches, fine grain/dither before quantisation, higher bitrate. Grain masks banding, does not restore steps. 8-bit source in 10-bit timeline gains processing headroom, no new detail.
Chroma: 4:4:4 full (24bpp@8-bit, VFX/graphics), 4:2:2 half-H (16bpp, broadcast/ProRes 422), 4:2:0 half-H+half-V (12bpp, streaming/phones/HDR10 delivery). Invisible in natural video, obvious in red/blue text, LED walls, key edges. Key/grade from least-subsampled source; deliver 4:2:0 only at final encode.
Range: limited Y' 16–235 (8-bit) / 64–940 (10-bit), chroma 16–240 / 64–960; full 0–255 / 0–1023. Video delivery = limited; graphics/sRGB = full. Limited shown as full = washed; full shown as limited = crushed/oversaturated. Fix tags/interpretation, do not re-grade around it. 100 IRE = limited white, 0 = limited black; excursions beyond are processing headroom.

## Scopes (measure signal; eyes adapt, scopes do not — but scopes do not know intent)
- Waveform luma: x=position, y=0–100 IRE. Meaningful black near 0–5, diffuse white 90–100; flat line at 100 = clipped, flat shelf at 0 = crushed, gap at bottom = lifted/log, gap at top = underexposed/HDR-in-SDR. 18% grey ≈41% signal in 709 before creative contrast; finished skin key roughly 45–75 IRE depending skin/lighting/look — sanity range, never one target for all faces.
- RGB parade: neutrals must align R=G=B at shadow/mid/high separately. First WB/split-tone diagnostic; reveals single-channel clipping luma hides.
- Vectorscope: angle=hue, radius=saturation, centre=neutral. Skin-tone line between red and yellow targets (~123° by one convention; use the drawn line, not memorised degrees). Skin hue clusters near it across ethnicities; distance along line = saturation (taste/consistency), waveform level = brightness. Use 2× magnification for skin/neutrals. Matrix setting must match signal (601/709/2020 boxes move).
- Histogram: how much, not where. Edge spikes = crush/clip masses; comb gaps = posterisation.
- False colour: level overlay on image, NO universal legend. ARRI stop-based: purple noise floor, blue shadow-detail edge, green 18% grey, pink +1 stop, yellow 2/3 stop below clip, red 1/3 below. SmallHD/Atomos IRE presets differ — read the device legend. Zebras: ~70 IRE skin check (approx), 100 clip; HDR reference white 58% PQ / 75% HLG.
- CIE/gamut/diamond scopes: direct gamut and RGB-legality checks.

## White balance in grading
Temperature (blue↔amber, Planckian locus) and tint (green↔magenta, off-locus Duv) are orthogonal; Kelvin cannot fix LED green spike. Setting WB higher than source warms, lower cools (the inversion beginners miss). WB = channel gains, ideally in linear/RAW/managed space before clipping; display-referred 8-bit correction cannot recover clipped channels. Order: exposure/black/white → neutralise known grey (parade + vectorscope centre) → skin line check → creative split. Do not neutralise golden hour/neon/mixed practicals globally; balance key/skin, let background go complementary, fix locally. Mixed light has no single correct WB. Lock WB for video; auto drift mid-shot is worse than fixed slightly-off. Tint slider numbers do not transfer between apps; scope readings do.

## Mistakes
RGB as absolute; gamut confused with transfer ("Rec.2020 gamma"); double transform; 8-bit log; range mismatch re-graded instead of re-tagged; γ2.2/2.4 blamed on grade; .cube without known input; forcing 0–100 IRE and one skin IRE on every shot; neutralising creative colour; fake HDR (SDR in 2020/PQ container), SDR graphics at PQ peak; keying saturated detail from 4:2:0 8-bit; believing stop/gamut marketing % without method.

## Advanced
Colour volume = gamut × luminance (2D gamut % under-describes HDR). Negative RGB in AP0/ACEScg is valid working data — gamut-compress late at output, not early. White-point changes need chromatic adaptation (Bradford/CAT02), not naive RGB scaling. Narrowband primaries increase observer metamerism. Dither before bit-depth reduction. Archive scene-referred/RAW + CDL/AMF/project, not only display master. Trim passes (hero P3-D65 PQ 1000-nit + supervised 600/SDR trims) are the professional multi-delivery answer.

Sources: ITU-R BT.709/2020/2100/1886/2390/2408; SMPTE ST 2084/2086/2094, RP 431-2, ST 2065; Academy ACES/ACESCentral (incl. 2.0 JMh); BBC/NHK HLG via EBU; Blackmagic Resolve manual (RCM/DWG); Sony S-Log3, Panasonic V-Log, Canon Log, ARRI LogC manufacturer formulas; ARRI/SmallHD/Atomos false-colour specs; Dolby/HDR10+ metadata docs.
