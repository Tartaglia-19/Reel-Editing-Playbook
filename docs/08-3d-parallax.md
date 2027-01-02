# 3D & Parallax Edits

Turn one flat photo into a moving 3D shot. Geometry (pinhole, calibration, depth routes, splats):
[Guide 48](48-3d-and-spatial-filmmaking.md). Compositing discipline: [Guide 32](32-vfx-and-compositing.md).
Free local stack: [Guide 26](26-free-local-production-tools.md). Encode/zoompan: [Guide 16](16-ffmpeg-recipes.md).
Link to those; add only what is specific to parallax.

**Evidence labels:** `[official]` vendor/paper/repo · `[study]` peer-reviewed/benchmark · `[consensus]`
practitioner rule, tune on your footage · `[guru-rejected]` repeated claim that fails checking.

## 1. What parallax actually is

Parallax is apparent motion that depends on depth: when a camera translates, near points sweep across the
frame faster than far points. Rotation alone produces **no** parallax — every point moves by the same
angular amount regardless of depth — which is why a pure pan over a photo looks flat and a small lateral
dolly looks three-dimensional `[consensus, geometry]`.

For a pinhole camera (full model: Guide 48 §2), a point at depth `Z` imaged at `u = fx·X/Z + cx` moves,
when the camera translates by `ΔCx`, by

```text
Δu = -fx · ΔCx / Z          (pixels; fx = focal length in pixels)
```

Displacement is proportional to **inverse depth** `1/Z`, not to depth. That single fact drives every
recipe below: work in inverse-depth (disparity) space, and near objects dominate the motion. Worked
check: `fx = 1400 px`, camera moves 5 cm sideways, subject at 2 m → `Δu = -1400 × 0.05 / 2 = -35 px`;
background at 20 m → `-3.5 px`. A 10:1 depth ratio gives a 10:1 motion ratio — that ratio, not the
absolute pixels, is what the eye reads as depth.

**Terminology.** *2.5D*: a flat image plus per-pixel depth, re-rendered from a slightly moved virtual
camera; no hidden surfaces exist. *Depth map*: per-pixel depth or inverse depth. *Disocclusion*:
background that should become visible when foreground moves aside — in 2.5D it was never photographed and
must be invented (inpainting) or hidden. *Multi-plane / card*: the image cut into RGBA layers, each a
flat plane at a fixed Z. *Clean plate*: the background with foreground removed, painted/inpainted (Guide
32). *Overscan*: extra image area beyond the delivery frame that camera motion can reveal instead of
empty edge.

## 2. Depth maps: what the model gives you

Depth Anything V2 predicts **affine-invariant inverse depth**: ordering is meaningful, absolute values
are defined only up to an unknown per-image scale and shift, so it cannot give metres `[study: Yang et
al., arXiv:2406.09414]`. In V2's convention larger values are nearer (white = near in the official demo)
`[official]`; other models invert this, so verify polarity on a known subject before rendering — inverted
polarity is the classic silent failure (Guide 48 §10). V2 sizes: Small 24.8M, Base 97.5M, Large 335.3M
parameters; **only Small is Apache-2.0, Base/Large/Giant are CC-BY-NC-4.0** `[official]` — the repo's
Apache badge covers code, not every checkpoint. Depth Anything 3 (Nov 2025) adds multi-view geometry and
camera pose, with separate metric and mono variants; licences are again per-checkpoint
(Small/Base/Metric-Large/ Mono-Large Apache-2.0, Giant/Nested CC BY-NC-4.0, and Large-1.1 is labelled
inconsistently between its repo and model card — treat as unverified and check before commercial use)
`[official, with conflict flagged]`. For parallax, relative depth is sufficient; metric depth buys
nothing unless you back-project into a measured scene (Guide 48 §4). Local CPU route and input
constraints (sides multiple of 14, ImageNet normalisation for the ONNX Small model): Guide 26.

`[guru-rejected]` "The depth model knows the real distances, so set the camera move in metres." No: with
affine-invariant output your "metres" are an arbitrary rescaling. Set moves in pixels or % of frame width
(below) and judge by eye.

## 3. Method A — depth-map displacement (2.5D)

