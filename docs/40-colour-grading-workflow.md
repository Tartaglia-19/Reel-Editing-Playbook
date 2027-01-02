# Colour Grading Workflow & Looks

Stage 6 bulk study, deepened 2027-01-02. Confidence: **knows + can execute** (node order, matching, secondaries, looks, FFmpeg recipes); **not yet tested** (scope-verified grade + shot match + film-emulation assignment still
pending). Science and colour spaces: [39](39-colour-science.md). Quick emotion recipes for already-balanced Rec.709: [04](04-colour-grading.md). Platform compression, phone proofing and HDR-per-platform: [42](42-colour-sound-platforms.md). This guide is the workflow layer between them: order, judgement, and QC.

## 1. Correction before look (the core split)

Correction = technical normalisation (exposure, white balance, black/white points, shot-to-shot consistency); comparatively objective, scope-led. Look = creative departure (palette, split tone, print emulation, texture). Look
first bakes cast and exposure errors in, and then every shot receives a different *effective* look, so matching becomes impossible. Working colourists describe the same discipline: organise and set colour management first,
watch the whole piece, balance and match, only then build the look [1].

```text
01 NORMALISE   colour management / CST / technical conversion (once)
02 BALANCE     exposure + white balance per clip
03 CONTRAST    black/white points, tonal curve, pivot
04 MATCH       shot-specific agreement with the hero shot
05 LOOK        palette / split tone / print emulation / creative LUT
06 SECONDARIES skin, sky, wardrobe, distractions (qualified/windowed)
07 FINISH      vignette, halation/bloom, grain, output trim
08 OUTPUT      display transform / delivery trim, legal-range check
```

One node, one job, labelled (`01 BAL`, `02 MATCH`, …). A 13-node feature tree (noise reduction → input CST → exposure/WB → contrast → primary balance → matching → look → skin → secondaries → windows → beauty → grain/halation
→ output CST) is the same order with more granularity [1]; short-form usually needs 4–7 nodes, not fewer *stages*. Noise reduction goes early, before heavy contrast amplifies noise; grain/halation/vignette go late. Shared
look lives on group post-clip or timeline nodes so one edit updates every shot; shot corrections live on clip nodes *before* it. Group pre-clip nodes suit a per-camera base correction when cameras are grouped separately [1].

Node types (Resolve): **serial** = next step in chain; **parallel** = branches share one input and mix, so secondaries do not contaminate each other; **layer** = stacked, lower node wins where keys overlap (bleach-bypass
sandwich, look at partial strength); **outside** = grade everything except the previous node's key/window (darken background, protect skin). Key Output Gain 0.5–0.7 ≈ 50–70% node strength — the standard way to tame a LUT
node. QC test: bypass LOOK. If exposure/WB collapses, correction and look are mixed; separate them before shipping anything.

## 2. Normalisation: pick one colour-management route

Decide input / working / output before touching creative controls. Three legitimate routes; mixing them is the classic double-conversion bug:

| Route | Setup | Best for |
|---|---|---|
| Display-referred | Log → manufacturer conversion or CST → balanced Rec.709, grade in 709 | Single camera, SDR-only, phone footage |
| Resolve Colour Managed (RCM) | DaVinci YRGB Color Managed, timeline = DaVinci Wide Gamut / Intermediate, output Rec.709 Gamma 2.4 | Resolve-only, mixed cameras, RAW (BRAW/RED) |
| ACES | IDT → ACEScct (AP1) working space → ODT per deliverable | Multi-facility / VFX interchange |

Scene-referred routes (RCM/ACES) convert each camera once into a wide working space, grade there with consistent tool behaviour, and apply the display transform only at output — one grade, several deliverables. Manual CST-
sandwich nodes (input CST → grade → output CST) give the same architecture with explicit control, and are preferred by many colourists for Log footage over conversion LUTs [1]. Whichever route: a colour-managed project
already transforms, so do not add a duplicate technical conversion on top.

