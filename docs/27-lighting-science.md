# 27 — Lighting Science: Ratios, Falloff, Softness and Colour

> Stage 3 of the visual-mastery curriculum (Part 3, with Part 2 shot language
> to follow). Researched 2027-01-01. Confidence: **knows (documented)** /
> **can execute** as a written lighting plot and AI-generation instruction /
> **not yet actually tested** with a scored three-point portrait assignment.
> Reading is not mastery.

## The three dials

Every lighting decision is one of three independent dials. Naming which dial
you are turning prevents most amateur fixes:

| Dial | Set by | One end | Other end |
|---|---|---|---|
| Quality | Apparent size of the source at the subject | Soft: big + close, wide penumbra, wrap | Hard: small + far, crisp shadow, texture |
| Colour | Colour temperature (kelvin) of source vs camera white balance | Warm: ~3200 K tungsten | Cool: ~5600–7500 K daylight/shade |
| Mood | Lighting ratio (stops between lit and shadow side) | High-key: low ratio, open, safe | Low-key: high ratio, tense, sculpted |

Direction (where the key sits) is the fourth choice, and it selects the named
portrait patterns below. A soft source can be a front key, a side light or a
fill; quality, colour, ratio and direction do not imply each other.

## Core principles

### 1. Inverse-square falloff: distance is exposure

For a small source, illuminance falls with the square of distance:
`I2 = I1 x (d1/d2)^2`. Double the distance, quarter the light, **two stops**
darker. Halve the distance, four times the light.

- Worked: 800 lux at 2 m becomes 200 lux at 4 m (factor 4 = 2 stops), and
  3200 lux at 1 m.
- Subject-to-background separation is mostly falloff, not power: a key 1 m
  from the face with a wall 2 m behind the face puts the wall 3 m from the
  key, so the wall receives `(1/3)^2 = 1/9`, about 3.2 stops less. Move the
  same key to 4 m and the wall at 6 m receives `(4/6)^2 = 0.44`, only
  1.2 stops less — the background brightens and separation collapses.
- A close key also falls off *across* the subject (near cheek much brighter
  than far cheek), which adds modelling. A distant key is even across the
  subject and flatter, but needs far more power for the same exposure.
- Practical consequence: to darken a background, move the key **closer** to
  the subject (and dim it), not farther away. To light a room evenly, move
  sources back and accept the power cost.

### 2. Softness is apparent size, not a fixture label

Softness is how large the source looks **from the subject's position**. The
shadow has an umbra (fully dark core) and a penumbra (gradient edge); a large
apparent source widens the penumbra and wraps around curved surfaces.

- Rule of thumb: if the source, as seen from the subject, is at least as wide
  as the subject, the light reads soft. For a close-up that is roughly
  shoulder-width, a few feet from the face.
- A 4x4 ft diffusion frame is soft at ~1 m and noticeably hard at ~6 m. The
  frame did not change; its apparent size did.
- Only three ways to soften: make the source bigger, move it closer, or bounce
  it off something big. Diffusion helps only because the diffusion material
  becomes the new, larger source — a small diffuser on a fixture head mostly
  costs output. The lamp must fill the whole diffusion frame evenly; a hot
  spot turns a big frame back into a small source.
- Diffusion density (quarter/half/full grid cloth, 216, muslin) changes how
  even the glow is and how much output is lost, not the source size.
- **Bounce**: firing into foamcore, bead board, an Ultrabounce or a white wall
  makes that surface the source. Bounce loses more output than diffusion of
  the same size. A **book light** (bounce into a white frame, then through
  diffusion) gives a very even, wrapping key.
- Hard light is a choice, not a failure: small/distant sources give crisp
  shadows, visible texture and noir/drama character. Commercial/beauty work
  usually chooses soft because skin reads better.

### 3. Three-point lighting and the lighting ratio

- **Key**: main source, sets exposure and shadow direction. Classic position
  30–45 degrees to one side of camera, slightly above eye level (up to ~45
  degrees elevation for portrait patterns).