1. Estimate depth with Depth Anything (v2/v3).
2. Split the photo into 3–24 depth layers (or displace per-pixel, §5).
3. Per frame, shift and scale **closer layers more** than far layers.
4. Draw from the farthest layer first so closer layers cover them
(painter's algorithm).
5. Inpaint the ~3% of frame revealed at the edges.
6. Pipe frames to FFmpeg as raw RGB.

**Anchor depth at the far plane** — background holds still, foreground slides. Centring on the median
produces a stereo wobble instead of a camera move. In inverse-depth terms: normalise so far = 0, near =
1, and multiply the camera offset by that value; the far plane then has exactly zero displacement by
construction.

Robust normalisation matters more than the model size `[consensus]`: clip to the 2nd–98th percentile
before scaling, or one outlier pixel (sky, mirror) compresses all real depth into a narrow band and the
move goes flat.

```python
import numpy as np

def displacement(depth, cam_x, cam_y, strength_px):
    """depth: larger = nearer (Depth Anything V2 polarity).
    Returns per-pixel (dx, dy); far plane anchored at zero shift."""
    d = depth.astype(np.float32)
    lo, hi = np.percentile(d, [2, 98])                 # ignore outliers
    inv = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1)  # 0=far, 1=near
    return -cam_x * strength_px * inv, -cam_y * strength_px * inv
```

Smoke-tested (NumPy only): a 0→1 depth ramp at strength 38 px gives far shift 0.0 px and near shift −38.0
px, as designed. To render, build a remap grid `src_x = dst_x - dx`, `src_y = dst_y - dy` and sample with
bilinear interpolation (OpenCV `remap`, or `warpAffine` per layer); that sampling step is standard but
was **not** smoke-tested here (no OpenCV in the test environment) — verify on one frame before a full
render.

Layer splitting by depth quantiles keeps each layer's pixel count balanced:

```python
def split_layers(img, depth, n=6):
    edges = np.quantile(depth, np.linspace(0, 1, n + 1))
    layers = []
    for i in range(n):
        m = (depth >= edges[i]) & (depth <= edges[i+1] if i == n-1
                                   else depth < edges[i+1])
        layers.append(np.dstack([img, np.where(m, 255, 0).astype(np.uint8)]))
    return layers  # far -> near when low depth = far; check your polarity
```

Smoke-tested: 6 layers from a random depth field cover every pixel exactly once. Quantile edges can slice
through a face if the face spans a depth band — for portraits prefer semantic layers (subject cutout +
background, Guide 26 rembg) over pure quantiles `[consensus]`.

## 4. Method B — multi-plane cards and the homography

RGBA layer cards projected through a 3D pinhole camera (perspective homography) avoid the rubber-sheet
edge stretching of depth-mesh displacement. Best for portraits, posters, and illustrations.

Why it works: a plane at fixed depth `Z`, viewed by a moving camera, is related between views by a
homography — a 3×3 matrix with 8 degrees of freedom `[official: OpenCV homography tutorial]`. For plane
normal `n = (0,0,1)`, intrinsics `K`, rotation `R` and point-space translation `t`:

```text
H = K (R + t·nᵀ / Z) K⁻¹        p' ~ H·p   (homogeneous, divide by w)
```

Each card gets its own `Z`, hence its own `H`; nearer cards shift and scale more, automatically and
exactly. Straight lines stay straight under a homography `[official]`, so cards never rubber-sheet — but
a card is rigid, so anything with real internal depth (a face in profile) looks like a cardboard cutout
if the move is large. Keep card moves small, or use Method A for continuous depth.

```python
def card_homography(K, R, t, Z):
    n = np.array([0.0, 0.0, 1.0])
    return K @ (R + np.outer(t, n) / Z) @ np.linalg.inv(K)
```

Smoke-tested: `fx = 1400`, `t = (0.05, 0, 0)`, `Z = 2` moves the principal point by exactly 35 px =
`fx·tx/Z`, matching §1. Note `t` here translates points; a camera moving +x corresponds to `t` = −x in
this convention — sign errors here flip the whole move, so test with one card first. Apply with
`cv2.warpPerspective(card, H, (W, H))` `[official API; not smoke-tested here]`, composite far→near with
premultiplied alpha (Guide 32), and feather card edges 1–2 px.

Choosing: continuous scene (street, forest, room) → Method A. Graphic, poster, portrait with clean
silhouette → Method B. Hybrid (subject card over displaced background) is often best of both
`[consensus]`.

## 5. Camera presets

| Preset | Motion | Ideal for |
|---|---|---|
| Figure-8 loop | Seamless parallax sway | Ambient loops |
| Aerial roll | Banking roll, hero centred | Flying subjects, action |
| Push-in | Steadicam dolly along Z | Corridors, forests, intros |
| Pull-out | Reveal from hero to wide | Establishing shots |
| Pan drift | Slow lateral glide | Mood reels |
| Dolly zoom | Hero constant size, background expands 45–65% | Dramatic reveal (Vertigo effect) |

Use sub-pixel affine warps with eased curves — integer jumps read as jitter. Easing curves and their
maths: Guide 22 (motion easing). Two presets deserve notes. *Figure-8*: drive `cam_x = A·sin(θ)`, `cam_y
= B·sin(2θ)` over `θ: 0→2π`; position and velocity both return to start, so the loop is seamless
`[consensus]`. *Dolly zoom*: dolly toward the subject while zooming out (or reverse) so subject size
`fx/Z_subject` stays constant while the background's `fx/Z_bg` changes — background expansion of 45–65%
over the shot is the working range above; beyond that, edge disocclusion usually breaks the illusion
`[consensus]`. Push-in hides disocclusion best because the frame edges move outward into overscan;
lateral moves expose the most invented background (Guide 48 §10).

## 6. Tuning values

- Layer count: 3–6 for clean illustrations, up to 24 for photos.
- Movement amplitude: X ≈ 3.5% of frame width, Y ≈ 1.2%, zoom ≈ 6% over 4s
at 30fps. At 1080 wide, X amplitude ≈ 38 px peak near-layer shift — the strength used in the §3 test.
- Border-safe zoom guard: scale layers so rotation/translation never reveals
empty edges; inpaint what still shows. Rule of thumb: overscan per side ≥ max layer shift + rotation
corner travel; 5–10% per side covers the amplitudes above `[consensus, Guide 48 §10]`.
- 60fps render with cubic Bezier flight arcs for buttery loops; figure-8 path
loops seamlessly. Render at 60 even for a 30 fps delivery if the platform keeps it; otherwise the extra
frames still give cleaner motion blur when downsampled `[consensus]`.
- Source resolution ≥ 2× delivery (Guide 48 §10): displacement resamples
every pixel, and a 1× source goes soft exactly where it moves most.
- Slightly blur the depth map (Gaussian σ ≈ 1–2 px at delivery size) to stop
tearing at depth edges, at the cost of halos if overdone `[consensus]`.

## 7. Pipeline, end to end

1. **Pick the photo for depth, not beauty alone**: clear foreground/mid/
background separation, an occluder near the lens if possible (branch, railing, shoulder) — foreground
occluders sell depth more than subject displacement `[consensus, Guide 48 §10]`. Flat walls, fog,
mirrors, glass and hair against busy backgrounds are known depth-model failures `[study: V2 paper failure
discussion]`.
2. Estimate depth; check polarity and edge quality at 200% zoom.
3. Build layers/cards; inpaint the clean plate behind the subject **before**
animating, sized for the maximum reveal (~3% of frame at the amplitudes above, more for lateral moves).
4. Animate the virtual camera on an eased path; render frames (PNG sequence
or raw pipe — frames survive a crash, a half-written MP4 does not, Guide 26).
5. Pipe to FFmpeg and encode once at the end (master export: Guide 16 §0):

```bash
# frames arrive as raw rgb24 on stdin; tested at 108x192, 30 frames -> 1.0s MP4
ffmpeg -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - \
  -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart out.mp4
```

6. QC at 100% and at delivery size: edges, hair, text in the photo (text
warping is instantly visible), loop seam if looping. Add grain last if compositing (Guide 32).

## 8. Failure modes and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Background moves, subject still | Depth polarity inverted | Flip depth; re-check §2 |
| Whole image slides like a sticker | No depth contrast / normalisation crushed | Percentile clip (§3); pick a photo with real depth separation |
| Rubber-sheet stretching at silhouettes | Per-pixel displacement across a depth cliff | Switch to cards (§4), reduce amplitude, blur depth less at edges |
| Smearing/streaks beside subject | Disocclusion filled by stretched edge pixels | Inpaint a clean plate; shrink lateral move; prefer push-in |
| Halo/fringe around hair | Depth bleed + hard alpha | Feather 1–2 px, decontaminate edge colour (Guide 32), smaller move |
| Jitter/stepping | Integer-pixel shifts, linear path | Sub-pixel warp + eased curve (§5) |
| Empty corners on roll | Rotation without overscan | Border-safe zoom guard (§6) |
| Face looks like cardboard | Rigid card, move too large | Method A, or halve amplitude for portraits |
| Depth flickers frame to frame (video input) | Per-frame depth estimation | Smooth depth range across frames (Guide 26); or estimate once from a keyframe |
| Text/signage warps | Displacement inside a planar object | Mask text regions to one layer/card |

## 9. Worked example

Portrait poster, 1080×1920 delivery, source 2160×3840. Method B, 4 cards (background, mid props, subject,
foreground leaves) at relative Z = 4, 2.5, 1.6, 1.0 (arbitrary units — only ratios matter, §2). Figure-8
loop, 4 s at 60 fps = 240 frames, X amplitude 3.5% of 1080 ≈ 38 px at the nearest card; by `Δu ∝ 1/Z` the
subject moves ≈ 24 px, background ≈ 9.5 px; anchoring the far plane (§3) subtracts 9.5 px from all,
giving background 0, subject ≈ 14 px, leaves ≈ 28 px. Overscan 6% per side (65 px)
covers the 28 px reveal plus roll margin, so inpainting is only needed behind the subject silhouette, not
at frame edges. If the subject still reads flat, the fix is a nearer occluder or larger amplitude — not
more layers `[consensus]`.

## 10. Advanced techniques

- **Depth-aware defocus/fog**: blur/haze from the same depth map reinforce the move; subject plane stays sharp (Guide 48 §10). Depth-derived normals suit broad relighting gradients only `[consensus]`.
- **Video input**: temporally smooth the normalisation (fixed percentile anchors per shot) or the scene "breathes".
- **True geometry when 2.5D breaks**: photogrammetry/splats for moves beyond ~10% of frame width (Guide 48 §6–7).
- `[guru-rejected]` "More layers always = more 3D." Where adjacent layers move <1 px apart, extra layers only add edge artefacts; depth *contrast* and occluders matter more `[consensus]`.

## 11. Practical assignment (scored, /100)

Take one photo with clear depth separation. Produce a 4 s, 1080×1920, figure-8 loop by Method A **and**
Method B. Score: polarity/anchoring correct, background still (20); no visible disocclusion smear at 100%
(20); no jitter, eased sub-pixel motion, seamless loop seam (20); edges/hair clean, no halo (15);
amplitude in the §6 range with overscan guard, no empty corners (15); written note naming which method
won for this photo and why, with the layer count and strength used (10). Below 70: redo with half the
amplitude before changing anything else.

## References

- Yang et al., *Depth Anything V2*, arXiv:2406.09414 — https://arxiv.org/html/2406.09414v1 `[study]`
- Depth Anything V2 repo (licences, sizes): github.com/DepthAnything/Depth-Anything-V2 `[official]`
- Depth Anything 3 repo: github.com/ByteDance-Seed/Depth-Anything-3 `[official]`
- OpenCV homography tutorial: https://docs.opencv.org/5.x/tutorials/features/homography/homography.html `[official]`
- OpenCV geometric transformations: https://docs.opencv.org/4.11.0/da/d6e/tutorial_py_geometric_transformations.html `[official]`

## Confidence
Knows: displacement maths, homography, polarity/licence split, tuning ranges. Can execute: NumPy
normalisation/layer split/homography and the raw FFmpeg pipe — smoke-tested here (§3, §4, §7). Tested:
those snippets only; OpenCV `remap`/`warpPerspective` and any full render are **untested** and labelled
as such. Depth-model quality claims rest on the cited paper/repo, not a local benchmark.
