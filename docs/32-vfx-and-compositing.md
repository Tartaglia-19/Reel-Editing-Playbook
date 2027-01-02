# 32 — VFX and Compositing
**Scope:** plates, keying, roto, tracking, clean plates, matte painting, CG integration, simulations, QC. Parallax in [08-3d-parallax.md](08-3d-parallax.md), free tools in [26-free-local-production-tools.md](26-free-local-production-tools.md), motion graphics in [33-motion-graphics-and-animation.md](33-motion-graphics-and-animation.md), optics in [47-optics-and-digital-imaging.md](47-optics-and-digital-imaging.md), 3D/spatial in [48-3d-and-spatial-filmmaking.md](48-3d-and-spatial-filmmaking.md). Colour science: [39-colour-science.md](39-colour-science.md).
**Evidence labels:** `[V]` verified primary/manual/spec · `[R]` reported practitioner/secondary · `[I]` inference for a solo creator · `[H]` hype or unverified tool claim, treat with caution.
**Confidence:** Knows — principles, numbers, order of operations below. Can execute — FFmpeg key/despill/alpha recipes (§14, syntax tested locally on a synthetic plate), rembg/depth cutouts, simple 2D/planar tracking. Tested — synthetic FFmpeg key only in this run; professional keying, matchmove, CG integration and simulation are **not** tested here, only documented.

> One mental model: a composite is believable when every element agrees on geometry (where), light (direction, colour, ratio), lens (focus, blur, distortion), atmosphere (depth haze) and texture (grain/noise) — and the alpha edge tells the truth about coverage. Fix in that order; a shared grade and regrain come last, never first. [R]

## 1. Pipeline and shot preparation
**Principle:** VFX quality is mostly decided before post. Every missing on-set datum becomes guesswork that costs hours per shot. [R]
**Order:** breakdown/previz → shoot with data capture → ingest/conform → colour management → matchmove + roto/prep in parallel → layout → CG/FX/matte painting → compositing → review → DI/grade → delivery. [R]
**Inside one comp:** read plate scene-linear float → undistort only if CG/tracking needs it (redistort at the end) → degrain a *working copy* for key/track only → prep/paint clean plate → mattes (garbage, key/roto, core+edge, holdout) → background back-to-front (sky, far, mid, plate, CG, FX, foreground occluders) → rebuild CG beauty from AOVs → integrate each element (§10) → merge back-to-front → shared grade → regrain last → output transform only for delivery. [R]
### On-set data checklist (per VFX setup, not per day)
| Capture | Why | Minimum useful spec |
|---|---|---|
| Camera/lens report | Rebuild camera in 3D | Body, sensor mode, resolution, fps, shutter angle, ISO, WB, filtration, lens, focal length, focus distance, aperture, camera height/tilt [R] |
| Clean plate | Removal, paint, shadows | Same framing/lens/focus/exposure/light/move, empty set, roll 5–10 s [R] |
| Colour chart + grey card | WB/exposure match | In shot lighting, same pipeline as plate, not clipped [R] |
| Chrome + 18% grey balls | Specular + diffuse light reference | At subject/CG position, every lighting setup [R] |
| HDRI panorama | Image-based lighting | At CG position, bracketed 5–9 exposures 2–3 stops apart (e.g. −6…+6 EV), level, orientation noted [R] |
| Lens grid | Distortion model | Grid fills frame, even light, sharp, each focal length used [R] |
| Measurements/survey | True scale, ground plane | Tape/laser/total station/LiDAR; label endpoints + units, photograph context [R] |
| Tracking markers + witness cams | Matchmove robustness | Non-repeating marker pattern; extra locked angles for occlusion cases [R] |
| Reference pass | See real light on a stand-in | Object of similar size/material where CG will sit [R] |

**Steps (solo version) [I]:** 1) Before the take, note focal length, shutter, fps in the clip name or a notes file. 2) After the hero take, do not move the camera: roll 5–10 s empty (clean plate). 3) Hold a grey/white card and a known-size object (ruler, phone, coin) in frame for 3 s. 4) Photograph the set from the subject position for lighting reference. 5) Shoot one slow pan of the whole space for textures/geometry.
**Mistakes:** clean plate after light changed; markers that repeat in a grid (solver ambiguity); HDRI from camera position instead of subject position; numbers without labels/units — unusable weeks later. [R]
**Advanced:** LiDAR/photogrammetry scan while the set stands; total-station survey tying markers, camera and set into one coordinate system; witness cameras for performance capture. Cost of capture is minutes; cost of absence is reshoot or faked perspective. [R]
## 2. Alpha, premultiplication, merge operations
**Terminology:** *alpha* = coverage, 0 transparent to 1 opaque. *Premultiplied* RGB is already multiplied by alpha (most 3D renders, EXR by convention [V]); *straight/unpremultiplied* RGB stores true colour (PNG, stock elements). *Matte* = the alpha image itself; *holdout* = matte confirming definite foreground; *garbage matte* = rough shape removing stands/edges.
**Maths [V]:** premultiplied Over: `comp = fg + (1 − α)·bg`. Straight Over: `comp = α·fg + (1 − α)·bg`. Mixing the two conventions gives a dark fringe (premult treated as straight, colour multiplied twice) or a bright halo (straight treated as premult).
**Rule [R]:** unpremultiply → colour-correct/despill → premultiply → Over. For blur/transform/filtering, filter premultiplied RGB+alpha together so colour does not bleed from transparent pixels. Guard division near α=0 (clamp denominator, e.g. `max(α, 0.001)`), or near-transparent pixels explode into fireflies. [I]

