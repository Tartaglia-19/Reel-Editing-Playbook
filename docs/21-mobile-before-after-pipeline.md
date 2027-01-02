# 21 · Mobile Translation, Before/After & Full Pipeline Test

> Rewritten 2027-01-02 (bulk study). Evidence labels: **[OFFICIAL]** vendor/platform documentation · **[MEASURED]** dated check · **[PRACTICE]** professional starting point · **[UNVERIFIED]** check in your installed app · **[CORRECTION]** supersedes an earlier claim here. App menus move every few weeks and features roll out by region/account/version — every tap-path below is "verify in app", never a guarantee. Companion guides: [23-edits-app-and-trends.md](23-edits-app-and-trends.md), [19-audio-and-platforms.md](19-audio-and-platforms.md), [16-ffmpeg-recipes.md](16-ffmpeg-recipes.md), [05-captions.md](05-captions.md), [46-social-formats-typography-marketing.md](46-social-formats-typography-marketing.md).

## 1. Principles

1. **The phone is a capture device and a rough-cut station; the master is a file.** Whatever app you edit in, the deliverable is one clean 1080×1920 MP4 you could upload anywhere — no watermark, no baked platform UI, no downloaded-from-another-app copy.
2. **Set the canvas before the first cut.** Ratio, safe zones and caption position decided after editing means reframing everything. 9:16 first, always.
3. **Order of operations is the craft.** Probe → denoise → upscale/repair → grade → captions → loudness → export. Reordering creates HD noise, crunchy captions or a quiet upload.
4. **Templates beat memory.** Safe-zone overlay, caption style, hook title position and export preset are made once, reused forever. Eyeballing fails differently on every platform.
5. **Free is a feature matrix, not a price.** "Free" apps gate different things (watermark, captions, loudness tools, 4K). Check the gate that matters for *this* edit before starting, not at export.
6. **Preview like a viewer, export like an engineer.** Phone speaker, muted, low brightness, full-screen in-app preview — then numeric checks (LUFS, true peak, resolution) on the exported file.

## 2. Terminology

| Term | Meaning | Mobile consequence |
|---|---|---|
| Canvas / ratio | Project frame shape (9:16 = 1080×1920) | Set first; changing later crops captions and faces |
| Keyframe | Stored value (scale/position/opacity) at a time; app interpolates between two | How zooms, pans and text moves are built without effects |
| Beat marker | Detected or manual marker on music beats | Snap cuts to downbeats, not every detected beat |
| Overlay / PiP | Layer above main clip (text, sticker, second video, guide PNG) | Safe-zone guides and match-cut ghosts live here |
| Chroma key / cutout | Removing a colour background / AI subject extraction | Edits cutout and InShot chroma key solve the same shot differently |
| Speed curve / ramp | Time-varying playback speed | Present in some apps, absent/roadmap in others — verify before planning a velocity edit |
| Loudness normalisation | Gain to a LUFS target with peak ceiling | Not the same as a volume slider or "enhance" toggle (guide 19) |
| HDR (Dolby Vision/HLG) | High-dynamic-range capture/export with metadata | Beautiful on the phone, inconsistent after platform tone-mapping; SDR default (guide 42) |
| Proxy / draft | Low-resolution stand-in for smooth scrubbing | Mobile apps do this silently; preview softness ≠ export softness |
| CRF | x264 quality factor; lower = higher quality/bigger file | CRF 17–18 is this playbook's master range (guide 16) |

## 3. Tool decision table (Jan 2027, verify in app)

| Need | Instagram Edits | CapCut | InShot | FFmpeg (desktop/CLI) |
|---|---|---|---|---|
| Cost/watermark | Free, no watermark [OFFICIAL] | Free core; Pro gates vary by region/version; delete default ending clip [MEASURED Dec 2026] | Free exports carry InShot watermark (ad-watch removal sometimes offered); Pro removes it [MEASURED Dec 2026] | Free, no watermark |
| Availability | iOS/Android; macOS Apple-silicon since 5 Nov 2026; no Windows [OFFICIAL reporting] | Varies by country — check your store/region before building a workflow on it [UNVERIFIED per region] | iOS/Android | Anywhere |
| Native IG audio/insights | Yes — library tagging, skip rate, templates | No | No | No |
| Auto captions | Free, multi-language, bilingual (15 languages) since Jul 2026 [reported] | Present; some styles/languages Pro-gated in some builds [MEASURED] | Present, several languages, word highlight reported Dec 2026 | Via transcription + ASS (guide 05) |
| Beat markers | Beats tool reported | Audio → Beats → Auto-generate [MEASURED] | Manual/assisted markers — verify | librosa/onset analysis (guide 01) |
| Speed curves | Not confirmed shipped — verify [UNVERIFIED] | Yes in most builds | Speed ramping listed in store description | Full control (`setpts`, guide 16) |
| Loudness to −14 LUFS | No documented LUFS meter — verify | Loudness normalisation exists; may carry Pro badge; presets reported TikTok −12 / YouTube −14 [MEASURED 23 Dec 2026] | Volume balancing reported; no LUFS target documented | Two-pass `loudnorm`, exact (guide 19) |
| Export ceiling | Up to 4K60 HDR reported, no watermark | Up to 4K60 in capable builds/tiers | Up to 4K60 advertised, device/source permitting | Anything |
| Best at | Reels-native workflow, captions, teleprompter, insights | Templates, effects, beat cuts, desktop multitrack | Fast simple cuts, PiP, chroma key | Precision, batch, repair, exact specs |

