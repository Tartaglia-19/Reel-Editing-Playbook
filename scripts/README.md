# Scripts — run it, don't guess it
| Script | Does | Needs |
|---|---|---|
| `beat_detect.py in.mp4 [bpm]` | Beat times + bar length (librosa, BPM-grid fallback) | ffmpeg, optional librosa |
| `caption_burn.py in.mp4 words.json out.mp4` | Karaoke captions, max 6 words/line, safe zone | ffmpeg |
| `qa_check.py final.mp4` | 1080x1920, 30fps, -14 LUFS, true peak — PASS/FAIL | ffmpeg |
Real run log: [../examples/pipeline-test-log.txt](../examples/pipeline-test-log.txt)