| Merge op | Use | Note |
|---|---|---|
| Over | Solid elements | The default; needs correct premult state |
| Plus/Add | Fire, glow, sparks, light | Black adds nothing; elements shot/rendered on black need no key [R] |
| Multiply | Shadows, AO, dirt, vignette | White = no change |
| Screen | Soft light leaks | `1−(1−a)(1−b)`; gentler than Plus, never clips as hard |
| Stencil | Cut by another alpha | Result alpha = a·(1−b) style holdouts |
| Difference | QC/alignment | Identical frames → black; any structure = misalignment/flicker |

**Worked example:** edge pixel α=0.4, true fg colour (0.8, 0.2, 0.2) linear. Premultiplied storage = (0.32, 0.08, 0.08). Over bg (0.1, 0.3, 0.6): comp = (0.32,0.08,0.08) + 0.6·(0.1,0.3,0.6) = (0.38, 0.26, 0.44). If you wrongly treat (0.32,0.08,0.08) as straight and multiply by α again: (0.128,0.032,0.032)+0.6·bg = (0.188,0.212,0.392) — visibly darker, the classic dark fringe. [I, arithmetic]
**Mistakes:** colour-correcting premultiplied RGB (shifts hue at edges); blurring straight RGBA (transparent-black bleeds in); saving alpha elements as JPEG/MP4 (no alpha — see §14).
## 3. Linear float workflow, ACES/OCIO, OpenEXR
**Principle [V/R]:** light adds linearly, so composite, blur, glow, defocus and exposure maths are only correct in scene-linear float. Work scene-referred (values may exceed 1.0 — a window can be 8.0), convert to display only at delivery. +1 stop = ×2.
**Bit depth:** 8-bit bands and keys poorly; 10-bit minimum for key plates, 4:2:2 minimum chroma (4:4:4/RAW best; 8-bit 4:2:0 stair-steps hair); 16-bit half-float EXR is the standard beauty; 32-bit float for data passes. [R] Half float gives ~30 stops of range without precision loss and 1024 steps per stop [V, OpenEXR technical introduction].
**Colour management [V/R]:** ACEScg (AP1 primaries, linear) = CG/comp working space; ACES2065-1 (AP0, linear) = archive/exchange, not for working; ACEScct = log grading space. OCIO is the software/config that performs conversions — one config per project, same config in every app, or colours drift between tools. ACES 2.0 (2025) keeps the same colour spaces; existing EXRs do not change. [R]
**Texture rule [R]:** colour textures (albedo, HDRI) decode from their encoded space to linear; data textures (roughness, normal, depth, masks, IDs) are **never** colour-transformed. Getting this backwards is the most common "CG looks wrong and I don't know why".
**Steps:** 1) Set project OCIO config before importing anything. 2) Tag each input with its true source space (camera log, sRGB, ACEScg). 3) Comp in ACEScg/linear. 4) View through the output transform; never bake it into elements. 5) Export delivery transform last; archive scene-linear EXR.
**Mistakes:** keying/grading display-referred sRGB (spill maths and blur break); double output transform (washed or crushed image); treating a PNG logo as linear (too bright/saturated — it is sRGB-encoded). [R]
## 4. Keying (chroma key)
**Principle:** a keyer estimates, per pixel, how much is foreground vs screen. Colour-difference keying (Keylight/ChromaKeyer family) compares the screen channel against the other two. [V, Foundry docs]
**Shooting decides quality [R]:** subject 2–3 m from screen (doubling distance quarters spill by inverse-square); screen lit even within ~0.5 stop; green around 40–60% IRE; screen ~0.5–1 stop below subject key light; no wrinkles/shadows on screen; avoid green/blue wardrobe and reflective props. Green for digital (Bayer sensors sample green most, skin contains little green); blue when wardrobe/props are green or for blonde hair detail. [R]
### Step order with numbers
1. **Degrain a key branch** if noise is eating the matte (key from clean copy, apply alpha to original). [R]
2. **Garbage matte** removes stands, screen edges, floor joins — keyer never sees them. In Keylight terms: Outside Mask; Inside Mask = holdout confirming solid foreground. [V]
3. **Pick screen colour** from a clean screen area (average a patch, not one noisy pixel). This sets the initial matte and despill. [V]
4. **Screen Gain** default 1.0; raise to key more, lower to keep edge detail. Too high erodes foreground and tints edges magenta (green screen). [V] Note: measured Keylight behaviour squares the gain internally [R, reverse-engineered — not in Foundry docs, flag as reported].
5. **Screen Balance** ~0.5 for green, ~0.95 for blue [V]; if the key misbehaves try 0.05 / 0.5 / 0.95 and keep the best. [V]
6. **Edge matte:** gentle settings preserving hair, glasses, motion blur, transparency. **Core matte:** aggressive, eroded 2–4 px at HD, interior fully solid. Combine with max/plus. Feather ~0.5–1.5 px at HD, scaled by resolution. [R]
7. **Clip Black/White** only to clean residual noise; pushing them destroys fine edge detail first. [R]
8. **Despill** (§5), then **edge treatment**: erode 0.5–2 px only if a fringe survives, edge-blur to match plate focus, light wrap, regrain. [R]
9. **QC** over black, white, checker and the real new background at 100–200%, plus Status/matte view: white solid, black transparent, grey only at true edges. Speckle in screen area or holes in subject = not done. [V/R]

