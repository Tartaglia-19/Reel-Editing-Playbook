# 25 — Photography and Optics: Exposure, Lenses, Depth of Field

> Stage 2 of the visual-mastery curriculum (Part 1 + optics from Part 12).
> Researched 2027-01-01. Confidence: **knows (documented)** / **can execute** in
> prompts and shot planning / **not yet actually tested** with a scored stills
> assignment. Reading is not mastery.

## Core principle: one stop is the only currency

A **stop** is a doubling or halving of exposure. Aperture, shutter speed and
ISO are interchangeable for brightness, but each has a different visible side
effect. Choosing an exposure is choosing which side effects you accept.

| Control | Full-stop scale | +1 stop | Side effect |
|---|---|---|---|
| Aperture | f/1.4, 2, 2.8, 4, 5.6, 8, 11, 16, 22 | f/8 → f/5.6 | Shallower depth of field |
| Shutter | 1/1000, 1/500, 1/250, 1/125, 1/60, 1/30 s | 1/250 → 1/125 | More motion blur / shake |
| ISO | 100, 200, 400, 800, 1600, 3200 | 400 → 800 | More noise, less dynamic range |

- f-number `N = focal length / entrance-pupil diameter`. A 50 mm lens at f/2
  has a 25 mm opening; at f/4, 12.5 mm. Area scales as `1/N²`, so multiplying
  N by √2 (≈1.414) halves the light — that is why the f-scale looks irregular.
- Equivalent exposures, different pictures: f/8 at 1/125, ISO 200 =
  f/4 at 1/500, ISO 200 (two stops shallower focus, two stops less blur) =
  f/8 at 1/250, ISO 400 (same focus and blur, more noise).
- Exposure value at ISO 100: `EV = log2(N² / t)`, t in seconds.
- **Sunny 16:** bright sun, ISO 100 → f/16 at about 1/100–1/125 s. A sanity
  check when a meter reading looks wrong.
- Meters place the measured area near a mid-tone (~18% grey). Snow, white
  walls and backlit faces fool reflected meters; expose for the face, not the
  average. This is the physical reason AI prompts must state subject exposure
  separately from background brightness.

## ISO is gain, not light

ISO amplifies the captured signal; it does not add photons. Signal and shot
noise grow together, highlight headroom shrinks, and dynamic range falls as
ISO rises. Practical order of operations:

1. Set aperture for the depth of field you want.
2. Set shutter for the motion rendering you want.
3. Raise ISO only to close the remaining gap — or add light / open up.
4. Auto ISO with a ceiling you have tested is a valid professional workflow,
   not a failure.

## Shutter: stills vs video are different disciplines

**Stills — reciprocal rule:** hand-held minimum ≈ `1 / (equivalent focal
length)`. 50 mm → 1/50 s or faster; 200 mm on APS-C (300 mm equivalent) →
about 1/300 s. Stabilisation buys roughly 3–5 stops on modern systems, but it
does not freeze a moving subject. Freeze running/action around 1/1000 s;
deliberate water/traffic blur at 1/4 s or slower needs support.

**Video — 180° shutter rule:** exposure time = half the frame interval.

| Frame rate | 180° shutter | Note |
|---|---|---|
| 24 fps | 1/48 s (use 1/50) | Cinema cadence |
| 25 fps | 1/50 s | Also flicker-safe on 50 Hz mains |
| 30 fps | 1/60 s | Flicker-safe on 60 Hz mains |
| 60 fps | 1/120 s | Slow motion keeps matching blur |
| 120 fps | 1/240 s | Strong slow motion |

Formula: `shutter time = (angle / 360) × (1 / fps)`. Narrow angles (45–90°)
give sharp, staccato, anxious motion (the *Saving Private Ryan* beach look is
reportedly ≈45°); wide angles (270–360°) smear into dreamy blur. Because
shutter is locked by frame rate, daylight video exposure is controlled with
aperture, ISO and **ND filters**: bright sun at 24 fps, 1/50 s, f/2.8,
ISO 100 needs roughly **6 stops of ND (ND64)** — five stops from f/16→f/2.8
plus one from 1/100→1/50 against Sunny 16. That single calculation explains
most "why does my phone video look choppy in daylight" failures: auto exposure
shortens the shutter instead of adding ND.

