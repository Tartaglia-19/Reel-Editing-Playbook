# Colour Grading Workflow & Looks

Stage 6 bulk study, 2027-01-01. Confidence: knows + can execute (node order, matching, secondaries, looks, FFmpeg recipes); NOT yet tested (scope-verified grade + shot match + film-emulation assignment pending). Science: [39](39-colour-science.md). Quick emotion recipes stay in [04](04-colour-grading.md).

## Correction before look (the core split)
Correction = technical normalisation (exposure, WB, black/white, consistency), comparatively objective. Look = creative departure (palette, split tone, emulation, texture). Look first bakes cast/exposure errors in and every shot gets a different effective look.
```text
01 NORMALISE  colour management / CST / technical conversion
02 BALANCE    exposure + white balance
03 CONTRAST   black/white points, tonal curve
04 MATCH      shot-specific agreement with hero shot
05 LOOK       palette / print emulation / LUT
06 SECONDARIES skin, sky, wardrobe, distractions
07 FINISH     vignette, grain, halation/bloom, output trim
```
One node one job, labelled. Shared look on group post-clip/timeline nodes; shot corrections on clip nodes before it. Noise reduction before heavy contrast/grain. Grain/halation/vignette late. QC: bypass LOOK — if exposure/WB collapses, correction and look are mixed. Parallel nodes run secondaries from same base without contaminating each other; layer nodes blend (e.g. bleach bypass sandwich, look at partial strength). Key Output Gain 0.5–0.7 ≈ 50–70% node strength.

## Normalisation and LUT input discipline
Decide input/working/output before creative controls. Log/RAW → managed space/CST → Rec.709 SDR. Display-ready 709 phone footage gets no Log conversion. Creative 709 LUT expects balanced 709; technical Log LUT expects exact named curve+gamut; Resolve Kodak 2383/Fuji Film Looks expect Cineon Film Log input, not 709 gamma.
A 3D LUT only maps RGB triplets; it cannot know the input space. S-Log3 mid-grey ~41% signal fed to a 709 LUT reads as bright midtones → flat/washed. 709 into Log LUT = contrast twice → crushed/clipped/oversaturated. Two Log formats are not interchangeable.
```text
Log → exposure/WB node → CST or manufacturer conversion → balanced 709 → creative LUT 40–70% → secondaries → texture
```
Colour-managed project already transforms — do not add duplicate technical conversion.

## Primaries: Lift/Gamma/Gain/Offset
Lift=shadows/black point, Gamma=midtones/faces, Gain=highlights/white point, Offset=whole image (exposure/WB). Ranges overlap; "0–25/25–75/75–100%" bands are a simplification, not boundaries.
Order: Offset/exposure → WB (Temp then Tint, neutral aligned on RGB parade) → Lift black → Gain white → Gamma faces → Contrast/Pivot → Saturation last (contrast changes perceived saturation).
Targets (Rec.709 SDR starting points, not laws): meaningful detail not flat at 0 or 100; avoid crushing important shadows below ~5 IRE or clipping important highlights above ~95–100 unless deliberate. Lighter-skin key highlights often 55–70 IRE; deeper skin correctly lower — never force one IRE. Speculars/lamps/windows may clip; protect skin/sky/story highlights. WB from known neutral (shirt/concrete/paper/card), never skin alone (skin is warm; neutralising it greys the face). Blue shadows + warm highlights cannot be fixed by one Temp move: Lift colour shadows, Gain colour highlights. Do not neutralise intentional mixed light.
Contrast/Pivot: Contrast 1.0 neutral; Pivot = tonal centre of expansion. Examples: gentle 1.035/pivot 0.39; D-Log example 1.25/0.435; talking-head punch 1.1–1.2/0.3; upstream pivot 0.45–0.48 before strong 2383 toe. 0.435 is a plausible default, not magic. Set pivot near subject tones, add only enough contrast to separate without clipping skin.
Saturation (Resolve): 50 neutral; 45 tames electric colour after contrast; skin-only 55–60 adds life; global 70+ = orange/fake faces. Prefer Colour Boost/vibrance (raises muted more than saturated) when protecting skin. Judge saturation after tonal shaping on vectorscope + skin.

## Shot matching (hero-shot method)
Lock edit first. Normalise all cameras to same space. Hero shot per scene: natural skin, full tonal range, shared location elements, often the wide. Balance hero neutral, then match each shot in order: exposure (waveform) → WB (parade) → contrast (black/white/slope) → saturation/hue (vectorscope) → skin final judge. One shared look after matching. Play across every cut at speed — matching is judged at the cut, not on stills.
Match the same object/face, not average brightness of different compositions. Faces before backgrounds. Auto Shot Match needs normalised ungraded targets, is fooled by large coloured backgrounds: first pass only. Chart matching needs even light, unclipped patches, correct gamma. Convert each camera from its own Log/gamut first; never match Log against Log.