- **Fill**: opposite side or near camera axis, softer and dimmer. Its job is
  to decide how dark the shadow side is, not to cast a second set of shadows.
  A bounce card often does this better than a second lamp.
- **Back/rim/hair light**: behind and above the subject, drawing a bright edge
  on hair and shoulders for separation from the background. A fourth,
  background light is common.
- **Lighting ratio** = (key + fill) / fill, measured at the subject: the lit
  side receives both, the shadow side only fill. Each doubling of the ratio
  is one stop of contrast: `stops = log2(ratio)`.

| Ratio | Stops apart | Key alone vs fill | Reads as | Typical use |
|---|---|---|---|---|
| 2:1 | 1 | Key = fill | Open, friendly, flat-ish | Comedy, news, commercials |
| 3:1–4:1 | ~1.6–2 | Key = 2–3x fill | Dimensional, flattering | Most drama, interviews |
| 8:1 | 3 | Key = 7x fill | Moody, thriller | Noir-leaning drama, horror |
| 16:1–32:1 | 4–5 | Key = 15–31x fill | Shadow side near black | Classic noir, chiaroscuro |

- Worked: key alone 300 lux, fill alone 100 lux. Lit side 400, shadow side
  100, ratio 4:1 (2 stops). Halving the fill to 50 lux gives 350/50 = 7:1,
  not 8:1 — the key+fill definition matters when dimming.
- With two identical fixtures, ratio by distance alone: fill must sit
  `sqrt(key multiple)` times farther than the key. For 4:1 (key alone = 3x
  fill), fill distance = ~1.73x key distance.
- Ratios are rules of thumb judged on the monitor, not laws. Skin tone,
  wardrobe and background value shift what a given ratio looks like.

### 4. Named patterns are key positions on a circle

Azimuth is measured from the camera-to-subject axis (0 degrees = behind
camera, 90 degrees = side); elevation above eye line.

| Pattern | Azimuth | Elevation | Signature | Fill |
|---|---|---|---|---|
| Butterfly (Paramount) | ~0° | 30–45° | Symmetrical shadow under nose, sculpted cheekbones | Reflector below chest (clamshell), about -1 stop |
| Loop | ~30° | ~30° | Small downward nose shadow, everyday flattering | Bounce or soft fill, 2:1–3:1 |
| Rembrandt | 45–55° | 35–45° | Inverted triangle of light on shadow cheek under the eye | Optional, 1.5–2 stops below key (~4:1) |
| Split | 90° | 0–15° | Exactly half the face lit | None for 8:1+, or about -2.5 stops for faint texture |
| Rim/edge | Behind subject | Above | Bright outline only, face in shadow | Whatever the scene motivates |

- **Broad vs short lighting**: with the face turned, key on the camera-facing
  side is broad (widens the face); key on the far side is short (slims it,
  more modelling). Short lighting is the usual dramatic default.
- **Chiaroscuro** is not a position but a ratio-plus-background choice: strong
  directional key, high ratio, dark background, modelled form emerging from
  darkness.
- **High-key** = low ratio, bright background, few shadows. **Low-key** =
  high ratio, dark background, shadows carry the mood. Neither is a synonym
  for over- or underexposed.

### 5. Negative fill, flags and control

Light bounces off walls, floor and wardrobe and fills shadows whether you
want it or not. Controlling bounce is half of lighting.

- **Negative fill**: a black flag/cloth on the shadow side absorbs bounce,
  raising contrast without adding light. The most underrated tool; adding
  light everywhere is how frames go muddy.
- **Flags** cut light completely; **grids** narrow a soft source's spread so
  it stays off the background; **barn doors/snoots** shape hard sources.
- Ceiling bounce makes a whole room a soft source fast, but kills direction
  and contrast — plan negative fill to restore shape.