LUT input discipline: a 3D LUT only maps RGB triplets; it cannot know its input space. Creative 709 LUT expects balanced 709; technical Log LUT expects the exact named curve + gamut; Resolve's Kodak 2383 / Fuji Film Looks
expect Cineon Film Log input, not 709 gamma. S-Log3 mid-grey (~41% signal) fed to a 709 LUT reads as bright midtones → flat/washed. 709 into a Log LUT applies contrast twice → crushed, clipped, oversaturated. Two Log formats
are not interchangeable.

```text
Log → exposure/WB node → CST or manufacturer conversion → balanced 709
    → creative LUT at 40–70% → secondaries → texture → output tags
```

Display-ready 709 phone/AI footage gets **no** Log conversion. Check metadata before assuming: mis-tagged input space is a silent grade-killer (see §12 QC).

## 3. Primaries: Lift/Gamma/Gain/Offset, Log and HDR wheels

Lift = shadows/black point, Gamma = midtones/faces, Gain = highlights/white point, Offset = whole image (exposure/WB in a log working space behaves like printer lights). Ranges overlap; "0–25 / 25–75 / 75–100%" bands are a
teaching simplification, not boundaries. Order: Offset/exposure → WB (Temp, then Tint; neutrals aligned on RGB parade) → Lift black → Gain white → Gamma faces → Contrast/Pivot → Saturation last (contrast changes perceived
saturation, so saturation judged earlier is wrong). Targets (Rec.709 SDR starting points, not laws): meaningful detail not flat at 0 or 100 IRE; avoid crushing important shadows below ~5 IRE or clipping important highlights
above ~95–100 unless deliberate. Speculars, lamps and windows may clip; protect skin, sky and story highlights. WB from a known neutral (card, concrete, paper, white shirt), never skin alone — skin is warm, so neutralising it
greys the face. Blue shadows + warm highlights cannot be fixed by one Temp move: colour Lift for shadows, Gain for highlights. Do not neutralise intentional mixed light; decide which source owns the face.

Contrast/Pivot: Contrast 1.0 is neutral; Pivot is the tonal centre the contrast expands around. Worked examples: gentle 1.035 / pivot 0.39; D-Log example 1.25 / 0.435; talking-head punch 1.1–1.2 / pivot 0.3; upstream pivot
0.45–0.48 before a strong 2383 toe. 0.435 is a plausible default, not magic — set pivot near subject tones, add only enough contrast to separate without clipping skin. Saturation (Resolve): 50 neutral; 45 tames electric
colour after contrast; skin-only 55–60 adds life; global 70+ = orange/fake faces. Prefer Colour Boost / vibrance (raises muted colours more than saturated ones) when protecting skin. Judge saturation after tonal shaping, on
vectorscope + skin together.

**Log wheels** (Shadow/Midtone/Highlight with Low/High Range boundaries) give tighter tonal separation than primaries and suit split toning; ranges are soft and overlapping, more restrictive on normalised than on Log images.
**HDR wheels** split the image into overlapping zones — Black, Dark, Shadow, Light, Highlight, Specular, plus Global; Shadow and Light are broad and overlap by about two stops around middle grey, narrower zones nest inside
them. Range sets a zone boundary in stops, Falloff its softness. A zone is a brightness range, not an object: a face and wall at the same luminance respond together. Use Global for overall exposure, Highlight/Specular to pull
a sky or practical without darkening the face. HDR wheels work in SDR projects too; the name describes the tool, not the deliverable. If a zone seems unresponsive, its range may sit outside the shot's histogram — check the
zone graph first.

## 4. Shot matching (hero-shot method)

Lock the edit first; grading an unlocked cut wastes matching on deleted shots. Normalise all cameras to the same space. Choose a **hero shot** per scene: natural skin, full tonal range, shared location elements, often the
wide or the angle most of the scene cuts from. Balance the hero neutral, then match each shot in fixed order: exposure (waveform) → WB (parade) → contrast (black/white/slope) → saturation/hue (vectorscope) → skin as final
judge. Apply one shared look *after* matching. Play across every cut at speed — matching is judged at the cut, not on stills; a grade that works on one shot does not always survive the sequence [1]. Use gallery stills /
split-screen wipe against the hero while matching, and copy grades only as a starting point.

