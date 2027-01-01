# VFX and Compositing

Stage 4 bulk study, 2027-01-01. Confidence: theory documented; execution partial (rembg cutout, depth maps, simple 3D tested locally), professional compositing untested.

## Pipeline order
Shot: breakdown/previz, on-set data (camera/lens, clean plate, chart, chrome/grey balls, HDRI, measurements), ingest/conform, colour management, matchmove + roto/prep in parallel, layout, CG/FX/matte painting, compositing, review, DI, delivery.
Inside one comp: read plate scene-linear float; undistort if CG/tracking needs it (redistort at end); degrain a working copy for key/track only; prep/paint clean plate; mattes (garbage, key/roto, core+edge, holdout); background back-to-front (sky, far, mid, plate, CG, FX, foreground occluders); rebuild CG beauty from AOVs; integrate each element (black/white levels, colour, light/shadow/contact, atmosphere, light wrap, defocus, motion blur, lens flaws); merge back-to-front; shared grade; regrain last; output transform only for delivery. Element flaws first, shared grade/grain last.

## Alpha and premultiplication
Alpha = coverage 0-1. Premultiplied RGB already multiplied by alpha (most 3D renders/EXR); straight RGB stores true colour (PNG/stock). Mixing them causes dark fringe or bright halo.
Rule: unpremultiply, colour correct/despill, premultiply, Over. For blur/transform, filter premultiplied RGB+alpha together. Guard division near alpha 0.
Merge ops: Over solid, Plus/Add light/fire/glow (black adds nothing, elements on black need no key), Multiply shadows/AO/dirt, Stencil cut by alpha, Difference QC.

## 32-bit linear workflow
Light adds linearly; composite/blur/glow/defocus/exposure are only correct in linear float. Work scene-referred (values can exceed 1), convert to display only at delivery. 8-bit bands and keys poorly; 10-bit minimum key plates; 16-bit half-float EXR standard beauty; 32-bit data passes. ACEScg working space, ACES2065-1 archive, OCIO one config per project. Colour textures decode sRGB to linear; data textures (roughness/normal/depth/masks) never colour-transform. Exposure: +1 stop = x2.

## Keying
Professional key = garbage matte + core matte + edge matte + holdout + despill + integration + QC over black/white/checker/new background at 100-200%.
Shooting decides quality: subject 2-3m from screen (doubling distance quarters spill), screen even within 0.5 stop, green roughly 40-60% IRE, screen 0.5-1 stop below subject key, record 10-bit 4:2:2 minimum (4:4:4/RAW best; 8-bit 4:2:0 stair-steps hair). Green for digital (Bayer, skin has little green); blue for green wardrobe.
Recipe: denoise key branch if needed; garbage matte removes stands/edges; edge matte gentle for hair/glasses/motion blur; core matte aggressive, eroded 2-4px, interior solid; combine max; feather 0.5-1.5px HD; despill; light wrap/defocus/grain.
Colour-difference alpha: green screen value approx 1 - (G - max(R,B)). Keylight defaults Screen Gain 1, Balance 0.5 green, 0.95 blue. IBK builds synthetic clean screen, strong on uneven screens.
Luma key: alpha from brightness (Rec.709 weights 0.2126/0.7152/0.0722); best fire/smoke/glow on black; saturated red has low luma, use max(R,G,B) keyer there.
Despill: limit green to average of red/blue, g' = min(g, (r+b)/2). Strongest min(r,b) ruins skin/blonde; weakest max(r,b) leaves spill. Add luminance recovery or edges go dull. Transparency green (edge pixel partly screen) is fixed by alpha; spill green (bounced light on opaque skin) only by despill.
Edge integration: match edge softness to plate focus; light wrap a few px of background light inside silhouette, start ~10-15% mix; replace fringe colour; grain over everything last.

## Rotoscoping
Decompose anatomically (head, torso, upper arm, forearm, hand, thigh, shin), never one giant spline. Keyframe extremes first; slow head every 8-12 frames, fast arm every 2. Planar track-assist cuts manual work 60-80% on stable footage. Per-point feather: jaw 0.5-1px HD, hair 3-5px, fast arm 5-20px matching blur. Roto outer boundary of motion blur, feather equals blur width. QC at speed for boiling. Time reality: complex 10s at 24fps can be 32-60 artist-hours; AI roto is a base matte needing cleanup and temporal check.

## Tracking and matchmove
Simplest solver that works: 1-point position, 2-point +rotation/scale, 4-point corner pin, planar homography (walls/screens, robust to occlusion, fails curved surfaces), 3D camera track (CG/parallax), object track.
3D solve: undistort/lens model, 100-500 feature points/frame across depth, mask independent movers, bundle adjustment, orient ground/scale from survey, validate with test cube/grid/contact shadow. Reprojection error under 0.3px excellent, 0.3-0.5 good, over 1.0 visible sliding. Pure pan/tilt has no parallax, depth unrecoverable. Locked-off needs no solve.

## Clean plates and matte painting
Clean plate: roll 5-10s empty set same framing/lens/light. Build by frame-hold+track, stitching background revealed across time, clone/paint, projection onto cards/geometry. Patch must match perspective, light change, grain, blur, focus.
Matte painting: paint/photo-bash at 150-200% final resolution, separate depth layers, 2.5D projection for parallax, hide seams on architecture/darkness/defocus/occlusion, add moving elements and atmosphere by depth, regrain final. Wide camera move or interaction needs full 3D.

## Simulations overview
Physics solvers, not keyframes: real-world scale in metres, simple collision proxies, low-res preview then high-res, substeps for fast colliders, preroll, cache to disk. Particles (sparks/dust), pyro voxel gas (smoke/fire), FLIP liquid, Vellum/XPBD cloth/hair, RBD destruction, MPM sand/snow. Halving voxel spacing costs up to 8x in 3D; plan disk (hero FLIP can be 15-40GB per 100 frames). Wedge variants, do not marry one solve. Comp needs beauty, alpha, depth, velocity, emission, holdouts.

## CG integration checklist
Track/position/scale/contact shadow first; lighting match direction/softness/colour/ratio (HDRI gold standard, then chrome/grey balls, then plate analysis); lift CG blacks to plate black level (biggest anti-cutout fix); match highlight roll-off; white balance and shadow colour; cast shadows/reflections/bounce; atmosphere by depth; light wrap; defocus matching focus plane (lens blur, not Gaussian); motion blur matching shutter (180 degree: 1/48 at 24fps, AE phase -90 centres); lens flaws (distortion, chromatic aberration, vignette, flare); plate-matched grain last; interaction/occlusion sells more than detail.

## Invisible VFX
Most pro VFX must never be noticed: wire/rig/crew removal, beauty work keeping skin texture, set extension, period cleanup, crowd tiling, split-screen twins, screen inserts with reflections, day-for-night, stabilisation/retime. Same toolkit: clean plate + track + roto + paint + grade + grain/blur match + frame-by-frame QC for flicker/boiling.

## Render passes / AOVs
Beauty approx diffuse + glossy + transmission + SSS + emission + volume (Cycles: multiply colour pass by light passes first; Arnold/V-Ray just add). Rebuild must match original beauty before grading. Light groups rebalance one light without re-render. Data passes never tone-mapped: Z-depth, normals, position, motion vectors, UV/STMap, Cryptomatte (correct AA edges, beats flat ID), AO/shadow multiply, albedo for relight/recolour. Beauty 16-bit half EXR, data 32-bit float, consistent naming.

Sources: Foundry Keylight docs; compositing theory and keying/despill maths (Geremia, Klenov); ACES/OCIO workflow; Houdini solver references; plate photography and integration checklists.
