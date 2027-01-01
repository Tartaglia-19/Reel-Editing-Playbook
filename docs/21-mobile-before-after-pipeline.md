# 21 · Mobile Translation, Before/After & Full Pipeline Test

## FFmpeg rule → CapCut / InShot equivalent

| Playbook rule | CapCut | InShot |
|---|---|---|
| Beat cuts (librosa) | Audio → Beats → Auto, snap clips to markers | Music → beat markers, trim to marker |
| Emphasis zoom 8-12%, 4 frames | Keyframe scale 100→110, ease out | Canvas keyframe zoom, speed curve |
| Whip pan 4 frames | Transition → Slide, duration 0.1-0.15s | Transition → Slide, shortest duration |
| Glow/bloom | Effects → Glow, low intensity | Filter → glow, low opacity |
| Karaoke captions | Text → Auto captions, word highlight style | Text → auto subtitle, highlight colour |
| Ducking 12-15dB | Audio → Volume keyframes under voice | Music volume keyframes |
| Loudnorm -14 LUFS | Export, then check; CapCut loudness normalize ON | Export, normalize if offered |
| Safe zones 270/340px | Overlay template PNG guide, lock it | Sticker guide frame, delete before export |

Rule: template the guide overlay once, reuse forever. Consequence: eyeballing safe zones fails on every platform differently.

## Mobile export settings

- iPhone: 1080×1920, 30fps, highest bitrate ("recommended" is not enough for grain/grade), HDR OFF for SDR platforms.
- Android: same; disable "AI enhancement" on export if it oversharpens.
- Consequence: platform recompresses anyway — feed it the cleanest master you have.

## Before / after (what good looks like)

Text diagrams instead of hosted clips — same lesson, zero bandwidth:

### Beat cutting
```
BAD:  cut mid-word, 0.3s after the drop     → feels late, energy leaks
GOOD: cut ON the drop frame, next shot moving → impact
```

### Zoom quality
```
BAD:  zoompan on 720p source                 → soft, jittery steps
GOOD: scale to 2160x3840 first, eased zoom   → smooth push-in
```

### Caption placement
```
BAD:  text at y=1700 (under IG UI)           → hidden behind caption bar
GOOD: text centred ~y=1150, pill background  → readable muted
```

### Colour grade
```
BAD:  saturation +40 everything              → skin goes orange
GOOD: grade by emotion, LUT at 40-70%        → mood without clown skin
```

## Test case: 30s raw clip, full pipeline

```bash
# 1. Probe
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of json raw.mp4

# 2. Denoise (mild first, A/B 5s sample)
ffmpeg -i raw.mp4 -vf "hqdn3d=1.5:1.5:6:6" -c:a copy denoise.mp4

# 3. Upscale (AI: Real-ESRGAN x2/x4; fallback lanczos)
ffmpeg -i denoise.mp4 -vf "scale=2160:3840:flags=lanczos" -c:a copy up.mp4

# 4. Grade + sharpen LAST
ffmpeg -i up.mp4 -vf "eq=saturation=1.12:contrast=1.06,unsharp=5:5:0.6" -c:a copy graded.mp4

# 5. Captions (word timestamps -> ASS karaoke, guide 05)
# 6. Loudnorm two-pass to -14 LUFS (guide 19)

# 7. Export master
ffmpeg -i graded.mp4 -vf "scale=1080:1920" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart final.mp4
```

Order is the rule: probe → denoise → upscale → grade → captions → loudness → export.
Consequence of reordering: HD noise, crunchy captions, or a quiet upload.