## Secondaries
HSL Qualifier selects by hue/saturation/luminance. Sample midtone target, Highlight matte on, refine ranges, softness/feather, Clean Black/White + blur/denoise matte, then correct smaller than instinct. Play it: clean still matte can crawl in motion. Failures: skin key also takes tan walls/wood/orange clothes; narrow hue holes skin; hard edges outline; 8-bit phone footage bands/noisy mattes; Log saturation compressed so keys work better after conversion. Best practice: loose Power Window (where) + Qualifier (which colour).
Power Windows (ellipse/rect/polygon/gradient, tracked): lift face, darken background, vignette, restrict qualifier to one person, grade outside to protect skin. Draw larger/softer than feels right (vignette feather ~0.45 starting point), track, correct ≤~0.5 stop first, bypass-check visibility, inspect hair/shoulders/edges in playback.
Hue curves: Hue-vs-Hue (greens→teal, yellows→orange), Hue-vs-Sat (tame neon, strengthen sky), Hue-vs-Lum (darken sky, lift skin family), Lum-vs-Sat (desaturate shadows/highlights), Sat-vs-Sat (compress extremes), Sat-vs-Lum (density). Anchor neighbouring hues so only target family moves. Small shifts beat rotating a family across the wheel. Curves refine; they cannot replace production design.
Colour separation strongest→weakest: production design (wardrobe/walls/practicals) > lighting (warm key/cool bg, backlight, negative fill) > exposure > hue (orange skin vs teal bg) > saturation > density. Subtractive density: film dye absorbs light, saturated colours get darker/richer; digital saturation makes them brighter/neon. Resolve ColorSlice (R/Skin/Y/G/C/B/Mg hue/sat/density): density first, saturation sparingly, hue small.

