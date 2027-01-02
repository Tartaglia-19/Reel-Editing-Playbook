# Highlight Extraction

Find the best clip inside long footage automatically. The pipeline is always the same four stages —
**decompose** into candidate segments, **score** each segment from several signals, **merge/deduplicate**
into moments, **rank** under a duration budget — then reframe and render. Cutting commands live in [Guide
16](16-ffmpeg-recipes.md), transcription tooling in [Guide 26](26-free-local-production-tools.md),
caption rules in [Guide 05](05-captions.md), and judging whether the extracted clip actually worked in
[Guide 18](18-retention-math.md). This guide owns selection.

**Evidence labels:** `[official]` vendor/docs statement · `[study]` peer-reviewed or benchmark result ·
`[consensus]` practitioner rule of thumb, tune on your footage · `[guru-rejected]` repeated claim that
fails checking. Unlabelled formulas are definitions. Every threshold below is a starting point to
calibrate on ~10 of your own videos, not a universal constant `[consensus]`.

## 1. Signals: what each one can and cannot see

- **PySceneDetect** — visual scene boundaries; cuts land on natural
transitions. Five detectors `[official]`: `AdaptiveDetector` (CLI default; content score vs rolling
average of nearby frames, defaults threshold 3.0, frame window 2, min content value 15.0),
`ContentDetector` (adjacent-frame HSV difference, default threshold 27.0, weights hue/sat/value 1.0,
edges off), hash and histogram detectors for fast cuts, and `ThresholdDetector` (mean brightness
crossing, default 12.0) for fades to/from black. Scene boundaries tell you where a clip *can* start/end
cleanly; they say nothing about whether the content is good. Pin the dependency (`scenedetect~=0.7.0`) —
the API may change before v1.0 `[official]`.
- **librosa RMS** — audio energy peaks mark excitement. RMS is
`sqrt(mean(y²))` per frame; `librosa.feature.rms` computes it from waveform or spectrogram `[official]`.
Current release line: 1.1.0 (2026-12-14) `[official changelog]`. Loudness alone is a weak highlight
signal — highlight clips do show higher RMS/peak loudness on average, but the distributions overlap
substantially, so loudness-only selection clips cheering and music swells with no payoff `[study: audio
highlight comparison, ACM 2026]`. Use RMS as one vote, never the verdict.
- **Transcript scoring** — dialogue density and topic blocks find the
substance. Word-level timestamps (faster-whisper, Guide 26) let you clamp to sentence boundaries and
measure words/second, question marks, named entities, or keyword hits per window. For talk content this
is usually the strongest signal; it is blind to visual-only moments `[consensus]`.
- **Supporting signals** `[consensus]`: silence gaps (natural cut points;
FFmpeg `silencedetect`), onset density (`librosa.onset.onset_detect` `[official]`) for action/music, face
presence/size (§6), motion magnitude (frame differencing), on-screen text changes. Multimodal saliency
fusion — audio + visual + text curves combined — is the established research shape for this problem
`[study: Evangelopoulos et al., multimodal saliency summarisation]`; you are building a small,
inspectable version of it.

`[guru-rejected]` "One AI score finds the viral moment." No single signal knows what your audience
values; combine at least two, then validate the pair against moments you would have kept by hand
`[consensus]`.

## 2. Scoring functions

Normalise every signal to a comparable scale before weighting, or the loudest unit wins by arithmetic
accident. Robust z-score (median/MAD) survives the one huge spike that destroys mean/std normalisation:

```text
z(x) = (x - median(x)) / (1.4826 · MAD(x))      MAD = median(|x - median(x)|)
score(window) = Σ wᵢ · z(signalᵢ(window))  -  penalties
```

Starting weights `[consensus — calibrate, §8]`: talk/podcast — transcript 0.5, RMS 0.2, scene-cut density
0.1, face presence 0.2. Sports/action — RMS 0.35, onset density 0.25, motion 0.25, transcript 0.15.
Penalties: silence fraction above ~35% of the window, window crossing a fade-to-black, face absent in a
talk clip. Score sliding windows (e.g. 15 s window, 5 s hop for a 30–60 s target) rather than only scene-
aligned segments, then snap the winning window to clean boundaries (§3) — scoring only pre-cut scenes
misses moments that straddle a cut `[consensus]`.