Match the same object or face, not average brightness of different compositions. Faces before backgrounds. Auto Shot Match needs normalised, ungraded targets and is fooled by large coloured backgrounds: first pass only,
always verify. Chart matching needs even light, unclipped patches and the correct gamma. Convert each camera from its own Log/gamut first; never match Log against Log. Heavily compressed 8-bit footage: gentler moves, earlier
noise reduction, or the image breaks into banding and block artefacts [1].

## 5. Secondaries: qualifiers, Power Windows, hue curves

**HSL Qualifier** selects by hue/saturation/luminance; it is a selector, not a correction. Method: sample a midtone of the target, Highlight matte on, refine ranges, add softness/feather, Clean Black/White plus blur/denoise
the matte, then correct *smaller than instinct*. Play it in motion: a clean still matte can crawl. The key samples the image arriving from earlier nodes, so changing upstream balance changes the isolation — one more reason
correction comes first. Failures: skin key also takes tan walls/wood/orange clothes; narrow hue holes the skin; hard edges outline the subject; 8-bit phone footage gives banded, noisy mattes; Log saturation is compressed, so
keys work better after conversion. Best practice: loose Power Window (where) **and** Qualifier (which colour) together; neither alone is precise enough for skin in a warm room.

**Power Windows** (ellipse/rect/polygon/gradient/curve, tracked): lift a face, darken a background, vignette, restrict a qualifier to one person, or grade the outside node to protect skin. Draw larger and softer than feels
right (vignette feather ~0.45 is a starting point), track, correct ≤ ~0.5 stop first, bypass-check visibility, inspect hair/shoulders/edges in playback. Keyframe through shadow crossings to hold face exposure consistent.

**Hue curves**: Hue-vs-Hue (greens→teal, yellows→orange), Hue-vs-Sat (tame neon, strengthen sky), Hue-vs-Lum (darken sky, lift skin family), Lum-vs-Sat (desaturate shadows/highlights), Sat-vs-Sat (compress extremes), Sat-vs-
Lum (density). Anchor neighbouring hues so only the target family moves. Small shifts beat rotating a family across the wheel. Curves refine; they cannot replace production design. Colour Warper / ColorSlice do the same jobs
with direct manipulation: ColorSlice vectors (R/Skin/Y/G/C/B/Mg) adjust hue, saturation and **density** — density first, saturation sparingly, hue small, because film-like density darkens saturated colour instead of
brightening it.

Colour separation, strongest → weakest: production design (wardrobe, walls, practicals) > lighting (warm key / cool background, backlight, negative fill) > exposure > hue (orange skin vs teal background) > saturation >
density. Subtractive density: film dye absorbs light, so saturated colours get darker/richer; digital saturation makes them brighter/neon. If separation was not shot, grading can only rent it, at artefact cost.

## 6. Skin tones across complexions

Vectorscope: angle = hue, radius = saturation. Skin of every ethnicity clusters near the same hue line between the red and yellow targets (~11 o'clock; cited as 123° in NTSC I-axis convention, other conventions differ — use
the drawn line, not a memorised angle). Melanin changes luminance and saturation far more than hue, which is why one line serves all complexions. Toward red/magenta = flushed; toward yellow/green = jaundiced/sallow; short
cluster = grey/ashy (check exposure before adding saturation); long cluster = orange/over-tanned (pull skin saturation, not global). Preserve a few degrees of natural undertone variation; the line is a reference, not a snap
target.

