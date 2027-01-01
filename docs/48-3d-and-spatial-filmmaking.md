# 3D & Spatial Filmmaking — Tracking, Photogrammetry, Splats, Virtual Production

**Date:** January 2027 · **Scope:** curriculum Part 12 (3D/spatial/emerging half). Parallax basics in [Guide 08](08-3d-parallax.md), VFX/compositing in [Guide 32](32-vfx-and-compositing.md).
**Evidence labels:** `[V]` verified primary/paper/manual · `[R]` reported secondary/benchmarks · `[I]` inference for a solo creator · `[H]` hype, treat with caution.
**Confidence:** Knows — principles and numbers below. Can execute — phone + FFmpeg + Blender CPU workflows marked ✅. Tested — no render/scan/tracking test in this run; assignments in [Guide 50](50-reference-analysis-evaluation-consolidation.md).

> One mental model: where is the camera, where is each surface point in 3D, and what colour/alpha does it contribute to this pixel? Geometry-first (photogrammetry, stereo, LiDAR, mesh, tracking), image-first/learned (monocular depth, NeRF, splatting, matting, world models), display-first (LED volumes, AR). Solo rule [I]: cheapest representation that survives the camera move you actually need — a 2.5D displacement for a 5-second push-in beats a failed full reconstruction.

---

## 1. Coordinates, units, handedness

| Tool/format | Up | Handed | Forward | Unit |
|---|---|---|---|---|
| Blender | +Z | Right | −Y | metres |
| glTF 2.0 | +Y | Right | +Z | metres |
| Unity | +Y | Left | +Z | metres |
| Unreal | +Z | Left | +X | centimetres |
| Godot 4 | +Y | Right | −Z | metres |

Blender→glTF `+Y Up` maps `(x,y,z) → (x,z,−y)`; Blender→Unreal also needs m→cm (×100) and a handedness flip. [R] Symptoms: model on its back (−90° X = up mismatch), 100× size (units), mirrored text (handedness). Steps ✅: model in metres Z-up; `Ctrl+A → All Transforms` before export (location 0, rotation 0, scale 1); glTF leave `+Y Up`, do not bake ×100 for Unreal (importer converts); FBX set Forward/Up explicitly — `global_scale=100` on top of FBX cm conversion stacks to 100×; test with a 1 m cube + asymmetric marker before any hero asset. Fixing axis/scale per-asset by hand instead of a saved preset guarantees project drift. Vision camera space (origin at optical centre, +Z out of lens, pixel origin top-left) is not Blender world space — transform explicitly.

## 2. Pinhole projection

```
x_n = Xc/Zc ,  y_n = Yc/Zc
u = fx·x_n + cx ,  v = fy·y_n + cy
m̃ ~ K [R|t] M̃ ,  K = [[fx,0,cx],[0,fy,cy],[0,0,1]]
```

