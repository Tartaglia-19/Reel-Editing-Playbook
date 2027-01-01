# Captions

## Pipeline
`audio → faster-whisper (word_timestamps + vad_filter) → ASS karaoke file → ffmpeg ass= burn-in`

- Whisper provides **timing only**; take the words from the original script to avoid transcription errors.
- WhisperX forced alignment snaps word times to under 100ms when the pop drifts.
- ASS karaoke timing uses `{\k<centiseconds>}` per word; set `PlayResX=1080`, `PlayResY=1920`.
- Burn with the `ass=` filter (requires libass) so styling and animation are honoured.

## Readability rules
- Max 7 words per frame; 3–4 words per line for karaoke pop.
- 32 characters per line on mobile; max 2 lines.
- Reading speed ≤ 17 characters/second; duration 1–7 seconds; 80ms gap between captions.
- Safe zone: 270px from top, 340px from bottom, off faces, clear of the right-side button rail.
- Colour by emotion: yellow = curiosity, red = shock, green = win.
- Text appear 8–15 frames ease-out; exit 6–10 frames ease-in.
