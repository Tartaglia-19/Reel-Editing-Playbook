# 3D & Parallax Edits

Turn one flat photo into a moving 3D shot.

## Depth-map parallax (2.5D)
1. Estimate depth with Depth Anything (v2/v3).
2. Split the photo into 3–24 depth layers.
3. Per frame, shift and scale **closer layers more** than far layers.
4. Draw from the farthest layer first so closer layers cover them.
5. Inpaint the ~3% of frame revealed at the edges.
6. Pipe frames to FFmpeg as raw RGB.

**Anchor depth at the far plane** — background holds still, foreground slides. Centring on the median produces a stereo wobble instead of a camera move.

## Multi-plane cards
RGBA layer cards projected through a 3D pinhole camera (perspective homography) avoid the rubber-sheet edge stretching of depth-mesh displacement. Best for portraits, posters, and illustrations.

## Camera presets
| Preset | Motion | Ideal for |
|---|---|---|
| Figure-8 loop | Seamless parallax sway | Ambient loops |
| Aerial roll | Banking roll, hero centred | Flying subjects, action |
| Push-in | Steadicam dolly along Z | Corridors, forests, intros |
| Pull-out | Reveal from hero to wide | Establishing shots |
| Pan drift | Slow lateral glide | Mood reels |
| Dolly zoom | Hero constant size, background expands 45–65% | Dramatic reveal (Vertigo effect) |

Use sub-pixel affine warps with eased curves — integer jumps read as jitter.

## Tuning values
- Layer count: 3–6 for clean illustrations, up to 24 for photos.
- Movement amplitude: X ≈ 3.5% of frame width, Y ≈ 1.2%, zoom ≈ 6% over 4s at 30fps.
- Border-safe zoom guard: scale layers so rotation/translation never reveals empty edges; inpaint what still shows.
- 60fps render with cubic Bezier flight arcs for buttery loops; figure-8 path loops seamlessly.
