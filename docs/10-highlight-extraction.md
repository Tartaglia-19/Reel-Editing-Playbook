# Highlight Extraction

Find the best clip inside long footage automatically.

## Signals
- **PySceneDetect** — visual scene boundaries; cuts land on natural transitions.
- **librosa RMS** — audio energy peaks mark excitement.
- **Transcript scoring** — dialogue density and topic blocks find the substance.

## Assembly rules
- Clamp clips to sentence boundaries; never cut a word in the middle.
- Merge adjacent segments starting within 3 seconds of each other.
- Deduplicate overlaps, keeping the higher-scored segment.
- Start at the dialogue-dense window, not the scene start.
- Exclude silent blocks entirely.

## Reframe to 9:16
- Face-tracked crop (YuNet / MediaPipe) keeps the active speaker centred.
- Landscape sources: fit-blur — full frame centred over a zoomed, blurred backdrop.
- Split-screen for two speakers; webcam-top for screen content.