`fx, fy` are focal length **in pixels** (physical f ÷ pixel pitch; 4 mm ÷ 2 µm = 2000 px). A "24 mm equivalent" phone lens gives field of view, not `fx` at your crop. [R] HFOV = `2·atan(W/(2·fx))`; K with fx=1400 on 1920×1080 → ~68.8°. Inverse ray: subtract `(cx,cy)`, divide by `(fx,fy)`; with depth Z, `X=(u−cx)Z/fx` — back-projection, the bridge from depth maps to point clouds. Extrinsics `Xc = R·Xw + t`; trap [V]: `t` is not camera position, centre `C = −Rᵀt`. Intrinsics fixed unless zoom/focus/crop changes; extrinsics change every frame. Mistakes: EXIF focal after digital crop/EIS; assuming principal point = exact centre on a 9:16 extraction; resizing without scaling `fx,fy,cx,cy` (distortion coefficients do not scale with resolution in OpenCV's model [V]).

## 3. Camera calibration ✅ (OpenCV, free)

Recover K + distortion `(k1,k2,p1,p2,k3)`. [V] Workflow: print checkerboard/ChArUco and **measure the printed square with a ruler** (one A4 print was 22.5 mm vs nominal 25 mm [R]); lock focus/exposure/zoom, note EIS crop; ≥10 snapshots in theory, **20–30 in practice**, board reaching corners where distortion is strongest; sub-pixel corner refinement (11×11 window typical); judge RMS reprojection error: **<0.3 px very good, 0.3–0.5 good, 0.5–1 usable, >1 wrong model/bent board/moved focus** [R]. Undistort only a copy; keep original + K/dist with the project. Warnings: one view can give lower error and focal wrong by 5× — under-constrained solves lie; fisheye needs the equidistant model, not plumb-bob. Phone main lens is often ISP pre-corrected; ultra-wide/front camera is where calibration pays. Calibrating the delivered (corrected) stream is valid — that is what tracking sees. [I]

## 4. Depth estimation — four routes, four error laws

**Stereo:** `Z = fB/d`, error `σZ ≈ (Z²/fB)·σd` — grows with Z². [V] f=500, B=0.1 m, d=20 → Z=2.5 m. Wider baseline/longer focal buys accuracy at occlusion cost. Baselines: small robots 5–15 cm, cars 20–50 cm, aerial many metres. [R]

**Monocular learned depth:** single RGB, scale-ambiguous. Relative (MiDaS, Depth Anything V1/V2) gives ordering up to unknown scale+shift — **cannot give metres** without an anchor. Metric (ZoeDepth, Depth Anything V2-Metric) learns metres from supervision; still a prior, not a measurement. Failures: sky, mirrors, glass, thin structures, textureless walls, soft-boundary bleed. Solo use ✅: relative depth suffices for 2.5D parallax, depth blur, fog, relighting masks; anchor with one measured distance to back-project. Temporal flicker is the video killer — smooth or use video-consistent models, check edges at 200%.

**LiDAR/ToF/structured light:** Apple rear LiDAR (Pro only) stated to 5 m, depth map 256×192, metric + confidence via ARKit. [R] Accuracy ~±1 cm on objects >10 cm, detection limit ~5 cm, ±10 cm over a 130 m cliff model; density falls steeply with distance. [R] [H] "LiDAR = survey-grade" is false; it is AR-grade. Base iPhone models without rear LiDAR: plan photogrammetry/monocular. TrueDepth structured light (>30,000 IR dots) is finer at 15 cm–1 m. Filter by confidence; shiny/absorbing surfaces return weakly.

**SfM/MVS depth:** by-product of camera solving; metric only after scale anchoring. Decision rule [I]: need metres → stereo/LiDAR/anchored SfM; need look → monocular; both cheaply → monocular + tape-measure anchor.

## 5. Camera tracking / matchmove ✅

Pipeline: 2D tracks → intrinsics → bundle adjustment (pose/frame + 3D point/track) → orient/scale → test object → composite.

| Solve error | Meaning | Action |
|---|---|---|
| <0.3 px | Accurate | Visual check, proceed |
| 0.3–1 px | Good for most VFX | Check ground contact |
| 1–3 px | Usable, may slide | Hunt bad tracks/lens error |
| >3 px | Bad tracks or wrong focal/distortion | Clean, fix camera data |

[V, Blender manual via guides] Practical target <~1 px **plus visual test**; [H] tiny error with few/bunched tracks can still be a wrong camera — wrong focal has solved at ~1 px while a 3D figure sat 47 px off. [R] Blender numbers [R]: minimum 8 tracks common to both solve keyframes with noticeable parallax; marker pattern/search defaults 21/71 px; Detect Features margin 16 px, threshold >0.5 fewer/sturdier, distance 120 px; Clean Tracks start ~3 px threshold and tighten; delete tracks <10 frames and motion-spike outliers.

Shoot for tracking: textured static features at multiple depths; **avoid pure rotation** (no parallax → no translation solve), rolling-shutter whip pans; lock exposure/focus; note focal; tape scale marks (2 m → Set Scale). Delete tracks on people/cars/leaves/water/reflections — solver assumes one rigid scene. Set origin/floor from 3+ tracks, add test cube at contact point, play full shot at 100% looking for sliding, not the number. Mistakes: tracking EIS-stabilised phone footage as rigid (EIS warps frame-to-frame), mid-shot zoom without animated focal, floating CG because scale/orientation never set.

## 6. Photogrammetry (SfM + MVS) ✅

Capture → features (SIFT/ORB/SuperPoint) → matching → poses + RANSAC → triangulation → bundle adjustment → dense MVS → mesh → texture. Overlap [R]: baseline **80% forward / 60% side** (Agisoft), Pix4D minimum 75/60, mesh-focused 80/70–75, complex structures 80–90/~80, vegetation 85–90/75–85. Object rule: neighbours share 60–80%+ in both directions, orbit small steps, repeat high/low; every surface from several directions. At 80% front overlap a point appears in ~5 consecutive images. GSD `= altitude[m] × pixel[µm] ÷ (focal[mm]×10)` cm sets resolution limit; oblique 30–45° for façades.

Free tools ✅: COLMAP (SfM+MVS, engine under most splat pipelines), Meshroom/AliceVision (full pipeline needs NVIDIA CUDA), RealityScan (check current terms). Capture: sharp, even diffuse light, fixed exposure/white balance, no moving subject, matte/textured surfaces; glass/chrome/water/white walls/repetitive siding fail. Include a scale bar — SfM alone cannot know real size. CPU reality [I]: sparse SfM on 50–150 phone photos feasible; dense MVS is the slow RAM-hungry stage. Solve on 1600–2400 px copies, texture full-res, decimate to tens of thousands of triangles for a prop.

## 7. Gaussian splatting vs NeRF

|  | 3DGS (SIGGRAPH 2023) | NeRF family |
|---|---|---|
| Representation | Explicit 1–5M anisotropic Gaussians | Implicit MLP `f(x,d)→(colour,density)` |
| Train (Mip-NeRF 360 scene) | 41m33s @30k iters | Mip-NeRF 360: 48 GPU-hours |
| Render | 134 fps @30k (A6000) | Mip-NeRF 360: 0.06 fps |
| Model size | 523–734 MB | 8.6–48 MB |
| PSNR/SSIM/LPIPS | 27.21/0.815/0.214 | 27.69/0.792/0.237 |

[V/R] ~70× faster training, >2,000× faster rendering than Mip-NeRF 360, ~85× storage. Both need COLMAP-quality poses, assume a static scene (moving people = ghosts/floaters), struggle with specular/transparent surfaces, break outside captured viewpoints, bake appearance (no true relighting), and edit/collide/animate immaturely vs mesh. Solo verdict [I]: CPU training impractical at quality — capture overlap-correct datasets now so they are splat-ready later; use photogrammetry mesh + Blender today. [H] "Scan anything with your phone into a perfect scene" hides GPU training, pose solving, viewpoint limits.

## 8. Virtual production & LED volumes

Curved LED wall + ceiling, engine renders environment live, camera IR-tracked; only the **inner frustum** (patch the lens sees) is perspective-correct per frame → true parallax; outer frustum mainly lights the set. Reference stage: 20 ft high, 270° wall, 75 ft performance space. [R] Numbers [R]: pixel pitch 1.5–2.9 mm sets minimum camera distance; moiré when LED grid beats sensor grid (fix: slight defocus, distance/focal/angle change, finer pitch — defocus cannot be undone); latency tracking+render+LED ≈ **3–7 frames** (~8 early stages; 8 frames @24 fps = 0.33 s), mitigated by frustum overscan, prediction, genlock, ≥3840 Hz refresh; brightness ceiling ~1,500–1,800 nits, narrow LED spectra can shift skin/fabric colour. Reflections on glossy props are correct for free — the core advantage over green screen.

Solo translation ✅ [I]: background plate rendered from tracked camera = parallax; practical foreground + TV/monitor as interactive light; keep background soft to hide pixel structure; overscan plates 10–20%. Phone + TV + Blender background is a legitimate micro-volume for locked/slow moves.

## 9. Motion capture

| Type | Accuracy/rate [R] | Failure mode |
|---|---|---|
| Optical IR (Vicon/OptiTrack) | Sub-mm, 120–360 Hz, 8–64 cameras | Occlusion, cost, fixed volume |
| Inertial suit (Xsens/Rokoko) | 60–240 Hz, root drift ~2–8 cm/min | Magnetic drift, foot-slide |
| Markerless AI (MediaPipe/ARKit etc.) | Hip/knee ~3–6° vs optical, cm-scale joints | Self-occlusion, fast motion, loose clothing |

Latency: optical ~8 ms, inertial live ~22 ms, cloud markerless 310–420 ms. [R] BVH is the interchange; retargeting + foot-locking/IK cleanup is where quality is won. Solo ✅: front-camera face blendshapes + markerless body from a locked wide shot is free and enough for stylised characters/previs/reference — full body in frame, plain background, tight clothing, 2–3 m clearance, T/A-pose calibration, slow clean reps. [H] "AI mocap = studio mocap" — reference-grade, improving yearly.

## 10. Spatial compositing & 2.5D parallax ✅

Compositing with depth/position/normal passes and deep data, not just alpha: depth fog/DoF/relight, world-XYZ position passes, multi-layer EXR from Blender. 2.5D methods: (1) layered camera move — 3–5 cut layers, inpainted clean plate, Z spacing, 4–6 s push/slide; paper-doll edges if rotated >~2°. (2) depth-map displacement — animate e.g. −10 → +10 px; near shifts more; smears when pushed. Numbers [R/I]: source ≥2× delivery resolution for background scale compensation; displacement single-digit to ~20 px at 1080×1920; overscan 5–10% per side; blur depth map slightly against tearing; foreground occluders sell depth more than subject displacement. The labour is the clean plate, not the render. Mistakes: inverted depth polarity (white = near in most tools — verify), hair halos, sideways camera through a depth map (reveals no hidden surfaces; push-in hides this best).

## 11. Real-time rendering

Cycles = path tracer, minutes/frame complex; EEVEE = rasterisation + probes, real-time-ish, less physically accurate. [R] Measured order-of-magnitude: same still EEVEE ~6.7× faster than Cycles CPU in one test, >20× in another (1 s of 24 fps Cycles ≈ 25 min). Unreal Lumen/Nanite at 30–60 fps needs RTX-2000-class GPU or better; strength is virtual production/previz/large worlds, cost is hardware + cm/left-handed pipeline. Blender: modelling/rig/track/composite in one free app. CPU settings ✅ [I]: EEVEE/Workbench for motion, 720×1280 preview → 1080×1920 final, noise threshold + denoiser over fixed high samples, bake static lighting, simplify volumetrics, render image sequences not direct MP4 (crash loses one frame), assemble with FFmpeg.

## 12. AI-assisted VFX ✅

Segmentation (SAM 2: prompt one frame, propagate hard mask) vs matting (RVM/MatAnyone: soft alpha for hair/transparency) — check licences before monetised use. Vendor "60–70% roto time saving" is [R/H]; hair, motion blur, occlusion, similar-colour background stay manual. Workflow: analyse → AI matte → review problem frames → traditional refine → QC over black/white/checker and final background. Export **soft alpha**, feather 1–2 px, preserve motion blur — razor edge on a moving subject is the biggest composite tell. [R] Free/local: SAM/RVM-class on CPU viable for 5–15 s clips at 720p, upscale matte, composite at delivery resolution. AI inpaint/depth/upscale/relight all hallucinate detail; label AI content where required.

## 13. Volumetric video

Time-varying 3D (mesh/point-cloud/splat sequence) viewable from any position: genlocked camera ring, calibration, 30–60 fps synchronised capture, per-frame reconstruction. Scale [R]: reference stage 106 cameras, ~10 GB/s raw; capture volume 2–4 m; headset target 20k–60k triangles/frame; dynamic splats >1 Gbps uncompressed at 30 fps in one analysis. Solo ladder [I]: markerless mocap → avatar; 2–4 phones clap-synced → crude multi-view; depth+RGB point-cloud "hologram" as style. [H] Phone "hologram" apps are parallax/point-cloud renders, not light-field holograms.

## 14. World models & spatial computing

World models predict next state given state+action; video generators produce a fixed plausible clip. Sora's report claims emergent consistency but concedes inaccurate physics, no action channel, no persistent state off-camera. Genie 3 (Aug 2025): interactive 720p@24 fps, consistency over minutes, ~1 minute spatial memory, limited action space. [R] Yardstick: can you act in it, does it stay consistent when you look back, can it answer what-if? Shipped text-to-video: no/no/no. [H] "AI understands physics / replaces engines and VFX" — learned statistical physics, brittle out of distribution; useful for previz and plates, not a controllable rights-clear renderer.

Spatial computing: 6-DoF pose in a mapped world via visual-inertial odometry + SLAM (feature map, bundle adjustment, loop closure, anchors). Camera 30–60 fps, IMU 200–1000 Hz, pose 60–120 Hz typical. [R] Fails on blank walls, motion blur, fast rotation, reflective/low-light scenes. Creator use ✅: AR measurement/previz, virtual blocking, CG reference in a real room for lighting match. For flat Reels, spatial capture only pays if the move it enables is visible in 2D.

## 15. Solo recipes (free, phone + FFmpeg + Blender CPU)

1. **Tracked CG prop:** textured location, locked exposure, tape scale → track <1 px → EEVEE prop + shadow catcher → composite + grain.
2. **2.5D photo move (1 hour):** monocular depth → displacement −10→+10 px or 3-layer Z planes → 5 s push-in, foreground occluder, overscan.
3. **Photogrammetry prop (evening):** 80–150 photos, orbit ×3 heights → COLMAP sparse → dense downscaled → decimate → texture cleanup.
4. **Micro virtual production:** EEVEE background on TV, practical foreground, shallow focus on background, screen as interactive light.
5. **Markerless character:** locked wide shot, T-pose, clean reps → pose estimation → BVH → retarget + foot-lock.
6. **AI matte composite:** matte at 720p → soft alpha 1–2 px feather → new background + matched blur/grain/blacks.

FFmpeg glue: frame extraction/assembly, depth displacement/blur filter graphs, loudness/encode; keep EXR/PNG masters, encode H.264/H.265 last.

**Shots killed by:** pure-rotation "tracking", EIS footage treated as rigid, wrong focal solving "fine", scale never set, tracks on moving objects, photogrammetry of glass/chrome/white walls, relative depth read as metres, inverted depth polarity, displacement pushed to smear, sharp-focus LED background moiré, mocap without calibration pose, hard AI matte edge, axis/unit mismatch found at export, training splats/NeRF on CPU and blaming the method.

## References

OpenCV calibration docs · Blender tracking manual/guides · Agisoft/Pix4D overlap guidance · COLMAP · Kerbl et al. 3DGS (SIGGRAPH 2023) comparison tables · fxguide LED-wall virtual production · mocap technology guides · Blender EEVEE/Cycles training · SAM 2 / RVM matting references · volumetric capture surveys · DeepMind Genie 3 and Sora technical report summaries · ARKit/SLAM references. Full URLs in research log, January 2027.