**Worked example (colour-difference alpha) [R]:** green screen, pixel (R,G,B) = (0.30, 0.75, 0.35) linear, screen reference saturation excess `G − max(R,B)` for pure screen ≈ 0.60. Pixel excess = 0.75 − 0.35 = 0.40. α ≈ 1 − 0.40/0.60 = 0.33 — a semi-transparent edge pixel (hair/blur), correctly partial, not a defect. Forcing it to 0 or 1 with clip controls is what makes hair look cut with scissors.
**Other key types:** *IBK-style* keyers build a synthetic clean screen from the plate — strong on uneven screens [R]. *Luma key:* α from brightness (Rec.709 weights 0.2126/0.7152/0.0722); best for fire/smoke/glow on black; saturated red has low luma, so use a max(R,G,B) keyer there. [R] *Difference key:* α from difference against a clean plate; needs locked camera and identical light. [R]
**Mistakes:** one key doing core+edge (either holes or chewed hair); keying before garbage matte; judging the key only over the final background (hides fringe that a brighter bg reveals); over-eroding to hide spill instead of despilling.
**Advanced:** multi-keyer splits by screen region (different screen colour per zone); keying in log/linear variants per element; combining key + roto for problem areas (glasses, reflective jewellery) instead of forcing one tool. [R]
## 5. Despill, edge treatment, light wrap, grain matching
**Terminology:** *transparency green* = edge pixel partly screen (fixed by correct alpha); *spill green* = screen light bounced onto opaque skin/clothes (only despill fixes it). Confusing the two leads to eroding solid foreground. [R]
**Despill maths [R]:** limit green to the average of red/blue: `g' = min(g, (r+b)/2)`. Strongest variant `min(r,b)` ruins skin/blonde hair; weakest `max(r,b)` leaves spill. Add luminance recovery (add back the removed amount as neutral light) or edges go dull/grey. Keylight: Despill Bias picked from skin tones; Alpha Bias picked from foreground areas wrongly going transparent. [V]
**Worked example:** skin pixel with spill (0.55, 0.62, 0.38). Average limit = (0.55+0.38)/2 = 0.465 → g' = 0.465. Removed 0.155 of green; luminance recovery adds ~0.05 back to all channels → (0.60, 0.515, 0.43): neutral-warm skin instead of green-grey. [I, arithmetic on the stated formula]
**Edge treatment order [R]:** 1) correct alpha (core+edge). 2) Despill. 3) Edge colour replacement/extend: pull clean interior colour into the outermost 1–3 px so no screen tint remains. 4) Match edge softness to plate focus — a sharp matte on a soft-focus plate screams cut-out; blur matte 0.5–2 px as needed. 5) Light wrap: add a few px of background light just inside the silhouette, start ~10–15% mix, stronger against bright backgrounds. 6) Regrain over everything last.
**Grain matching [R]:** degrain plate for comp work, then add back matched grain over the *whole* composite (plate + elements together) so noise is continuous across edges. Match grain size (px), intensity per channel, and luminance-dependence (grain stronger in shadows on many sensors/film). A clean CG element on a grainy plate, or grain only on the element, both read as fake. Test: difference view / flicker between comp and plate in untouched areas should show only grain, no structure.
**Mistakes:** light wrap before despill (wraps green in); uniform Gaussian blur as "defocus" (real bokeh has disc/hexagon shape and bright-edge behaviour — see [47-optics-and-digital-imaging.md](47-optics-and-digital-imaging.md)); adding grain before final grade (grade then stretches it unevenly). [R]
## 6. Rotoscoping and AI matting
**Principle [R]:** roto is animated shape decomposition, not tracing. Split anatomically (head, torso, upper arm, forearm, hand, thigh, shin); never one giant spline — it cannot bend correctly. Keyframe extremes first, then breakdowns; slow head every 8–12 frames, fast arm every 2 frames. Planar track-assist can cut manual work 60–80% on stable footage. [R]
**Feather is information [R]:** per-point feather — jaw 0.5–1 px HD, hair 3–5 px, fast-moving limb 5–20 px matching its motion blur. Roto the *outer* boundary of motion blur and set feather ≈ blur width; rotoing the sharp core makes blur look amputated. QC at full speed for boiling (edge crawling frame-to-frame) and at 200% for shape accuracy.
**Time reality [R]:** complex 10 s at 24 fps can be 32–60 artist-hours manually. AI roto is a base matte needing cleanup and temporal check, not a finished matte.
### AI matting/depth tools and licences — check before any commercial use
| Tool | What it does | Licence (as reported at research date) |
|---|---|---|
| rembg (wrapper) | Still-image cutouts, model selectable | MIT code; **each model has its own terms** [R] |
| BRIA RMBG-2.0 (`bria-rmbg`, rembg default in recent versions) | Still cutouts | CC BY-NC 4.0 weights — commercial use needs a BRIA agreement [R] |
| BiRefNet | Still matting, fine hair | MIT code/weights; some matting weights trained on research-only datasets — flagged non-commercial by some distributors [R, conflicting reports — verify] |
| Robust Video Matting (RVM) | Human video matting, temporal memory, no trimap | GPL-3.0 code [V, repo]; training-data terms separate [R] |
| MatAnyone / MatAnyone2 | Human video matting from first-frame mask | NTU S-Lab License 1.0 — non-commercial; contact authors for commercial [R] |
| SAM 2 | Promptable segmentation (mask, not true alpha) | Apache-2.0 [R] |
| MODNet | Portrait matting | Apache-2.0 [R] |