Flicker: mains-powered lights pulse at 100 Hz (50 Hz countries) or 120 Hz
(60 Hz). Safe shutters divide the pulse: 1/50, 1/100, 1/200 in 50 Hz regions;
1/60, 1/120, 1/240 in 60 Hz regions.

## Focal length, perspective, crop factor

- Focal length is the optical-centre-to-sensor distance at infinity focus,
  not the physical lens length. Doubling focal length halves the width of
  scene captured and doubles subject size from the same spot.
  Full-frame diagonal angle of view: 24 mm ≈ 84°, 50 mm ≈ 47°, 200 mm ≈ 12°.
- **Perspective is set by camera position, not by the lens.** Telephoto
  "compression" is the look of shooting from far away; wide-angle
  "distortion" is the look of standing close. Proof: shoot wide and telephoto
  from one spot, crop the wide frame to match — proportions are identical
  apart from resolution and blur. For a head-and-shoulders frame, 24 mm puts
  you ~35 cm from the face, so the nose (≈10 cm closer than the ears) renders
  ~30% larger relative to them. Fix faces by moving back, then choose the lens
  that frames correctly from there.
- **Crop factor** = full-frame diagonal (43.3 mm) / sensor diagonal.
  Equivalent focal length = actual × crop factor. The lens never changes;
  only the recorded slice does.

| Format | Crop | 50 mm frames like | Lens that frames like 50 mm |
|---|---|---|---|
| Full frame 36×24 mm | 1.0× | 50 mm | 50 mm |
| APS-C (most) | 1.5× | 75 mm | ≈33 mm |
| APS-C (Canon) | 1.6× | 80 mm | ≈31 mm |
| Micro Four Thirds | 2.0× | 100 mm | 25 mm |
| 1-inch type | ≈2.7× | ≈135 mm | ≈18 mm |
| Medium format 44×33 mm | ≈0.8× | 40 mm | ≈63 mm |

- Depth-of-field equivalence at matched framing: multiply the f-number by the
  crop factor too. 50 mm f/1.8 on APS-C frames like 75 mm with depth of field
  like f/2.7 — for depth of field only, **not** for exposure. Phones quote
  full-frame equivalents for the same reason: a "24 mm" phone camera is a
  ~4–6 mm lens on a tiny sensor, which is why phone depth of field is deep
  and portrait blur is computational.

## Depth of field, circle of confusion, hyperfocal distance

Depth of field is not a wall between sharp and unsharp; blur grows gradually
away from the focus plane. It is defined by a maximum acceptable blur disk,
the **circle of confusion (c)** — conventionally ≈0.03 mm full frame,
≈0.02 mm APS-C, tied to print size and viewing distance, not physics.

Approximation (subject well inside hyperfocal distance):

```
DoF ≈ 2 · N · c · s² / f²        (s = subject distance, f = focal length)
```

Worked examples, full frame, c = 0.03 mm:

- 50 mm, f/1.8, subject at 2 m → DoF ≈ 17 cm. One eye sharp, ears soft.
- 50 mm, f/8, subject at 2 m → DoF ≈ 77 cm.
- Doubling subject distance roughly **quadruples** DoF (s² term) — distance
  beats aperture. Moving back and cropping often beats stopping down.
- At ordinary distances the sharp zone splits roughly ⅓ in front of the focus
  plane, ⅔ behind; near macro it approaches 50/50.

**Hyperfocal distance** `H = f² / (N · c) + f`: focus at H and everything
from H/2 to infinity is acceptably sharp — maximum depth for that aperture.

- 24 mm at f/8, full frame: H ≈ 2.4 m → sharp from ≈1.2 m to infinity.
- 50 mm at f/8, full frame: H ≈ 10.4 m → sharp from ≈5.2 m to infinity.
- Focusing at infinity wastes the near half of the depth you paid for.

## Diffraction: smaller aperture is not always sharper

Light spreads through a small opening. The smallest possible blur spot (Airy
disk diameter) is ≈ `2.44 · λ · N`; at λ = 0.55 µm that is ≈10.7 µm at f/8,
14.8 µm at f/11, 21.5 µm at f/16. A 24 MP full-frame pixel is ≈5.9 µm wide,
a 45 MP pixel ≈4.35 µm — so diffraction softening is already measurable past
about f/8–f/11 on high-resolution bodies and obvious at f/16–f/22. Most
lenses are sharpest 2–3 stops down from wide open (often f/5.6–f/8). Use
f/11 for landscape depth; treat f/22 as a last resort, and prefer focus
stacking when front-to-back sharpness truly matters.