**[CORRECTION]** The previous version implied CapCut loudness normalisation is simply "ON" and InShot exports clean. As of Dec 2026 checks: CapCut loudness normalisation may be Pro-gated, and free InShot exports are watermarked — and a watermark is a recommendation-eligibility problem on Instagram/TikTok (guide 19 §10), not a cosmetic issue.

## 4. FFmpeg rule → mobile equivalent

| Playbook rule | Edits | CapCut | InShot |
|---|---|---|---|
| Beat cuts | Audio → Beats markers, trim to downbeat | Select music → Beats → Auto-generate, snap clips to markers | Trim to waveform peaks/markers; verify marker tool in your build |
| Emphasis zoom 8–12%, ~4 frames | Two keyframes (diamond +) 4 frames apart, scale 100→110% | Keyframe scale 100→110, ease out | Keyframe size/position, short interval |
| Slow push-in on still | Keyframes 100% → 110–115% over full clip; ≤15% reads as cinema, more reads as effect | Same keyframe method | Same keyframe method |
| Whip pan ~4 frames | Shoot the pan; trim to peak blur; whoosh SFX on cut | Transition → Slide, 0.10–0.15 s | Transition → Slide, shortest duration |
| Glow/bloom | Effects, low intensity | Effects → Glow, low intensity | Filter/effect glow, low opacity |
| Karaoke/word captions | Captions → style with word highlight; bulk-edit typos | Captions → Auto captions → word-highlight style | Auto captions → caption highlight (verify) |
| Ducking music under voice | Music → Volume ducking ON [reported]; else volume keyframes | Volume keyframes under voice; ducking in some builds | Music volume keyframes |
| Voice cleanup | Voice enhance on voiceover/clip | Noise reduction (may be Pro) | AI tools — verify gate |
| Loudnorm −14 LUFS / −1 dBTP | Export, then measure/fix externally | Loudness normalisation if available; verify preset value, do not trust label | Export, then measure/fix externally |
| Safe zones 269/672/65 px | Built-in safe-zone guides reported; still preview in Instagram | Overlay template PNG guide, lock it, delete/hide before export | Sticker/guide frame overlay, delete before export |
| Match cut alignment | Alignment guides; overlay B at ~50% opacity to match, then remove | Overlay ghost frame, align, remove | PiP overlay at low opacity, align, remove |

Rule: template the guide overlay once, reuse forever. Consequence of eyeballing: text lands under a different platform's UI every time.

### Making the safe-zone template (once, 5 minutes)

1. Create a 1080×1920 transparent PNG: shade top 269 px, bottom 672 px, sides 65 px semi-transparent red; leave the 950×979 px centre box clear (guide 46 §2.4).
2. Import it as an overlay/sticker layer above everything; lock it if the app allows.
3. Compose hook text and captions inside the clear box; captions around 60–65% down the frame, ≤2 short lines.
4. Hide/delete the overlay, export, then preview the exported file inside the target app before posting — app version, device and caption length move the real UI.

## 5. Capture settings (before any pipeline)

### iPhone [OFFICIAL Apple Support paths]

- Settings → Camera → Record Video: **4K at 30 fps** if storage allows (crop/punch-in headroom for a 1080×1920 export), else 1080p HD at 30 fps. 60 fps only when you intend slow-motion or speed ramps.
- **HDR Video OFF** for an SDR platform workflow (Settings → Camera → Record Video → HDR Video). HDR/Dolby Vision capture is a deliberate choice with a checked SDR version, not a default (guide 42).
- **Auto FPS OFF** so the phone never silently drops to 24 fps in low light mid-take; lock white balance/exposure for transition pairs and match cuts.
- Storage maths (Apple estimates): 4K30 ≈ 170 MB/min SDR, 4K60 ≈ 400 MB/min, 1080p30 ≈ 60 MB/min. A 30 s clip at 4K30 is ~85 MB before edits — plan offload/backup accordingly.