**Rules [I]:** code licence ≠ weights licence ≠ training-data licence; the strictest applies. A segmentation mask (hard 0/1) is not a matte — hair/blur/transparency need true alpha. Frame-by-frame still models on video flicker; prefer temporal models (RVM/MatAnyone class) or stabilise alpha temporally and QC for boiling. Depth maps (monocular) give relative depth for parallax/defocus tricks ([08-3d-parallax.md](08-3d-parallax.md)), not metric geometry or alpha.
**Mistakes:** shipping client work on a non-commercial model because "the tool was free"; trusting AI alpha on glass/transparent objects (models classify binary foreground); no temporal QC.
## 7. Tracking and matchmove
**Principle:** use the simplest solver that survives the shot. Every step up adds failure modes. [R]

| Type | Solves | Use | Fails when |
|---|---|---|---|
| 1-point | Position | Small element follows a feature | Rotation/scale change visible |
| 2-point | + rotation, scale | Signs, small inserts | Perspective change |
| 4-point corner pin | Perspective of a plane | Screens, posters, windows | Surface not planar |
| Planar (homography) | Plane pose from texture region | Walls/screens; robust to partial occlusion | Curved/deforming surface |
| 3D camera track (matchmove) | Camera path + scene points | CG insertion, parallax | No parallax (pure pan/tilt), moving scene |
| Object track | Rigid object pose | Props, vehicles, heads | Non-rigid deformation |