```python
import numpy as np

def rms_envelope(y, frame=2048, hop=512):
    n = 1 + max(0, (len(y) - frame) // hop)
    frames = np.lib.stride_tricks.as_strided(
        y, shape=(n, frame), strides=(y.strides[0] * hop, y.strides[0]))
    return np.sqrt(np.mean(frames.astype(np.float64) ** 2, axis=1))

def robust_z(x):
    med = np.median(x)
    mad = np.median(np.abs(x - med)) * 1.4826
    return (x - med) / max(mad, 1e-9)
```

Smoke-tested (NumPy stand-in for the librosa call): a 1 s burst at t = 4–5 s in 10 s of silence peaks at
t ≈ 4.8 s after robust z-scoring. In production prefer `librosa.feature.rms(y=y, frame_length=2048,
hop_length=512)` and `librosa.frames_to_time` `[official API; not smoke-tested here — librosa not
installed in the test environment]`. At 16 kHz, hop 512 = 32 ms per RMS frame; aggregate to 0.5–1 s bins
before window scoring or single transients dominate `[consensus]`.

## 3. Assembly rules

- Clamp clips to sentence boundaries; never cut a word in the middle.
- Merge adjacent segments starting within 3 seconds of each other.
- Deduplicate overlaps, keeping the higher-scored segment.
- Start at the dialogue-dense window, not the scene start.
- Exclude silent blocks entirely.

Mechanics behind the rules. *Sentence clamp*: expand the scored window to the nearest sentence start/end
from word timestamps; if expansion exceeds your duration budget, shrink from the lower-scored end instead
— a complete thought at 45 s beats a truncated one at 30 s for talk content `[consensus]`. *Merge*: gap ≤
3 s merges because a breath or reaction beat inside that gap is part of the moment; beyond it you are
gluing two moments and paying retention for the seam (Guide 18 §4). *Dedupe*: overlapping candidates are
the same moment found by different windows — keep the higher score, or run non-maximum suppression with
temporal IoU ≥ 0.5. *Silent blocks*: define silence before scoring (e.g. RMS below −40 dBFS, or FFmpeg
`silencedetect=n=-30dB:d=1` as a starting point `[consensus]`) and exclude, do not merely penalise — dead
air at a clip head is a skip trigger (Guide 18).

```python
def merge_segments(segs, gap=3.0):       # segs: (start, end, score)
    merged = []
    for s, e, sc in sorted(segs):
        if merged and s - merged[-1][1] <= gap:
            ps, pe, psc = merged[-1]
            merged[-1] = (ps, max(pe, e), max(psc, sc))
        else:
            merged.append((s, e, sc))
    return merged

def iou(a, b):
    inter = max(0.0, min(a[1], b[1]) - max(a[0], b[0]))
    union = max(a[1], b[1]) - min(a[0], b[0])
    return inter / union if union else 0.0

def nms(segs, thr=0.5):                  # keep higher-scored of overlaps
    kept = []
    for s in sorted(segs, key=lambda x: -x[2]):
        if all(iou(s, k) < thr for k in kept):
            kept.append(s)
    return sorted(kept)

def clamp_to_sentences(start, end, sentences):
    inside = [(s, e) for s, e in sentences if e > start and s < end]
    if not inside:
        return None
    return min(s for s, _ in inside), max(e for _, e in inside)
```

All three smoke-tested: merging `[(10,20,.9),(22,30,.7),(50,60,.5), (55,65,.8)]` gives
`[(10,30,.9),(50,65,.8)]`; NMS drops the lower-scored of two IoU ≥ 0.5 windows; clamping 12–28 s to
sentences expands to 10–32 s.

Scene detection call `[official API; not smoke-tested here]`:

```python
from scenedetect import detect, AdaptiveDetector
scenes = detect("input.mp4", AdaptiveDetector())  # list of (start, end) timecodes
```

If defaults miss cuts or invent them, generate a stats file (`scenedetect -i input.mp4 -s stats.csv
detect-adaptive`) and pick the threshold from the `content_val` / `adaptive_ratio` columns instead of
guessing `[official]`. Fast camera movement is the known false-positive source for fixed thresholds —
that is what the adaptive detector exists for `[official]`.

## 4. Worked example

60-minute podcast, target three clips of 30–60 s. Transcribe with word timestamps (Guide 26). Windows: 20
s, hop 5 s → ~716 windows. Signals per window: transcript density (words/s, capped), RMS robust-z, face
presence fraction. Weights 0.5/0.2/0.2 plus 0.1 scene density. Top window scores at t = 1835–1855 s;
sentence clamp expands to 1832.4–1858.1 s (25.7 s — under budget, keep). A second candidate at 1859–1879
s starts 0.9 s after the first ends → merge rule fires, giving one 46.6 s clip instead of two fragments.
NMS removes a 1840–1860 s near-duplicate (IoU with the merged clip > 0.5, lower score). A high-RMS window
at 2400 s turns out to be laughter over a silent setup — silence-fraction penalty plus low transcript
density correctly ranks it below a quieter, denser answer at 3100 s. That last check is the whole
argument for multi-signal scoring `[consensus, arithmetic illustrative — not measured data]`.

## 5. Failure modes and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Clips are loud but pointless | RMS-only scoring | Add transcript/face signals; cap RMS weight (§2) `[study]` |
| Cut mid-word / mid-sentence | Window edges used raw | Sentence clamp from word timestamps (§3) |
| Same moment returned 5 times | Overlapping windows | NMS IoU ≥ 0.5, keep higher score |
| Two half-moments glued with dead air | Merge gap too large | Keep gap ≤ 3 s; exclude silent blocks first |
| Scene detector fires on every pan | Fixed threshold, moving camera | AdaptiveDetector; tune from stats file `[official]` |
| Detector misses fades/dissolves | Content detector sees gradual change | ThresholdDetector for fades to black `[official]` |
| Best answer never surfaces | Scoring only scene-aligned segments | Sliding windows, snap after scoring (§2) |
| Music intro wins every ranking | Sustained high RMS, no speech | Silence/speech gating; penalise low transcript density for talk |
| Clip starts at scene start, hook at +8 s | Boundary worship | Start at dialogue-dense window (assembly rules) |
| Scores incomparable across videos | Per-video normalisation forgotten | Robust-z per video; rank within video, budget across videos |

## 6. Reframe to 9:16

- Face-tracked crop (YuNet / MediaPipe) keeps the active speaker centred.
- Landscape sources: fit-blur — full frame centred over a zoomed, blurred
backdrop (exact FFmpeg filter: Guide 16 §4C).
- Split-screen for two speakers; webcam-top for screen content.

Detector choice. **YuNet** via OpenCV `cv2.FaceDetectorYN`: ~338 KB ONNX model, box + 5 landmarks +
score, default score threshold 0.9, NMS 0.3; WIDER Face validation AP 0.830 / 0.824 / 0.708
(easy/medium/hard) in OpenCV's tutorial setup `[official, as reported from OpenCV docs]`. It detects
faces roughly 10×10 to 300×300 px, so downscale very large frames or a close-up face can be missed
`[official model card, as reported]`. **MediaPipe Face Detector** (BlazeFace): short-range model tuned
for front-facing phone/webcam faces, full-range variant for wider shots, box + 6 keypoints, minimum
confidence default 0.5 `[official]`. Rule: YuNet for offline batch reframing in an OpenCV pipeline;
MediaPipe for mobile/live or selfie-style footage `[consensus]`. Neither identifies *who* is speaking —
active-speaker choice needs audio-visual cues or diarisation; with two faces, default to the
larger/centred face and cut on speaker turns from the transcript, or use split-screen and avoid the guess
`[consensus]`.