Exposure starting points (key-side luma, Rec.709; cited ranges, verify on your footage — see References): fair skin often ~60–70 IRE, brown skin ~48–52 IRE, with proper skin registering roughly 42–78 IRE by reflectance [2].
Deeper skin correctly sits lower; pushing it to a fair-skin level makes it ashy and lifts the background, pulling fair skin down to match makes it grey. What stays consistent across a group is the lighting ratio and white
balance, not the IRE number: one light, one exposure, each face at its natural level [2]. Keep a soft specular sheen on deep skin (cheekbone/forehead) for shape; protect fair skin and white shirts, which clip first. Grade
each subject individually rather than pushing everyone toward one orange-teal recipe [1].

Method: balance globally first; isolate lit forehead/cheek with a temporary window so the scope reads skin, not the room; correct skin in a secondary (do not destroy shot WB); compare saturation distance against the hero;
check the shadow side separately (teal shadows grey-blue deeper skin); play the cut. Never one IRE/saturation for all faces. Underexposed skin goes muddy under teal-orange; overexposed skin loses hue and no qualifier restores
clipped colour. Mixed-complexion groups are a lighting problem first: expose so the deepest skin keeps detail without blowing the lightest. Guardrail: skin too orange after the look → cut orange saturation ~5–15% (Hue-vs-Sat)
before touching global saturation. Slightly warm of the line is a beauty/fashion *choice*, not correction — label it as such. Beauty/product work adds a constraint: product shade is a claim; grade skin, then verify product
colour against a physical reference and fix the product with a qualifier, not a global shift [2].

## 7. Contrast shaping: toe, shoulder, rolloff

Filmic contrast = toe (shadows roll to black gradually) + fairly straight midtones + shoulder (highlights roll to white broadly). "Cinematic" is mostly soft shoulder + controlled black density + restrained dense saturation +
separation + texture last — not a colour cast. Starting curves: gentle S (10%→5%, 90%→95%); stronger `0/0, .25/.15, .5/.5, .75/.85, 1/1`; filmic toe/shoulder with black out 0.04–0.07 and white out 0.94–0.97, e.g. `0/0.04,
.25/0.22, .75/0.82, 1/0.97`; faded vintage = raised left endpoint (charcoal black). Soft-clip knee ~80–85% of ceiling; highlight rolloff 25–40% rescues sky while leaving material below ~85% mostly untouched at 30%. White
ceiling 94–97% reads printed/faded; overdone it reads grey. Desaturate near white (Lum-vs-Sat) as film does. Per-channel rolloff shifts hue (orange sunset → yellow); hue-preserving is cleaner, per-channel more filmic, less
controlled. Shadows: lifted blacks give air/fade but expose noise and cut contrast; crushed blacks give density but erase hair/clothing separation. Desaturate the deepest shadows (coloured noise lives there). Tint after
density, not before. Check on a phone in bright ambient: a dark-room-rich grade can be unreadable outdoors (platform proofing detail in [42](42-colour-sound-platforms.md)).

## 8. Split toning and teal-orange

Split tone: shadow hue ≠ highlight hue, midtones protected. Lightroom-style start: shadows hue 190–230 sat 15–35, highlights hue 30–50 sat 10–25, balance 0 to +15 for portraits. Resolve: Lift slightly teal/blue, Gamma
neutral, Gain slightly warm only if needed; Log wheels or curves for tighter tonal separation. The tint should show in neutrals and shadows before faces; every neutral blue plus every highlight orange is too strong for
naturalism.

Teal-orange works because skin (orange family, ~25–35° on a hue wheel) sits roughly opposite teal (~185–200°): maximum hue separation at similar brightness, exaggerating warm skin/practicals against cool shade/sky/glass
already in the scene; it also survives phone daylight and compression, which is why short-form keeps rediscovering it. It became a house style after the digital intermediate made per-shot secondary pushes cheap (2000s
blockbusters are the usual examples); the mechanism is older than cinema — warm lamp against blue window. Build: correct first, expose skin properly, teal only in shadows (Lift / Log shadow), Gamma neutral, Gain slightly
orange or neutral, Hue-vs-Hue greens and blues → teal and yellows → orange, Hue-vs-Sat competing greens/magentas −8–10%, orange/teal boosts modest (+15%/+12% in one published recipe is aggressive), protect skin by
qualifier/window, check skin line and the deeper-skin shadow side. Failures: orange in all highlights = sunburn; teal in midtones = grey-green faces; foliage forced teal = artificial; global saturation = neon; look before
correction = skin hue varies per shot; forcing it on scenes with no warm/cool separation = dated imitation. Alternatives: analogous palettes (amber-magenta, green-cyan), luminance/backlight separation, colour carried by
wardrobe and practicals instead of the grade.