**3D solve procedure [V/R]:** 1) Enter real focal length + sensor width first; solver refinement fails if the start is far off. 2) Undistort / model lens (K1/K2). 3) Track 100–500 feature points spread across frame *and depth*; mask independent movers (people, cars, water, reflections, leaves). 4) Need ≥8 tracks common to both solve keyframes and noticeable parallax between them (Blender manual minimum). [V] 5) Bundle adjustment; orient ground plane and scale from survey/known size. 6) Validate with a test cube/grid + contact shadow scrubbed through the shot — never trust the number alone.
**Error thresholds [V/R]:** reprojection error <0.3 px = accurate (Blender manual); 0.3–3.0 px = usable solve per manual, but for close-contact CG aim <1 px [R]; >3 px = bad tracks or wrong focal/distortion. [V] A low error with few/clustered tracks can still be a wrong camera — self-consistency is not correctness. [R]
**Hard limits [R]:** pure pan/tilt (tripod rotation) has no parallax — depth is unrecoverable, use a tripod/rotation solve. Locked-off shot needs no solve at all. Zoom during shot breaks single-focal solvers. Rolling shutter and heavy motion blur bias tracks; electronic stabilisation warps geometry frame-to-frame and can make a solve impossible — shoot VFX plates with stabilisation off where possible. [I]
**Mistakes:** auto-tracks on moving objects left in the solve; tracks only in one depth plane; refining focal length to an absurd value to absorb bad tracks; no test-object validation.
**Advanced:** survey-constrained solves, witness-camera assisted tracking, object+camera joint solves, lens distortion solved jointly with camera. See [48-3d-and-spatial-filmmaking.md](48-3d-and-spatial-filmmaking.md) for calibration maths.
## 8. Clean plates and paint/prep
**Methods, cheapest first [R]:**
1. **Shot clean plate** (§1) — tracked/aligned to the hero take.
2. **Frame-hold + track:** one clean frame warped by planar/3D track; fails when light or reflections change over time.
3. **Temporal stitching:** background revealed at different times as occluders move; combine best regions per area (median across frames works for static camera + moving people). [I]
4. **Clone/paint:** manual reconstruction; match perspective lines, light direction, texture scale.
5. **Projection:** paint onto cards/simple geometry, reproject through tracked camera — survives camera moves that break 2D paint.
**Patch must match [R]:** perspective, light change over the shot, grain, blur/focus plane, and any flicker (screens, practicals). A patch that is perfect on frame 1 and static while the plate breathes will be spotted.
**Steps:** align/track patch → colour/level match (blacks first) → blur match → grain match → QC flicker at speed, then frame-by-frame around patch boundary. [R]
**Mistakes:** painting on the hero frame only; ignoring reflections/shadows the removed object cast; patch sharper than plate (denoised paint on grainy plate).
## 9. Set extension and matte painting
**Principle [R]:** extend only what the camera move forces you to. Locked/slow camera = 2D painting; moderate move = 2.5D layered projection; wide move or actor interaction = full 3D.
**Spec [R]:** paint/photo-bash at 150–200% of final resolution (headroom for reframing and filtering); separate depth layers (sky, far, mid, near) with correct overlap; hide seams on architecture lines, darkness, defocus or foreground occlusion; add moving elements (clouds, birds, traffic, haze drift) and atmosphere by depth — nearer layers darker/more contrast, farther layers hazier/lighter; match black level and grain to plate; regrain final.
**Worked sizing [I]:** 1080×1920 reel, extension painting at 200% = 2160×3840 canvas; a 10% slow push-in then still samples ≥1:1. Painting at exactly delivery size and pushing in 10% upscales 1.1× — soft exactly where the eye rests.
**Steps:** lock camera/track → block perspective from plate vanishing points → rough layers + atmosphere → detail pass → integration pass (blacks, haze, defocus, grain) → QC at delivery size and speed. [R]
**Mistakes:** photo-bash sources with mismatched light direction/shadow softness; painting detail into areas that should be defocused; no parallax separation, so the extension slides as one flat card.
**Advanced:** projection onto LiDAR/photogrammetry geometry; day-for-night and season changes via painting + grade; crowd tiling (same extras repeated in zones, varied timing/flip/wardrobe colour, separated by roto). [R]
## 10. CG integration checklist (in order)
Do not skip ahead: later items cannot rescue earlier failures. [R]
1. **Track/position/scale/contact:** object sits on the ground plane, correct size vs survey, contact shadow present. Floating or sliding = stop here.
2. **Lighting match:** direction, softness (shadow edge), colour, key/fill ratio. Evidence hierarchy: HDRI > chrome/grey balls > plate analysis. Validate by rendering CG grey+chrome spheres at the subject position and comparing with on-set balls. [R]
3. **Black level:** lift CG blacks to plate black level — single biggest anti-cutout fix; pure-black CG on a lifted plate reads as a sticker. [R]
4. **Highlight roll-off + white balance + shadow colour:** match how the plate clips and what colour its shadows are (rarely neutral).
5. **Cast shadows, reflections, bounce:** CG must affect and be affected by the set; missing contact shadow is spotted before missing detail.
6. **Atmosphere by depth:** haze/fog density matched to distance; far CG without haze looks pasted.
7. **Light wrap** where CG meets bright background (§5).
8. **Defocus:** match focus plane and bokeh character (lens blur, not Gaussian); use depth pass for graded blur.
9. **Motion blur:** match shutter — 180° shutter = 1/48 s at 24 fps, 1/60 at 30 fps; blur direction/length per element speed.
10. **Lens flaws:** distortion, chromatic aberration, vignette, flare/ghosting matched to plate (see [47-optics-and-digital-imaging.md](47-optics-and-digital-imaging.md)).
11. **Grain last** over the whole comp (§5).
12. **Interaction/occlusion:** foreground elements passing in front, hands touching, dust kicked up — sells more than surface detail. [R]
**Mistakes:** grading CG to "look nice" before matching plate blacks; sharpening CG on a soft plate; perfect render, no shadow.
## 11. Render passes (AOVs) and deep compositing
**Principle [R]:** render once, adjust in comp. Beauty ≈ diffuse + glossy/specular + transmission + SSS + emission + volume (Cycles: multiply colour pass by light pass first; Arnold/V-Ray style: add light passes). **Rebuild must match the original beauty before any grading** — if it does not, a pass is missing or double-counted.
**Useful passes [R]:** light groups (rebalance one light without re-render), Z-depth, normals, world position, motion vectors, UV/STMap, albedo (relight/recolour), AO/shadow (multiply), Cryptomatte.
**Cryptomatte [V]:** per-pixel ranked list of (ID, coverage) pairs — default 6 levels across 3 RGBA EXR layers; IDs are MurmurHash3 hashes of object/material names with a JSON manifest. Gives anti-aliased mattes for any object/material chosen in comp, unlike flat ID passes whose edges alias. Heavily layered transparency beyond 6 levels loses accuracy.
**Data-pass rules [R]:** never tone-map/colour-transform data; beauty 16-bit half EXR, data 32-bit float; consistent naming across frames; depth/motion conventions (units, direction, shutter timing) documented with the render or they will be misused.
**Deep compositing [R]:** deep EXR stores multiple samples per pixel (colour/alpha/depth), so volumetrics, hair and semi-transparent layers interleave correctly with CG/plates without holdout mattes. Cost: large files, slower comp; use for smoke/fog/hair-heavy shots, not everything. [H — file-size/speed figures vary wildly by renderer; measure on your own shot.]
**Mistakes:** grading from an incomplete rebuild; Cryptomatte extracted after a transform/resize that corrupts ID values (IDs must stay bit-exact — no filtering, no colour management); motion vectors applied with wrong shutter phase (blur offset from object).
## 12. Simulations overview
**Principle [R]:** physics solvers, not keyframes. Real-world scale in metres (a 10 cm object simulated as 10 m falls in slow motion), simple collision proxies, low-res preview → high-res final, substeps for fast colliders, preroll so the sim is settled at frame 1, cache to disk, wedge variants instead of marrying one solve.
| Solver family | For | Key control |
|---|---|---|
| Particles (POP) | Sparks, dust, debris, rain | Emission rate, lifespan, forces |
| Pyro (voxel gas) | Smoke, fire, explosions | Voxel size, dissipation, buoyancy, disturbance |
| FLIP | Liquid | Particle separation, viscosity, surface tension |
| Vellum/XPBD | Cloth, hair, soft bodies | Stiffness, damping, collision thickness |
| RBD | Destruction, rigid debris | Fracture, glue strength, substeps |
| MPM | Sand, snow, mud | Particle density, friction |