Crop discipline `[consensus]`: sample faces at 2–5 fps, not every frame; smooth the crop centre with a
moving average or critically damped spring — raw per-frame boxes jitter; clamp crop velocity (e.g. ≤ 2%
of frame width per frame) and add headroom above the face (face centre near 40% of frame height, not
50%); when no face is found for > 1 s, ease back to centre or fit-blur rather than freezing on a stale
box. A 16:9 → 9:16 crop keeps only ~32% of the width (`(9/16)/(16/9) = 0.316`), so group shots and screen
content usually belong in fit-blur or split-screen, not face crop.

## 7. Render and verify

Cut frame-accurately (re-encode; stream copy only cuts on keyframes — Guide 16 §2), burn captions from
the same word timestamps used for clamping (Guide 05), normalise loudness (Guide 16 §10), then verify on
the exported file: first/last word complete, no dead head, face not decapitated, captions in sync. Log
the clip's score components next to its eventual retention numbers (Guide 18 §6–7): if high-scored clips
do not hold viewers better than low-scored ones on *your* account, the weights are wrong for your
audience — that log is how §2 weights stop being guesses.

## 8. Calibration and advanced techniques

- **Calibrate on 10 videos** `[consensus]`: hand-mark the moments you would
keep, run the pipeline, measure precision@3 (of the top 3 returned, how many you marked). Adjust one
weight at a time; re-measure. Precision@3 below ~0.5 after tuning means a missing signal, not bad luck.
- **Query-driven extraction**: score windows against a topic/keyword set
instead of generic interestingness — same machinery, different transcript term `[consensus]`.
- **Learned highlight models** (audio-visual fusion networks) beat heuristics
on benchmarks `[study]`, at the cost of hosting, licences and opacity; adopt only after the heuristic
pair demonstrably misses moments (§1).
- **Chapter/topic segmentation**: long silences + scene cuts + transcript
topic shifts give chapter boundaries; score within chapters so one loud section cannot monopolise the
ranking `[consensus]`.
- `[guru-rejected]` "Set threshold X, it works for all footage." Detector
defaults are starting points; the stats-file workflow exists because content varies `[official]`.

## 9. Practical assignment (scored, /100)

Take one long video (≥ 20 min) you know well. Hand-mark 5 keep-worthy moments with timestamps **before**
running anything. Build the pipeline: scene detection + RMS + transcript scoring, merge ≤ 3 s, NMS
dedupe, sentence clamp, 9:16 reframe. Score: precision@5 against your marks (30); no mid-word cuts, no
silent heads (20); reframe keeps the speaker framed with headroom, no jitter (20); weights/thresholds
written down with one calibration change justified by the marks (20); exported clips verified on the
final files (10). Below 70: inspect which signal misled the ranking before adding any new one.

## References

- PySceneDetect Python API: https://www.scenedetect.com/api/ `[official]`
- PySceneDetect CLI: https://www.scenedetect.com/cli/ `[official]`
- librosa changelog (1.1.0, 2026-12-14): https://librosa.org/doc/dev/changelog.html `[official]`
- Evangelopoulos et al., video event detection/summarisation with audio,
visual and text saliency (multimodal fusion shape) `[study]`
- Audio for sports highlight detection, comparative study (RMS overlap
finding), ACM 2026 `[study]`
- OpenCV YuNet tutorial/model card and MediaPipe Face Detector guide
(thresholds, AP, landmarks as reported in §6) `[official]`
- Internal: Guides 05, 16, 18, 26 (cross-linked above).

## Confidence

Knows: detector defaults, scoring/normalisation maths, assembly mechanics, reframe options and detector
trade-offs. Can execute: the NumPy scoring, merge, NMS and clamp snippets — smoke-tested for this guide
(§2–3), plus FFmpeg silence detection verified to run. Tested: those snippets only; PySceneDetect,
librosa and YuNet/MediaPipe calls are **untested** here (not installed in the test environment) and
labelled as such. Weight values are starting heuristics awaiting the §8 calibration, not measured optima.