### Android [PRACTICE — menus vary by maker]

- Same targets: 4K30 or 1080p30, HDR/HDR10+ off for SDR workflow, stabilisation on for handheld, off/locked on tripod if it warps edges.
- Disable beauty/AI enhancement that oversharpens or reshapes faces; it cannot be undone in the pipeline.
- Confirm the camera app is not recording variable frame rate for editing-bound clips; VFR breaks beat sync and caption timing downstream — transcode to constant fps first (guide 16).

## 6. Mobile export settings

- **Resolution/frame rate:** 1080×1920 at the source frame rate (usually 30 fps). Exporting 4K from a 1080p timeline adds no detail; exporting 4K from a true 4K timeline is a cleaner transcode source but a bigger upload — decide per platform guidance (guide 19 §7), not by "bigger is better".
- **Bitrate:** choose the highest sensible / "higher" option, or custom ~10–20 Mbps for 1080×1920 social masters [PRACTICE]; YouTube's published reference is 8 Mbps at 1080p30 SDR with no cap [OFFICIAL]. "Recommended" defaults in mobile apps are often tuned for file size, not grain/grade survival.
- **Colour:** SDR Rec.709 unless HDR is deliberate and checked. An HDR export of SDR footage is just wrong tags.
- **Audio:** AAC 48 kHz stereo, ≥192 kbps where selectable; loudness measured on the exported file (guide 19).
- **Before export checklist:** guide overlay hidden/deleted · default ending/outro clip deleted (CapCut) · no watermark in preview (InShot free) · captions proofread · AI effects finished rendering (Edits Restyle etc.) · music licence valid for the destination platform.
- Consequence of skipping: platforms recompress anyway — feed them the cleanest master, and do not hand them a watermark to penalise.

## 7. Before / after (what good looks like)

Text diagrams instead of hosted clips — same lesson, zero bandwidth:

### Beat cutting
```
BAD:  cut mid-word, 0.3s after the drop     → feels late, energy leaks
GOOD: cut ON the drop frame, next shot moving → impact
```

### Zoom quality
```
BAD:  zoompan on 720p source                 → soft, jittery steps
GOOD: scale up first (lanczos/AI), eased zoom → smooth push-in
```

### Caption placement
```
BAD:  text at y=1700 (under IG UI)           → hidden behind caption bar
GOOD: text centred ~y=1150, pill background  → readable muted, inside safe box
```

### Colour grade
```
BAD:  saturation +40 everything              → skin goes orange
GOOD: grade by emotion, LUT/filter at 40-70% → mood without clown skin
```

### Loudness
```
BAD:  voice -24 LUFS, one spike at -0.3 dBTP → quiet AND cannot be turned up
GOOD: compressed voice, -14 LUFS, -1 dBTP    → level with feed neighbours
```

### Watermark
```
BAD:  free-editor logo in corner             → reads as repost, eligibility risk
GOOD: clean master exported once, uploaded natively to each platform
```

## 8. Test case: 30 s raw clip, full pipeline

```bash
# 1. Probe — know codec, size, fps, duration before touching anything
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of json raw.mp4

# 2. Denoise (mild first; A/B a 5 s sample before committing)
ffmpeg -i raw.mp4 -vf "hqdn3d=1.5:1.5:6:6" -c:a copy denoise.mp4

# 3. Upscale only if source is below delivery size
#    (AI: Real-ESRGAN x2/x4; fallback lanczos). Upscaling a 1080x1920
#    source to 2160x3840 and back adds no detail — skip it then.
ffmpeg -i denoise.mp4 -vf "scale=2160:3840:flags=lanczos" -c:a copy up.mp4

# 4. Grade, then sharpen LAST (sharpening before grade amplifies noise)
ffmpeg -i up.mp4 -vf "eq=saturation=1.12:contrast=1.06,unsharp=5:5:0.6" -c:a copy graded.mp4

# 5. Captions: word timestamps -> ASS karaoke, burned in (guide 05)
# 6. Loudness: two-pass loudnorm to -14 LUFS / -1 dBTP (guide 19 §4)

# 7. Export master
ffmpeg -i graded.mp4 -vf "scale=1080:1920" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart final.mp4

# 8. Verify the exported file, not the timeline
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate -of default=nw=1 final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 20
```