**Cost law [V/R]:** halving voxel size multiplies voxel count by 2³ = 8× (memory and time follow). Example: 10 m domain at voxel 0.1 = 1M voxels; 0.05 = 8M; 0.025 = 64M. [R, arithmetic] SideFX guidance: voxel size relative to sim scale (0.1 suits a unit-sized explosion base; scale up for a 100-unit base); test at large voxel size first, e.g. pyro source separation 0.1 for tests → 0.035 for final detail. [V, SideFX docs] FLIP particle separation 0.005 → 0.001 is 125× particles. [R] Plan disk: hero FLIP caches can reach tens of GB per 100 frames [R — order of magnitude only, depends on attributes kept].
**Comp needs from FX [R]:** beauty, alpha, depth, velocity (motion blur in comp), emission (fire glow), holdouts; render FX with the same camera, shutter and colour pipeline as CG.
**Mistakes:** simulating at wrong scale; final-res first (no cheap iteration); no preroll (explosion of particles on frame 1); caching every attribute "just in case" until disk dies.
**Advanced:** sparse solvers (compute only near active fields), guided/upres sims (low-res behaviour, high-res detail), combining solvers (RBD debris → pyro dust → particle sparks). Free route: Blender (Mantaflow smoke/fire, cloth, rigid body) — see [26-free-local-production-tools.md](26-free-local-production-tools.md). [I]
## 13. Invisible VFX
Most professional VFX must never be noticed [R]: wire/rig/crew removal, beauty work that keeps skin texture (remove blemish, keep pores — plastic skin is the tell), set extension, period cleanup (remove modern signs/vehicles), crowd tiling, split-screen twins (locked camera or motion-control repeat; matched eyelines and a soft, well-placed seam), screen inserts (add reflections, finger occlusion, screen brightness spill on face), day-for-night (sky replacement, contrast/colour shift, practicals on), stabilisation/retime (watch edge crop and motion-blur mismatch).
**Same toolkit:** clean plate + track + roto + paint + grade + grain/blur match + frame-by-frame QC for flicker/boiling. The QC standard is higher than for spectacle VFX: the viewer must not know where to look. [R]
**Mistakes:** over-smoothing skin; screen insert brighter than the room; twin seam crossing a face or busy texture; stabilisation that removes intentional camera energy.
## 14. Executable recipes — FFmpeg and OpenCV
Honesty note: FFmpeg has no scene-linear/ACES pipeline and no core/edge keyer; these recipes are for reel-grade keys and alpha handling, not film finishing. [I] Syntax below was tested locally (FFmpeg 9.1, synthetic plate) for the chromakey+despill chain; OpenCV snippet follows the official tutorial API but was **not executed** in this run (OpenCV not installed in the test environment) — flagged accordingly.
### 14.1 Green-screen key + despill + composite (tested syntax)
```bash
ffmpeg -i bg.mp4 -i fg-greenscreen.mp4 -filter_complex \
 "[1:v]format=yuva420p,chromakey=color=0x00b140:similarity=0.10:blend=0.05,format=gbrap,despill=type=green:mix=0.5:expand=0.1[fg];\
  [0:v][fg]overlay=shortest=1,format=yuv420p[out]" -map "[out]" -c:v libx264 -crf 18 out.mp4
```
- `chromakey` works in YUV chroma only (brightness ignored) [R]; `similarity` 0.00001–1 (default 0.01), `blend` 0–1 [V, filter help]. Start similarity 0.10, blend 0.05; raise similarity in ~0.02 steps until screen is gone, then stop — `similarity+blend` is the true reach, and grey/neutral clothing dies before skin because chroma distance is what counts. [R]
- Sample the actual screen colour from a flat patch; never assume `0x00ff00`. Always set `color` explicitly (default is black). [V/R]
- `despill` needs planar RGB+alpha (`format=gbrap` before it); `mix` 0–1 default 0.5, `expand` 0–1 default 0, `type=green|blue`. [V, filter help]
- Still-image background: add `-loop 1 -framerate 30` before that input or you get a one-frame video at 25 fps. [R]
### 14.2 Keep alpha for later compositing
```bash
# WebM VP9 with alpha (yuva420p); H.264/MP4 cannot store alpha
ffmpeg -i fg-greenscreen.mp4 -vf "format=yuva420p,chromakey=color=0x00b140:similarity=0.10:blend=0.05,format=gbrap,despill=type=green" \
 -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 2M fg-alpha.webm
# Or ProRes 4444 in MOV for editing apps
ffmpeg -i fg-greenscreen.mp4 -vf "format=yuva420p,chromakey=color=0x00b140:similarity=0.10:blend=0.05" \
 -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le fg-alpha.mov
```
### 14.3 Alpha QC and matte surgery
```bash
# Extract alpha as a greyscale video to inspect holes/speckle
ffmpeg -i fg-alpha.webm -vf alphaextract -c:v libx264 -crf 18 alpha-qc.mp4
# Apply an external matte video (e.g. AI roto) to a plate: alphamerge takes luma of 2nd input
ffmpeg -i plate.mp4 -i matte.mp4 -filter_complex "[0:v][1:v]alphamerge,format=yuva420p[out]" \
 -map "[out]" -c:v libvpx-vp9 -pix_fmt yuva420p cutout.webm
# Premultiply/unpremultiply exist as filters (planes, inplace options) [V, filter help]
ffmpeg -h filter=premultiply   # check exact options on your build before scripting
```
### 14.4 OpenCV point tracking (official API, not executed here)
```python
import cv2, numpy as np
cap = cv2.VideoCapture("plate.mp4")
ok, prev = cap.read(); prev_g = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)
pts = cv2.goodFeaturesToTrack(prev_g, maxCorners=200, qualityLevel=0.01, minDistance=7, blockSize=7)
lk = dict(winSize=(21, 21), maxLevel=3,
          criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
# per frame: nxt, st, err = cv2.calcOpticalFlowPyrLK(prev_g, gray, pts, None, **lk)
# forward-backward check: track back, keep points returning within 1.0 px; drop the rest.
```
Shi–Tomasi corners via `goodFeaturesToTrack`, pyramidal Lucas–Kanade via `calcOpticalFlowPyrLK` [V, OpenCV docs]. Robust practice: re-detect points every ~5 frames and forward–backward check, or lost points silently latch onto look-alikes. [V, OpenCV tutorial warning] From surviving point pairs, `cv2.estimateAffinePartial2D` (similarity) or `cv2.findHomography` (planar, RANSAC) gives a track for 2D/planar inserts. [R]
## 15. QC defect taxonomy
Check in this order: full speed at delivery size (story/boiling) → 100% (edges) → 200% (matte) → matte/status view → difference/flicker vs plate. [R]
| Defect | Symptom | Likely cause | Fix |
|---|---|---|---|
| Dark fringe | Black outline on element | Premult treated as straight (§2) | Correct alpha convention |
| Bright halo | Glowing edge | Straight treated as premult; over-eroded+blurred matte | Convention; gentler edge |
| Green/magenta edge | Screen-colour rim, or opposite tint | Spill left, or gain/despill too strong | Despill balance (§5); lower gain |
| Chattered/boiling edge | Edge crawls frame to frame | Noisy matte, per-frame AI alpha, over-clipped key | Denoise key branch; temporal stabilise; ease clip |
| Holes/print-through | Background shows inside subject | Core matte not solid; holdout missing | Core+edge split; inside mask |
| Chewed hair | Hair looks cut/sticky | Single aggressive key; clip white pushed | Edge matte; protect partial alpha |
| Sliding CG | Element drifts vs ground | Bad solve/tracks on movers | §7 cleanup; test cube |
| Floating CG | No contact, wrong scale | Ground plane/scale wrong; no contact shadow | Survey scale; AO/contact shadow |
| Sticker look | Element too clean/sharp/black | Black level, grain, defocus unmatched | §10 order: blacks → blur → grain |
| Flicker | Patch/element brightness pulses | Static patch on changing light; auto-exposure plate | Animated grade; lock exposure next shoot |
| Banding | Steps in gradients/sky | 8-bit working/export, heavy grade | Float workflow; dither/grain on export |
| Double edge/ghost | Two silhouettes | Motion blur mismatch; retime without blur | Match shutter blur (§10) |
| Seam line | Visible join in paint/twin | Hard matte edge, level mismatch | Feather on architecture/darkness; level match |
## 16. Assignment (pass criteria)
Shoot or source one 5-second plate with camera movement and one element to insert (keyed person, CG object, or clean-plate removal). Deliver: composite, alpha/matte view, and a one-page log.
**Pass:** 1) On-set data captured or its absence logged with the workaround used. 2) Matte QC over black/white/checker shows solid core, partial alpha only at true edges, no speckle. 3) If tracked: reprojection error reported and <1 px for contact CG, test-object scrub clean. 4) Integration checklist (§10) signed off item by item with numbers (black level, blur px, grain match). 5) No defect from §15 visible at delivery size at full speed; any remaining defect named honestly with cause. 6) Licences of every AI model/tool used recorded. Fail = claiming "done" while a §15 defect is visible, or hiding an untested step.
## References
- Foundry, Nuke Keylight reference + keying guides (screen gain/balance defaults, inside/outside masks, despill/alpha bias): https://learn.foundry.com/nuke/11.1/content/reference_guide/keyer_nodes/keylight.html and https://learn.foundry.com/nuke/16.0/content/comp_environment/keying_with_chromakeyer/picking_screencolor.html
- Geremia, *The Math of Keying* (measured keyer maths, incl. squared Keylight gain — reported, not vendor-documented): https://www.andreageremia.it/tutorial_math_keying.html ; *ACES in Nuke FAQ*: https://www.andreageremia.it/tutorial_aces_faq.html
- OpenEXR, *Technical Introduction* (half float, premultiplied convention): https://openexr.com/en/rb-3.1/TechnicalIntroduction.html
- Blender Manual, movie-clip tracking solve (≥8 common tracks, reprojection error bands): https://docs.blender.org/manual/en/2.80/movie_clip/tracking/clip/editing/solve.html
- Psyop, Cryptomatte specification v1.2.0 (6 levels, MurmurHash3 IDs, manifest): https://raw.githubusercontent.com/Psyop/Cryptomatte/master/specification/cryptomatte_specification.pdf
- SideFX Houdini docs, pyro workflow/packed RBD (voxel size vs scale, test/final separations): https://www.sidefx.com/docs/houdini/pyro/lookdev.html and https://www.sidefx.com/docs/houdini20.0/pyro/packedrbd.html
- OpenCV docs, optical flow tutorial (goodFeaturesToTrack + calcOpticalFlowPyrLK, re-detect/backward-check warning): https://docs.opencv.org/5.0/tutorials/others/optical_flow.html
- Robust Video Matting repo (GPL-3.0, temporal human matting): https://github.com/PeterL1n/RobustVideoMatting
- On-set data practice (checklists, HDRI bracketing, balls/charts/survey): https://www.mimicvfx.com/post/vfx-plate-photography-checklist-lens-hdri-reference and https://semenklenov.com/journal/cg-in-live-action/
- FFmpeg filter help on the local build (`ffmpeg -h filter=chromakey|despill|premultiply|alphamerge`) for option ranges/defaults; measured chromakey similarity/blend behaviour: http://dev.to/aivideogt/ffmpeg-chromakey-erased-my-grey-shirt-similarity-and-blend-measured-548f
## Confidence
- **Knows:** pipeline and comp order; alpha/premult maths; linear/ACES/EXR workflow; keying step order with vendor defaults; despill formula and edge/light-wrap/grain order; roto decomposition and feather logic; tracking types and error thresholds; clean-plate, matte-painting and CG-integration checklists; AOV/Cryptomatte structure; simulation cost law; QC taxonomy. Evidence-labelled per claim above.
- **Can execute:** FFmpeg chromakey+despill+overlay and alpha-preserving exports (§14.1–14.3, syntax tested on a synthetic plate, FFmpeg 9.1); alpha extraction/matte application; still-image AI cutouts and depth-based parallax (prior local work); simple 2D/planar tracking concepts.
- **Tested:** only the synthetic FFmpeg key chain in this run. **Not tested:** real green-screen plate keying quality, OpenCV tracking snippet (no OpenCV in test environment), Blender matchmove solve, CG integration against a real plate, any simulation, deep compositing. AI-model licence rows are as reported at research date and conflict in places (BiRefNet) — re-verify before commercial use. Treat untested items as documented knowledge, not proven skill, until the §16 assignment is passed.