## 9. Bleach bypass, print emulation, vintage

**Bleach bypass / silver retention**: normal processing bleaches and fixes the metallic silver away, leaving only dyes; skipping or weakening that step leaves a monochrome silver image superimposed on the colour image [3].
Result: lower saturation, higher contrast, dense fast-falling blacks, hard highlights with little rolloff, coarser apparent grain, chalky skin; strong midtone colours survive better than pale pastels. Lab variants were
percentages, not switches: Technicolor ENR (extra B&W developer after bleach; *Saving Private Ryan*), Deluxe CCE (retained roughly 75% of silver; *Se7en*), ACE (roughly 30–60%, the dialled-back option) [3]. Negative vs print
retention differ: print processes (ENR/CCE/ACE) left the negative clean and repeatable. Digital build: corrected colour + high-contrast mono branch blended Overlay/Luminosity ~30–60% (85% = extreme; ~100% ≈ CCE brutality),
saturation rebalanced, soft highlight compression above the blend, skin saturation bought back selectively, grain in the chain so it crushes with the picture [3]. Not mere desaturation (that gives soft grey). Shoot for it:
gentler in-camera ratios, richer shadows than feels right, monitor through the look, one strong colour accent. War / crime / harsh realism yes; beauty, food, romance no. In HDR the crushed blacks and clipped speculars can
read as broken — grade a separate trim (§11).

**Print emulation** = negative response + subtractive density + print stock (Kodak 2383 / Fuji 3513DI). A single LUT approximates this; it cannot respond like a full model, and it expects Cineon-calibrated input (see §2).
Kodak 2383: higher contrast, deep blacks (strong emulations lock shadows ~2–4 IRE), warm amber skin, rich reds, olive-gold foliage, cool cyan shadow undertone. Fuji 3513DI: gentler contrast, softer toe, cooler restrained
palette, emerald-cyan greens, pastel-peach skin, calmer editorial feel. Published model numbers (2383 contrast ×1.16, black 0.012; Fuji ×1.10, black 0.016) are model-specific, not constants — **unverified against Kodak/Fuji
datasheets, treat as recipe values**. Resolve D55/D60/D65 variants change warmth (white point), not quality. 2383 tree: exposure/WB → CST camera Log/gamut → Rec.709 primaries + Cineon Film Log gamma → optional sandwich tweaks
→ 2383 LUT → halation/grain/vignette. Directly on 709 gamma = crushed shadows, clipped reds. Halation added in linear space reacts per-stop with scene intensity in better emulation pipelines; grain tuned per negative stock
(16mm vs 35mm) beats one generic noise plate.

**Manual vintage**: black out 0.04–0.07, white 0.94–0.97, gentle S, saturation down or density up, warm highlights, cool/green shadows by stock, desaturate extreme highlights and deep shadows, grain last. Matte blacks alone ≠
film: washed out without shoulder, density and texture.

## 10. Halation, bloom, grain, vignette (finish)

