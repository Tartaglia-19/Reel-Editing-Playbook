# 19 · Audio Engineering & Platform Cheat Sheets

> Copy-paste rules. Every rule has a one-line consequence.

## Loudness targets

| Platform | Integrated loudness | True peak | Consequence if wrong |
|---|---:|---:|---|
| Instagram Reels | **-14 LUFS** | -1 dBTP | Quieter than neighbours = thumb keeps scrolling |
| TikTok | **-16 LUFS** | -1 dBTP | Platform turns you down, dynamics die |
| YouTube Shorts | **-14 LUFS** | -1 dBTP | Same as Reels; mismatch sounds amateur |

Two-pass loudnorm (measure, then apply):

```bash
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11:measured_I=<I>:measured_TP=<TP>:measured_LRA=<LRA>:measured_thresh=<TH>:offset=<OFF>:linear=true -c:v copy out.mp4
```

Rule: never normalize by ear. Consequence: every upload sits at a different volume.

## Auto-ducking music under voice

Music drops **12-15 dB** under dialogue/SFX, returns after. Sidechain:

```bash
ffmpeg -i video.mp4 -i music.mp3 -filter_complex \
"[1:a]volume=0.35[mus];[0:a]asplit=2[voice][key];[mus][key]sidechaincompress=threshold=0.02:ratio=8:attack=5:release=300[ducked];[voice][ducked]amix=inputs=2:duration=first[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k out.mp4
```

- Attack 5ms, release 300ms. Consequence of slow release: music pumps audibly.
- Duck 12dB for calm, 15dB for dense dialogue. Consequence of less: words get buried.

## SFX timing rules

| Moment | SFX | Timing | Consequence if missing/late |
|---|---|---|---|
| Whip pan | Whoosh | Starts 2 frames before cut | Cut feels like a glitch |
| Hook payoff / reveal | Impact / boom | Exactly on the reveal frame | Payoff lands soft |
| Chapter / card pop | Soft pop or click | On pop frame | Motion feels weightless |
| Checkmark / list item | Ding | On each stamp | List feels like a slide |
| Zoom punch | Riser (short) | During 4-frame punch | Zoom reads as crop error |

Rule: SFX under voice, never over it (-18 to -24 dB relative). Consequence: viewers mute you.
Rule: one SFX family per video. Consequence: random SFX = meme compilation energy.

## Platform cheat sheets (1080×1920 everywhere)

### Instagram Reels
- Safe zone: **270px top, 340px bottom** free of essential text.
- Loop: end frame must flow into first frame; Instagram counts loop rewatches.
- Cover frame: pick a face/contrast frame, not frame 0 by default.
- Consequence: text under UI = unreadable; broken loop = no rewatch boost.

### TikTok
- Safe zone: **~200px top, ~300px bottom**, right rail eats ~120px.
- Auto-captions: large bold sans, 4-6 words per line, centre-lower third.
- First 1s decides; TikTok tests on cold audiences fast.
- Consequence: right-rail text hidden behind like/comment buttons.

### YouTube Shorts
- Safe zone: keep text centre; bottom title + right rail overlap more than Reels.
- Thumbnail: Shorts uses a frame from the video; make one frame thumbnail-worthy (face + 3-word text).
- End screen: no end screens on Shorts; loop or hard CTA instead.
- Consequence: dead last 2s = swipe, retention graph tanks.

## Red flags — what gets you suppressed

- Watermarks from other platforms (visible logo) → reduced distribution.
- Reused content with no transformation (raw repost, border + credit only).
- Engagement bait text ("comment YES", "tag 3 friends") in caption/on screen.
- Unlabelled photorealistic AI people.
- Loudness far off target, or copyrighted audio outside the platform library.
- Text covering faces / outside safe zones (retention killer, indirect suppression).
- Posting the identical file to all platforms with platform-specific UI baked in.

Consequence of any one: the algorithm quietly stops recommending you. Fix the file, not the caption.