## RAW, bit depth, dynamic range

- JPEG is 8-bit: 256 levels per channel, white balance and tone curve baked
  in. RAW is typically 12–14 bit: 4,096–16,384 levels, white balance set
  after capture, far more highlight/shadow recovery. Brightening a dark
  gradient 14× after capture bands in 8-bit and stays smooth in 14-bit.
- Dynamic range is widest at base ISO and falls as gain rises; exposing to
  protect highlights and lifting shadows in RAW beats underexposing
  highlights you can never recover — clipped channels have no data at any
  bit depth.
- Rolling shutter reads the sensor line by line: fast pans skew verticals,
  propellers bend, flickering lights band. Global shutter exposes all at
  once. In AI generation, "rolling-shutter skew" is a realism cue only when
  the reference format would actually have it.

## Translating optics into AI-generation prompts

Prompt tokens work when they describe a physically consistent setup:

- State equivalent focal length + distance together: "85 mm full-frame
  equivalent, camera 2 m from subject" beats "portrait lens, close-up".
- Aperture must match the claimed blur: f/1.8 at 2 m ≈ 17 cm depth — ears
  and background soft. "f/8, everything sharp" with melted background is a
  contradiction the model resolves randomly.
- Motion blur must match shutter: 24 fps at 180° = visible hand smear;
  "1/1000 s frozen action" and "cinematic motion blur" cannot both be true.
- Compression look = long distance + long lens, written as both:
  "shot from 30 m with a 200 mm lens, background large behind subject".
- Daylight shallow-focus video implies ND: "ND64, 1/50 s, f/2.8" is a
  coherent professional setup; without it, models drift to choppy auto-
  exposure rendering.
- Phone look = deep focus, wide equivalent (≈24 mm), computational blur
  edges. Cinema look = shallower focus, longer equivalents, 180° blur.

## Common mistakes

1. Crediting the lens for perspective; standing in the wrong place.
2. Stopping to f/22 for sharpness and losing it to diffraction.
3. Focusing at infinity for landscapes instead of the hyperfocal distance.
4. Raising ISO before deciding aperture/shutter side effects.
5. Shooting daylight video on auto shutter; motion turns staccato.
6. Comparing lenses across formats without crop-factor equivalence.
7. Expecting phone portrait mode to behave like f/1.8 optics at edges,
   glasses and hair — it is a depth-map guess.
8. Writing physically impossible prompt setups (see above).

## Implementation checklist (stills assignment, Stage 2 exit test)

1. Same subject at 24/50/85 mm equivalents, matched framing by moving:
   verify perspective changes with distance, not lens.
2. Aperture series f/1.8 → f/16 at fixed distance: measure DoF against the
   formula; find where diffraction softens the frame.
3. Hyperfocal landscape at 24 mm f/8 focused at 2.4 m: check 1.2 m foreground.
4. Daylight video clip at 24 fps: auto shutter vs locked 1/50 + ND.
Score /100 with defects listed before claiming this module tested.

## References

- Cambridge in Colour, *Understanding Depth of Field* —
  https://cdn.cambridgeincolour.com/tutorials/depth-of-field.htm
- University of Toronto CSC420, *Digital Photography: optics, exposure,
  sensors* — https://www.cs.toronto.edu/~lindell/teaching/420/slides/tutorial5.pdf
- Computational Photography book, *Depth of field / circle of confusion* —
  https://comp-photo-book.pages.dev/02-fundamentals-05-depth-of-field
- Fujifilm X India, *Shutter Speed vs Shutter Angle* —
  https://fujifilmxindia.com/blogs/news/the-secret-behind-cinematic-motion-shutter-speed-vs-shutter-angle
- Nikon School, *Your essential guide to exposure* —
  https://dev.nikonschool.co.uk/hints-and-tips/your-essential-guide-to-exposure
- Focal length / crop-factor equivalence tables cross-checked across
  https://www.ccworld.it/en/2026/12/focal-length-angle-of-view-crop-factor/
  and https://cv.cm/en/learn/photography/focal-length/

Confidence: knows = documented above with formulas and worked numbers;
can execute = prompt/shot-plan specification and setting prediction;
actually tested = **no** — pending the scored stills assignment.