**Halation**: intense light reflects off the film base/backing back into the red layer = red/orange glow on high-contrast highlight edges (rem-jet backing exists to absorb it; stills stocks without it halate strongly).
Recipe: isolate > ~82% luminance, tint hue 15–25°, blur at two scales (e.g. 6px + 24px), Screen 20–30%; or Resolve Halation OFX late in the tree, reduced until only true highlights (bulbs, neon, windows, chrome, sun) bloom.
Dehancer-style gentle settings ~15–20%. Failure: pink everywhere, glow on ordinary skin highlights, threshold set before contrast so it selects half the frame. **Bloom**: broader highlight softness, not necessarily red. A
subtle 0.6–0.8px blur removes clinical 4K micro-contrast (16mm feel). After the look, before grain, so grain stays crisp. Do not destroy eyes, text or product edges. **Grain** last, after scaling and look, temporal (changes
per frame), strongest visually in midtones, weaker in clean highlights — scanned plates or a tuned generator beat flat white noise. Resolve 35mm preset at 8–15% opacity is subtle; FFmpeg `noise=alls=5–9:allf=t+u`, above ~12
visibly noisy and harmful to compression. Check at 100% and in motion. Grain costs bitrate and platform transcode may smear it; higher export bitrate preserves more, transcoding stays outside your control ([42](42-colour-sound-platforms.md)). **Vignette** directs attention, not a black tunnel: soft ellipse, outside-grade, feather ~0.45, edge −0.2 to −0.4 stops, centred on the subject if off-centre. FFmpeg `vignette=PI/6` subtle, `PI/5`
moderate, `PI/3.5` strong. Check skies and walls for banding; add dither/deband before grain if gradients step.

## 11. HDR trim and delivery QC

HDR is a separate mastering decision, not a brighter export (platform detail in [42](42-colour-sound-platforms.md)). Professional pattern: HDR master graded in P3-D65 (inside a Rec.2020 container) with PQ (ST 2084) on a
≥1,000-nit reference monitor; SDR version derived by a **trim pass** to Rec.709 at 100 nits, shot by shot, because a 1,000-nit grade does not collapse cleanly to 100 nits by default [4][5]. Dolby Vision: per-shot analysis
writes Level 1 metadata (min/average/max luminance), content mapping generates the SDR rendition, and the colourist trims it (lift/gamma/gain, saturation, chroma weight); trims are metadata, not baked pixels, so one HDR
master + XML yields SDR and intermediate (e.g. 600-nit) targets. Dolby's best-practice guide requires checking the 100-nit Rec.709 mapping across the whole timeline; additional trims come after the SDR trim [4]. Netflix
Originals delivering HDR must master in Dolby Vision and deliver an IMF package from which Dolby Vision, HDR10 and SDR streams are derived; required monitoring is P3-D65 PQ ≥1,000 cd/m² HDR plus Rec.709 BT.1886/gamma 2.4 at
100 cd/m² SDR [5]. HDR10 has only static metadata (ST 2086, MaxCLL/MaxFALL) — no trims, so its SDR version is a separate grade or hand-graded conversion. Practical rules: re-run analysis after any picture change (stale Level
1 = bad mapping); watch skin going flat/grey in SDR and saturated highlights clipping hue; keep headroom below the mastering peak and inside P3 gamut to avoid hard-clip QC rejections; exclude letterbox black from analysis or
it skews every shot. For short-form SDR-only delivery, skip HDR entirely rather than shipping an unreviewed tone-map.

**Delivery QC** (run on the exported file, not the timeline):
- Scopes: waveform no unintended flat clip; parade neutrals aligned, no early single-channel clip; vectorscope skin on line, saturation inside target boxes unless deliberate; histogram alone is insufficient (no position, no
  skin hue).
- Visual: bypass look (correction coherent), bypass secondaries (no edges or matte crawl), play every cut, first + last frames, hair vs background, forehead/teeth/eyes/white clothing/saturated signage, sky/wall banding,
  shadow noise after lift/split/grain, halation only on true highlights, grain in motion post-export, phone + monitor, night-mode/True Tone off while judging WB, reference stills at similar size (do not chase references shot
  with different lighting/design).
- Technical: one input transform, LUT input matches its design, no duplicate Log conversion, Rec.709 tagged (primaries/transfer/matrix), yuv420p after RGB filter chains, legal range respected where the spec requires it,
  bitrate enough for grain, metadata accurate (colour encoding, mastering display, aspect ratio) and validated before delivery [5].