- Motivated/practical lighting: every visible source in frame (window, lamp,
  screen, neon) should justify the direction and colour of the key. If the
  key comes from camera-left, something in the world should plausibly be
  there. Unmotivated direction is a common AI-image tell.

### 6. Colour temperature, white balance and mixed light

Colour temperature is the colour of a heated black body, in kelvin. Low
numbers are orange ("warm"), high numbers blue ("cool") — opposite to the
everyday words.

| Source | Approx. K |
|---|---|
| Candle/firelight | ~1800–1900 |
| Household tungsten bulb | ~2700 |
| Studio tungsten | 3200 |
| Fluorescent / cheap LED | ~4000, often greenish |
| Morning/evening sun | ~4000–4500 |
| Midday daylight / daylight LED | 5600 |
| Overcast sky | ~6500 |
| Open shade / blue sky | ~7000–7500+ |

- Cinema standardised on two balances: **3200 K tungsten** and **5600 K
  daylight**. White balance tells the camera which temperature to render as
  neutral. Set WB to the dominant source on the subject.
- Creative WB: set WB below the real source and the image warms; set it above
  and the image cools (clinical/night). This is a look decision, made once
  per scene, not per shot.
- **Mixed light has no correct WB.** A face lit by a 5600 K window on one side
  and a 3000 K lamp on the other cannot be neutralised on both sides. Three
  fixes, in reliability order: (1) kill one source; (2) match sources —
  bi-colour LEDs (roughly 2700–6500 K) dialled to the window, or gels:
  **CTO** warms a daylight source toward tungsten, **CTB** cools tungsten
  toward daylight, in full/half/quarter strengths; gel on the window itself
  also works; (3) mix on purpose — warm practical in the background against a
  cool key, or a cool moonlight edge on a warm interior — where the contrast
  is motivated and consistent across cuts.
- **Minus-green** (magenta) gel removes the green spike of fluorescent/cheap
  LED; plus-green adds it to match existing fluorescents.

### 7. CRI and TLCI: the flaw you cannot grade out

Kelvin says what colour a light is; it says nothing about how faithfully it
renders colours. Two 5600 K lights can render skin differently.

- **CRI** scores a source 0–100 against a reference of the same temperature.
  The boxed number (Ra) averages only samples R1–R8, all low-saturation
  pastels. **R9 (saturated red)** is excluded from Ra, is the hardest colour
  for LEDs, and is exactly what skin and lips need — check R9 separately.
- **TLCI** models a camera sensor and display instead of the human eye, over
  more reference colours; it answers what the camera records. Prefer TLCI
  when published.
- Working thresholds: 95+ target for skin/product; 90–94 acceptable for faces;
  85–89 skin starts to suffer; below 85 avoid for people. A spectral gap or
  green tint from a cheap LED cannot be fully removed by white balance or
  grading — the information was never recorded.

## Implementation steps: a written lighting plot

1. Choose the ratio from the mood first (table above), then the pattern
   (azimuth/elevation), then quality (source size/distance), then colour
   (one baseline temperature; everything else an intentional accent).
2. Place the key for pattern and falloff: distance sets background darkness.
   Compute background stops with `(d_subject/d_background)^2`.
3. Set fill to hit the ratio: measure or estimate key-alone and fill-alone,
   apply (key+fill)/fill. Prefer bounce for fill to avoid double shadows.
4. Add rim/back light only as strong as separation needs; check it does not
   spill onto the background or lens.
5. Add negative fill on the shadow side if room bounce flattens the ratio.
6. Match or motivate every colour source; set WB once for the scene.
7. Check on the monitor: shadow-edge quality (penumbra width), catchlights,
   ratio on the face, background value, mixed-colour sides of the face.

### Translating a setup into an AI-generation instruction

Physical specificity beats mood words. Instead of "cinematic lighting", write
the setup the model should simulate:

> "Single large soft key from camera-left at 45 degrees azimuth, 40 degrees
> elevation, close to subject (Rembrandt triangle on shadow cheek), 4:1
> ratio, faint bounce fill from camera-right, subtle rim light on hair from
> behind-right, dark background falling to black, 3200 K warm practical lamp
> visible in background, camera white-balanced to 5600 K daylight key, no
> second shadow, consistent light direction across shots."

Consistency checks across generated shots: shadow side stays the same side,
catchlight position matches key azimuth, background falloff matches key
distance, warm/cool sides of the face do not swap between cuts.

## Common mistakes

- Calling a fixture "soft" while placing a small source far away; softness is
  apparent size at the subject.
- Diffusion taped to a lamp head with a hot spot: output lost, source still
  small.
- Fill as a second hard lamp opposite the key: double nose shadows, flat face.
  Bounce or near-axis soft fill instead.
- Moving the key back to darken the background — falloff math says the
  opposite; move it closer and dim.
- Dimming fill and assuming the ratio doubles; with (key+fill)/fill it does
  not (300/100 = 4:1, 300/50 = 7:1).
- Mixed window + tungsten with auto white balance drifting between shots.
  Lock WB; match, kill or motivate the second source.
- Trusting boxed CRI Ra without R9/TLCI for skin work.
- Adding lights to fix flatness when negative fill (removing bounce) is the
  actual fix.
- Rim light so strong it reads as a second key and outlines the subject like
  a sticker.
- In AI prompts: mood adjectives with no direction, ratio or temperature, so
  every generated shot invents a different setup.

## Advanced techniques

- **Book light / cove**: bounce plus diffusion (or lamps into a curved cove)
  for an even, wrapping key that still has direction.
- **Window as key with control**: sheer/diffusion outside the window enlarges
  the apparent source and tames direct sun; negative fill opposite restores
  modelling; CTO on the glass matches interior tungsten.
- **Volumetric/god rays**: need a hard, directional source plus atmosphere
  (haze) and a dark background; a soft source cannot make defined shafts.
- **Neon/mixed-temperature design**: saturated colour must be motivated by a
  visible source and balanced against a neutral key on skin, or skin goes
  unrecoverable.
- **Silhouette**: expose for a bright background, subject unlit or rim only;
  ratio effectively infinite on the camera side.
- **Day-for-night and moonlight**: cool edge (high-K source or CTB) plus low
  ratio control; keep one warm practical for depth contrast.

## Practical assignment (not yet scored)

Three-point portrait, one subject, fixed camera: shoot or simulate butterfly,
loop, Rembrandt and split by moving only the key; at Rembrandt, produce 2:1,
4:1 and 8:1 by changing only fill; repeat Rembrandt with the key at 1 m and
4 m (matched exposure) and record background value change. Score /100 on
pattern accuracy, ratio accuracy, shadow-edge quality, colour consistency
and background control. Until this is done, this guide is theory.

## References (read 2027-01-01)

- Younes Film, "Key, Fill and Back" — https://younesfilm.com/blog/key-fill-back
- Infinite Creation, "3-Point Lighting & Cinematic Contrast Ratios" —
  https://infinitecreation.io/tutorial-three-point-lighting-contrast-ratios
- KinnyTools, "3D Studio Lighting Setup Guide" —
  https://www.kinnytools.com/blog/3d-studio-lighting-setup-guide
- Creator Kit Lab, "Colour Temperature and CRI" —
  https://creatorkitlab.co.uk/blog/colour-temperature-cri-mixed-lighting/
- LumaMotive, "Colour temperature and mixed light" —
  https://lumamotive.com/guides/colour-temperature-and-mixed-light/
- DFI Rentals, "Hard Light vs Soft Light" —
  https://www.dfirentals.com/news/hard-light-vs-soft-light
- No Film School, "6 Things Every Beginner Should Know About Lighting" —
  https://nofilmschool.com/only-lighting-crash-course

Confidence: knows (documented, cross-checked across sources) / can execute as
a lighting plot and AI prompt specification / not yet actually tested.