Order is the rule: probe → denoise → upscale (if needed) → grade → captions → loudness → export → verify.
Consequence of reordering: HD noise, crunchy captions, or a quiet upload. **[CORRECTION]** Step 3 is conditional: the earlier version upscaled unconditionally, which wastes time/storage and can soften a native-resolution source.

### Mobile-only equivalent (no desktop)

1. Import, set 9:16 canvas, add safe-zone overlay.
2. Rough cut on beats; hook in first 2 s; delete silences/filler.
3. Voice cleanup (enhance/noise reduction at moderate strength — over-processing goes watery/lispy), music ducked under voice.
4. Colour: exposure/white-balance match first, filter/LUT at 40–70%, protect skin.
5. Captions generated **after** the last cut (moving clips afterwards desyncs them), proofread names/numbers, style inside safe box.
6. Export per Section 6; measure loudness on the file; fix with loudnorm externally if the app cannot hit −14/−1.
7. Preview exported file in the target app, muted and sound-on, before posting.

## 9. Common mistakes

- Starting in the wrong ratio, or reframing after captions are placed.
- Generating captions, then re-cutting — timing silently desyncs. Captions last, or regenerate.
- Trusting auto-captions unproofread: names, numbers and Hinglish/code-switched speech are the usual casualties (guide 05).
- Exporting with the guide overlay, outro clip or free-tier watermark still in frame.
- Baking a licensed library song into the export, then posting it to a platform where that licence does not apply.
- Shooting HDR/60 fps/VFR by default, then fighting tone-mapping, file size and sync in post.
- Upscaling, sharpening and saturating a noisy low-light clip before denoise — every later step amplifies the damage.
- Judging quality on the editor preview (proxy, small, bright room) instead of the exported file on a phone.
- Keeping the only copy of a project inside one app; export the master and back up source clips outside the editor.

## 10. Advanced techniques

- **Template project**: duplicate a blank project containing canvas, safe-zone overlay, caption style, hook title, music-ducking levels and export preset; every new edit starts as a copy.
- **Version before risk**: duplicate the project/timeline before Restyle/AI effects, aggressive grades or re-cuts (Edits project versions reported Aug 2026; manual duplicate elsewhere).
- **Match-cut ghosting**: overlay shot B at 40–50% opacity over shot A's last frame, align shape/position, remove overlay, hard cut (guide 23).
- **Batch verification**: script the probe + loudness check over a folder of exports; fail any file that is not 1080×1920, 48 kHz, −15…−13 LUFS, ≤−1 dBTP before upload (guide 16 §15).
- **Two-master habit**: archive master (highest quality, no captions burned if a clean version may be reused) + delivery master (captions, safe zones, loudness). Never re-edit from a platform download.
- **Storage discipline**: 4K capture at ~170 MB/min fills a phone in an afternoon of takes; offload originals, keep project + delivery master, delete failed takes after the edit ships.

## 11. References (accessed Jan 2027 unless dated)

- Apple Support, iPhone video recording settings (HDR, Auto FPS, formats): https://support.apple.com/en-in/guide/iphone/-iphc1827d32f/ios
- YouTube Help, recommended upload encoding settings: https://support.google.com/youtube/answer/1722171?hl=en-GB
- CapCut desktop/mobile capability summary (official site): https://www.capcut.com/resource/capcut-desktop-tutorial
- CapCut loudness preset / Pro-gate check, 23 Dec 2026: https://www.splycerai.com/fix/video-too-quiet
- InShot free watermark / 4K60 / auto captions (store-listing based, Dec 2026): https://octtus.com/en/blog/how-to-edit-video-in-inshot · https://capcutguide.com/inshot-review/
- Edits features/export (checked Dec 2026): https://buzzwire.io/blog/instagram-edits-app · https://visu.to/blog/instagram-edits-app
- Safe-zone percentages and pixel maths: https://www.solidlabs.com/social-safe-zones

## 12. Confidence

- **Knows**: pipeline order and why; safe-zone maths; capture-setting paths on iPhone; export spec targets; watermark/licensing consequences.
- **Can execute**: template setup, beat/keyframe/caption translation across Edits/CapCut/InShot, mobile-only workflow, FFmpeg test-case pipeline with verification.
- **Tested**: FFmpeg recipes in [16-ffmpeg-recipes.md](16-ffmpeg-recipes.md) and loudnorm in [19-audio-and-platforms.md](19-audio-and-platforms.md). App menus, Pro gates and regional availability are **not** tested on a live device here — they change without notice; verify in the installed app and store listing for your country/account before planning around any single feature.