- Monitoring honesty: grade on a calibrated display, recalibrate regularly, verify the final file — platforms do not all display colour the same way [1].

## 12. LUT craft

Strengths: technical conversion 100%; Log look as designed, then trim; creative 709 LUT 25–70% (converged guidance 40–70%); print emulation 50–80%, workflow-dependent. Full strength rarely survives mixed lighting — a LUT was
built under one exposure/WB/camera/palette. Building your own: grade the hero manually, export only the look portion as a 33-point `.cube` (17-point bands skies), test bright exterior / low-light interior / different skin /
saturated signage-foliage / neutrals, reduce strength until skin + neutrals survive, name the expected input in the filename (`look_rec709_33.cube`). Buying: ask exact input space, Log/709/Cineon, technical vs creative vs
both, build camera / exposure / WB, skin protection, crush/clip behaviour on test footage, strength control. A LUT cannot fix clipped highlights, noisy underexposure, baked wrong WB in 8-bit, unseparated mixed light, poor
design, or shot inconsistency. In Resolve: LUT on its own node, Key Output Gain 0.4–0.7, correct before, small trims after. Skin breaks before the background reaches the look = LUT too global; use secondaries or build the
look manually. Colourists who grade features commonly treat LUTs as a starting point and keep their own PowerGrades as the reusable asset [1].

## 13. FFmpeg equivalents (batch/repeatable; no scopes/windows/qualifiers)

FFmpeg can execute a *decided* grade repeatably; it cannot judge one. Equivalent mapping: primaries/WB → `colortemperature` + `colorbalance` (+ `colorcorrect` for black/white-selective WB); contrast/pivot approximation →
`curves` + `eq`; split tone → `colorbalance` rs/gs/bs, rm/gm/bm, rh/gh/bh (−1..1); hue-family moves → `huesaturation` (per-family) or `selectivecolor` (CMYK-style ranges) — cruder than Resolve hue curves, no qualifier;
vibrance → `vibrance`; look → `lut3d` / `haldclut`; levels → `colorlevels`; channel crosstalk → `colorchannelmixer`; banding → `deband`/`gradfun` before grain. Filter ranges and order are verified in [04](04-colour-grading.md); paste-ready emotion recipes live there too — do not duplicate them here. RGB filters can output 4:4:4, so end chains with `format=yuv420p` and tag BT.709 explicitly. Order: normalise/WB → colorbalance → curves →
eq trim → lut3d creative → vignette → grain → format + tags.

```bash
# neutral unifying (oversaturated AI/phone): slight contrast, restrained sat, grain
-vf "eq=contrast=1.03:saturation=0.96:brightness=0.01,noise=alls=7:allf=t+u,format=yuv420p"
# warm/inviting
-vf "colorbalance=rs=0.06:gs=0.02:bs=-0.04:rh=0.05:gh=0.01:bh=-0.03,eq=contrast=1.05:saturation=1.08:brightness=0.01"
# filmic toe/shoulder approximation
-vf "curves=all='0/0.04 0.25/0.22 0.75/0.82 1/0.97',eq=contrast=1.03:saturation=0.96"
# teal shadows only (skin-safe split; mids untouched)
-vf "colorbalance=rs=-0.04:gs=0.02:bs=0.06:rh=0.03:bh=-0.02,eq=contrast=1.04:saturation=1.02,format=yuv420p"
# LUT at 50% (lut3d has no native strength; blend). 70%: A*0.3+B*0.7
-filter_complex "[0:v]split=2[orig][tolut];[tolut]lut3d=file=look.cube:interp=tetrahedral[lutted];[orig][lutted]blend=all_expr='A*0.5+B*0.5',format=yuv420p[vout]"
# bleach-bypass approximation: desaturated contrast branch is NOT available in
# one -vf chain; use split + blend overlay-style, then re-check skin (see §9)
# delivery tags
-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709
```

Named-stock FFmpeg recipes are approximations, not measured emulation. Grain encodes better at CRF 17–18; file size rises. Verify any chain on three frames (bright exterior, interior skin, saturated signage) before batch-
applying it — the same test set as LUT building (§12).