## Skin tones
Vectorscope angle=hue, radius=saturation; skin line between red/yellow targets (~11 o'clock; cited 123° vs 133° by convention — use drawn line). Skin depths cluster near same hue; melanin changes luminance/saturation more than hue. Toward red = flushed/magenta; toward yellow/green = jaundiced. Balance globally first, check evenly lit forehead/cheek, correct skin in secondary (do not destroy shot WB), compare saturation distance to hero, check shadow side separately (teal shadows grey-blue deeper skin), play the cut.
Never one IRE/saturation for all faces. Underexposed skin goes muddy under teal-orange; overexposed skin loses hue, no qualifier restores clipped colour. Mixed-skin groups: expose/light so deepest skin keeps detail without blowing lightest — lighting problem first. Guardrails: if skin too orange after look, cut orange saturation ~5–15% (Hue-vs-Sat) before global saturation. Slightly warm of line = beauty/fashion look choice, not correction.

## Tonal curve: toe, shoulder, rolloff
Filmic = toe (shadows roll to black gradually) + straight midtones + shoulder (highlights roll to white broadly). "Cinematic" is mostly soft shoulder + controlled black density + restrained dense saturation + separation + texture last, not a cast.
Starting curves: gentle S (10%→5%, 90%→95%); stronger `0/0, .25/.15, .5/.5, .75/.85, 1/1`; filmic toe/shoulder black out 0.04–0.07, white out 0.94–0.97, e.g. `0/0.04, .25/0.22, .75/0.82, 1/0.97`; faded vintage = raised left endpoint (charcoal black). Soft-clip knee ~80–85% of ceiling; highlight rolloff 25–40% rescues sky, <85% mostly untouched at 30%. White ceiling 94–97% = printed/faded whites, grey if overdone. Desaturate near white (Lum-vs-Sat) as film does. Per-channel rolloff shifts hue (orange sunset→yellow); hue-preserving is cleaner, per-channel more filmic/less controlled.
Shadows: lifted blacks = air/fade but expose noise and cut contrast; crushed = density but erase hair/clothing separation. Desaturate deepest shadows (coloured noise). Tint after density. Check phone in bright ambient: dark-room-rich grade can be unreadable outdoors.

## Split toning and teal-orange
Split tone: shadow hue ≠ highlight hue, mids protected. Lightroom-style start: shadows hue 190–230 sat 15–35, highlights hue 30–50 sat 10–25, balance 0 to +15 portraits. Resolve: Lift slightly teal/blue, Gamma neutral, Gain slightly warm only if needed; Log wheels/curves for tighter tonal separation. Visible in neutrals/shadows before faces; every neutral blue + every highlight orange = too strong for naturalism.
Teal-orange works because skin (orange family ~25–35°) sits opposite teal (~185–200°): maximum separation at similar brightness, exaggerating warm skin/practicals vs cool shade/sky/glass already in scene; survives phone daylight/compression. Build: correct first, expose skin properly, teal only in shadows (Lift/Log shadow), Gamma neutral, Gain slightly orange or neutral, Hue-vs-Hue greens/blues→teal and yellows→orange, Hue-vs-Sat competing greens/magentas −8–10%, orange/teal boosts modest (+15%/+12% in one recipe = aggressive), protect skin by qualifier/window, check skin line + deeper-skin shadow side. Failures: orange all highlights = sunburn; teal mids = grey-green faces; foliage forced teal = artificial; global saturation = neon; look before correction = skin hue varies per shot; forcing on scenes with no warm/cool separation = dated imitation. Alternatives: analogous palettes (amber-magenta, green-cyan), luminance/backlight separation, colour in wardrobe/practicals.

## Bleach bypass, print emulation, vintage
Bleach bypass retains metallic silver over dye image: lower saturation, higher contrast, dense blacks, hard highlights, coarser grain, chalky skin (ENR *Saving Private Ryan*, CCE *Se7en*). Digital: corrected colour + high-contrast mono branch blended Overlay/Luminosity ~30–60% (85% = extreme), saturation down, contrast rebalanced, grain. Not mere desaturation (soft grey). War/crime/harsh realism yes; beauty/food/romance no. Light with more fill (shadows thicken).
Print emulation = negative response + subtractive density + print stock (2383/Fuji 3513DI). Single LUT approximates; cannot respond like full model. Kodak 2383: higher contrast, deep blacks (strong emulations lock shadows ~2–4 IRE), warm amber skin, rich reds, olive-gold foliage, cool cyan shadow undertone. Fuji 3513DI: gentler contrast/softer toe, cooler restrained palette, emerald-cyan greens, pastel-peach skin, calmer editorial feel. Model numbers (2383 contrast ×1.16 black 0.012; Fuji ×1.10 black 0.016) are model-specific, not constants. Resolve D55/D60/D65 variants change warmth, not quality.
2383 tree: exposure/WB → CST camera Log/gamut → Rec.709 primaries + Cineon Film Log gamma → optional sandwich tweaks → 2383 LUT → halation/grain/vignette. Directly on 709 gamma = crushed shadows, clipped reds.
Manual vintage: black out 0.04–0.07, white 0.94–0.97, gentle S, saturation down or density, warm highlights, cool/green shadows by stock, desaturate extreme highlights/deep shadows, grain last. Matte blacks alone ≠ film (washed without shoulder/density/texture).

## Halation, bloom, grain, vignette (finish, in that order of thinking)
Halation: light reflects off anti-halation backing into red layer = red/orange glow on high-contrast highlight edges. Recipe: isolate >~82% luminance, tint hue 15–25°, blur two scales (e.g. 6px + 24px), Screen 20–30%; or Resolve Halation OFX late, reduce until only true highlights (bulbs/neon/windows/chrome/sun) bloom. Dehancer gentle 15–20%. Failure: pink everywhere, glow on ordinary skin highlights, threshold before contrast selecting half the frame.
Bloom: broader highlight softness, not necessarily red. Subtle 0.6–0.8px blur removes clinical 4K micro-contrast (16mm feel). After look, before grain (grain stays crisp). Do not destroy eyes/text/product edges.
Grain last, after scaling and look, temporal (changes per frame). Resolve 35mm preset 8–15% opacity subtle; FFmpeg `noise=alls=5–9:allf=t+u`, >~12 visibly noisy + harms compression. Check 100% and in motion. Grain costs bitrate and platform transcode may smear it; higher export bitrate preserves more, transcoding still outside control.
Vignette directs attention, not black tunnel: soft ellipse outside-grade feather ~0.45, edge −0.2 to −0.4 stops; centre on subject if off-centre. FFmpeg `vignette=PI/6` subtle, `PI/5` moderate, `PI/3.5` strong. Check skies/walls for banding.

## LUT craft
Technical conversion 100%; Log look as designed then trim; creative 709 LUT 25–70% (converged guidance 40–70%); print emulation 50–80% workflow-dependent. Full strength rarely survives mixed lighting (built under one exposure/WB/camera/palette).
Building: grade hero manually, export only look portion as 33-point .cube (17-point bands skies), test bright exterior / low-light interior / different skin / saturated signage-foliage / neutrals, reduce strength until skin+neutrals survive, name expected input (`look_rec709_33.cube`).
Buying: ask exact input space, Log/709/Cineon, technical vs creative vs both, build camera/exposure/WB, skin protection, crush/clip on test footage, strength control. A LUT cannot fix clipped highlights, noisy underexposure, baked wrong WB in 8-bit, unseparated mixed light, poor design, shot inconsistency. In Resolve: LUT own node, Key Output Gain 0.4–0.7, correct before, small trims after. Skin breaks before background reaches look = LUT too global; secondaries or manual look.

## FFmpeg execution (batch/repeatable; no scopes/windows/qualifiers)
Filters: `eq` (brightness 0, contrast 1, saturation 1, gamma 1 neutral), `curves` points, `colorbalance` rs/gs/bs shadows, rm/gm/bm mids, rh/gh/bh highlights (−1..1), `colortemperature` (~6500 neutral), `hue` h=degrees s=multiplier, `lut3d=file=`, `noise`, `vignette`. RGB filters can output 4:4:4 — set `-pix_fmt yuv420p` and tag BT.709 explicitly.
Order: normalise/WB → colorbalance → curves → eq trim → lut3d creative → vignette → grain → format + tags.
```bash
# neutral unifying (oversaturated AI/phone): slight contrast, restrained sat, grain
-vf "eq=contrast=1.03:saturation=0.96:brightness=0.01,noise=alls=7:allf=t+u,format=yuv420p"
# warm/inviting
-vf "colorbalance=rs=0.06:gs=0.02:bs=-0.04:rh=0.05:gh=0.01:bh=-0.03,eq=contrast=1.05:saturation=1.08:brightness=0.01"
# filmic toe/shoulder approximation
-vf "curves=all='0/0.04 0.25/0.22 0.75/0.82 1/0.97',eq=contrast=1.03:saturation=0.96"
# LUT at 50% (lut3d has no native strength; blend). 70%: A*0.3+B*0.7
-filter_complex "[0:v]split=2[orig][tolut];[tolut]lut3d=file=look.cube:interp=tetrahedral[lutted];[orig][lutted]blend=all_expr='A*0.5+B*0.5',format=yuv420p[vout]"
# delivery tags
-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709
```
Named-stock FFmpeg recipes are approximations, not measured emulation. Grain encodes better CRF 17–18, file size rises.

## QC
Scopes: waveform no unintended flat clip; parade neutrals aligned, no early single-channel clip; vectorscope skin on line, saturation not beyond target boxes unintentionally; histogram alone insufficient (no position, no skin hue).
Visual: bypass look (correction coherent), bypass secondaries (no edges/crawl), play every cut, first+last frames, hair vs background, forehead/teeth/eyes/white clothing/saturated signage, skies/walls banding, shadow noise after lift/split/grain, halation only true highlights, grain in motion post-export, phone + monitor, night-mode off while judging WB, reference stills at similar size (do not chase references with different lighting/design).
Technical: one input transform, LUT input matches, no duplicate Log conversion, Rec.709 tagged, yuv420p after RGB chain, bitrate enough for grain, no channel clipping hidden by uncalibrated screen.

## Mistakes (top 20, condensed)
Look before correction; LUT wrong input; 2383 on 709; Gamma first; saturation before contrast; WB from skin; one IRE all faces; teal mids; orange highlights unprotected; hard qualifier matte; small/hard window spotlight; hue curves unanchored; matte blacks called film; grain before scaling/look; halation everywhere; vignette frame-centred not subject-centred; matching averages not objects; laptop screen only; full-strength LUT; desaturation called bleach bypass.

## Advanced
Grading sandwich: correct before print transform, small creative moves before print LUT so stock responds, tiny output trims after. Density before saturation. Channel crosstalk via per-channel curves (blue toe up = teal shadows, blue shoulder down = warm highlights, mid-grey anchored). Lum-vs-Sat photographic saturation (clean shadows, creamy highlights, mids carry faces). Parallel secondaries. Timeline look + clip corrections. Reference matching by distribution (shadow density, highlight ceiling, neutral, skin hue/sat, palette families, saturation concentration), never exact RGB from differently lit reference.

Sources: Blackmagic Resolve manual/training excerpts (nodes, qualifier, windows, ColorSlice); professional colourist workflow guides (hero matching, pivot/saturation examples); vectorscope/skin-line references; teal-orange construction guides; bleach-bypass process literature (ENR/CCE); Kodak 2383 vs Fuji 3513 emulation comparisons; halation/grain recipes (Dehancer/Resolve OFX/FFmpeg); FFmpeg cookbook colour/LUT filters. Numeric recipes are starting points, footage-dependent; SEO-grade sources flagged, principles cross-checked.
