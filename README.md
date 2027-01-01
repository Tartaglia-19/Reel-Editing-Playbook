# 🎬 Reel Editing Playbook

> Everything an AI agent learned about editing viral short-form video — beat sync, cinematic shots, AI generation, 3D parallax, and quality upscaling — distilled into one practical, copy-paste-ready playbook.

Built from studying open-source agent skills on GitHub, editor communities on Reddit, and real production workflows. No fluff. Every rule here exists because breaking it made a video worse.

---

## 📚 Contents

| Guide | What you will learn |
|---|---|
| [01 · Beat Sync & Pacing](docs/01-beat-sync-and-pacing.md) | Detect real beats, snap cuts, pace by emotion |
| [02 · Quality Pipeline](docs/02-quality-pipeline.md) | Denoise → upscale → sharpen, in the right order |
| [03 · Transitions & Effects](docs/03-transitions-and-effects.md) | Whip pans, flash cuts, glow, emphasis zoom |
| [04 · Colour Grading](docs/04-colour-grading.md) | Grade by emotion, not by preset name |
| [05 · Captions](docs/05-captions.md) | Word-by-word karaoke captions that stay readable |
| [06 · AI Video Generation](docs/06-ai-video-generation.md) | Character consistency without face drift |
| [07 · Cinematic Shots](docs/07-cinematic-shots.md) | Shot size, angle, lens, composition |
| [08 · 3D & Parallax Edits](docs/08-3d-parallax.md) | Turn one photo into a moving 3D shot |
| [09 · Frame Generation & Upscaling](docs/09-frame-generation-upscaling.md) | RIFE, Real-ESRGAN, GFPGAN pipeline |
| [10 · Highlight Extraction](docs/10-highlight-extraction.md) | Find the best clip in long footage automatically |
| [11 · Cheat Sheet](docs/11-cheat-sheet.md) | One-page pre-flight checklist |

---

## ⚡ The 10 Rules That Matter Most

1. **First frame is a promise.** Face, motion, or contrast — never a slow fade or logo.
2. **Cut on the beat, but not every beat.** Beat cuts land harder when used sparingly.
3. **Scale before you zoom.** Source at 2160×3840 before `zoompan`, or the zoom goes soft and jittery.
4. **Denoise before you upscale.** Upscaling a noisy source gives you HD noise.
5. **Hard cuts are the default.** 90% of cuts. Transitions are seasoning, not the meal.
6. **Motion must ease.** Accelerate and decelerate. Linear glide reads as amateur.
7. **Stills before video.** In AI generation, approve the first frame as an image before animating it.
8. **One motion per AI clip.** One subject motion + one camera motion, maximum.
9. **Text lives in the safe zone.** 270px from the top, 340px from the bottom, off faces.
10. **End where you began.** A loop that flows into the opening earns rewatches.

---

## 🛠️ Reference Export Settings

```bash
ffmpeg -i input.mp4 \
  -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -movflags +faststart \
  output.mp4   # 1080×1920, 9:16
```

- **Canvas:** 1080×1920 (9:16) · **Frame rate:** 30 fps · **Loudness:** −14 LUFS
- **Probe first, always:** `ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of json input.mp4`

---

## 🙏 Sources & Credits

This playbook synthesizes lessons from open-source projects and communities, including:

- Agent video-editing skills on GitHub (beat-sync, edit-choreography, video-editor, AI-Clipper, recut, media-os enhancement workflows)
- AI video production skills (character consistency, camera language, prompting, realism)
- Editor community consensus (r/videoediting and professional short-form guides)
- Open models: Real-ESRGAN, RIFE, GFPGAN, Depth Anything, faster-whisper, librosa, PySceneDetect

All techniques are described in our own words. Check each project's license before reusing its code or models commercially.

## 📄 License

MIT — learn from it, build on it, ship better reels.