## 14. Mistakes, advanced moves, worked examples

Top mistakes: look before correction; LUT on wrong input; 2383 on 709 gamma; Gamma before exposure/WB; saturation before contrast; WB from skin; one IRE for all faces; teal in midtones; unprotected orange highlights; hard
qualifier matte; small/hard window spotlight; unanchored hue curves; matte blacks called film; grain before scaling/look; halation everywhere; frame-centred vignette; matching averages not objects; laptop screen only; full-
strength LUT; desaturation called bleach bypass; double colour-management conversion; unreviewed HDR→SDR tone-map shipped as the SDR master; grading shots in isolation so continuity breaks at the cut [1].

Advanced: **grading sandwich** — correct before the print transform, small creative moves *before* the print LUT so the stock responds to them, tiny output trims after. **Density before saturation** (§5). **Channel
crosstalk** via per-channel curves (blue toe up = teal shadows, blue shoulder down = warm highlights, mid-grey anchored). **Lum-vs-Sat photographic saturation**: clean shadows, creamy highlights, midtones carry faces.
**Parallel secondaries** from one base. **Timeline look + clip corrections** (§1). **Reference matching by distribution** — shadow density, highlight ceiling, neutral point, skin hue/saturation, palette families, where
saturation concentrates — never exact RGB from a differently lit reference. **Versioning**: stills/PowerGrades per approved look, named by input space and strength, so a look is reproducible across projects instead of re-
derived.

Worked example A (talking head, phone 709): no normalisation node; BAL exposure + WB from white wall; CONTRAST 1.12 / pivot 0.32; skin qualifier check on line, orange saturation −8% if needed; window lift face +0.3 stop,
outside −0.2; no LUT; grain `alls=6` equivalent only if compression allows; QC on phone. Worked example B (two cameras, Log + 709): group per camera, CST each to DWG/I or balanced 709; hero = wide; match close-ups
exposure→WB→contrast→skin; shared look on group post-clip (split tone, teal shadows only); secondaries per clip; output Rec.709 Gamma 2.4; play every cut before export. Worked example C (print look): balance in Cineon Film
Log space, pivot 0.46, 2383 LUT node at Key Output 0.65, halation threshold high, grain last; if skin goes orange, trim orange saturation before the LUT, not global saturation after.

## References and confidence

[1] JP Mboira, working colourist workflow (13-node tree, hero matching, skin, delivery/QC): https://jpmboira.com/blog/how-to-color-grade-a-film-in-davinci-resolve
[2] SwainUK beauty skin grading, citing Videomaker false-colour IRE ranges: https://swainuk.com/blog/colour-grading-skin-tones-beauty
[3] DFI Rentals, bleach bypass / ENR / CCE / ACE history and digital build: https://www.dfirentals.com/news/what-is-bleach-bypass-silver-retention-look
[4] Dolby Vision Color Grading Best Practices v4.2 (trim requirements): https://professional.dolby.com/siteassets/content-creation/dolby-vision-for-content-creators/dolby_vision_color-grading_best-practices_v4.2.pdf
[5] Netflix Studio Partner, Dolby Vision HDR mastering guidelines: https://studiopartner.netflix.net/studio/branded-dolby-vision-hdr-mastering-guidelines
Also: Blackmagic Resolve Beginner's/Colorist Guides (primaries, qualifier, windows, ColorSlice, HDR zones); CinePrint35/print-emulation literature (2383 vs 3513DI, Cineon input, halation in linear); FFmpeg filter documentation as verified in [04](04-colour-grading.md). **Unverified/recipe-grade, flagged in place:** skin IRE ranges are cited starting points, not standards; 2383/3513 model contrast/black numbers are model-specific; several numeric recipes (pivot examples, split-tone ranges, halation thresholds) are converged practitioner guidance, footage-dependent. Confidence: knows + can execute end to end; not yet tested by a scope-verified graded assignment with shot matching and print emulation.
