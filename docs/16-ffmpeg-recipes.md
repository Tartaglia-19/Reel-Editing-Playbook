# 16 · FFmpeg Recipes (Copy-Paste Cookbook)

The cookbook, not the theory. Why/when lives in the deep guides: beat maths [01](01-beat-sync-and-pacing.md), quality order [02](02-quality-pipeline.md), transition choice [03](03-transitions-and-effects.md), captions [05](05-captions.md), loudness/platform targets [19](19-audio-and-platforms.md), mobile equivalents [21](21-mobile-before-after-pipeline.md). Here: exact command, what each flag does, the gotcha. Defaults assume a 1080×1920, 30 fps reel. Check your build first: `ffmpeg -version`, `ffmpeg -hide_banner -h filter=xfade` (any filter/encoder name works) — option ranges differ between versions.

## 0. Master export (use at the end of almost every recipe)

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4
```

- `libx264 -crf 17` constant-quality H.264 (lower = better/bigger; 17–18 for upload masters, guide 02). `-preset slow` trades encode time for smaller files at same CRF.
- `yuv420p` is the pixel format every platform/phone decodes; 10-bit/HDR sources must be tone-mapped first or colours wash out. `-r 30` forces output frame rate.
- `aac 192k, 48 kHz` audio; `+faststart` moves the MP4 index (moov) to the front so playback starts before full download. Gotcha: faststart needs a seekable output file — it fails/stalls on pipes.

## 1. Probe / inspect before you touch anything

```bash
ffprobe -v error -show_entries \
  stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,pix_fmt,sample_rate,channels:stream_tags=rotate:format=duration,size,bit_rate \
  -of default=noprint_wrappers=1 in.mp4
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=nb_read_frames -of csv=p=0 in.mp4   # true frame count
```

- `-v error` hides the banner; `-show_entries` picks fields; `-of json` for scripts.
- Gotchas: `r_frame_rate` can lie on variable-frame-rate phone clips — compare `avg_frame_rate`; a `rotate` tag / display matrix means width/height are stored unrotated. Probe duration before any `xfade` offset maths (recipe 8).

## 2. Trim: fast (keyframe) vs frame-accurate

```bash
ffmpeg -ss 00:00:05.500 -i in.mp4 -t 4.0 -c copy -avoid_negative_ts make_zero cut.mp4
ffmpeg -ss 00:00:05.500 -i in.mp4 -t 4.0 -c:v libx264 -crf 17 -c:a aac cut.mp4
```

- `-ss` **before** `-i` = input seeking (fast, seeks in container); after `-i` = output seeking (decodes and discards, slow, exact). `-t` = duration; `-to` = end timestamp (absolute with input seeking in modern builds — prefer `-t`, no ambiguity).
- `-c copy` (stream copy) never decodes: instant and lossless, but the cut can only start on a **keyframe**, so it may begin early/late and freeze briefly. Any filter, resize or exact beat cut (guide 01) forces re-encode — second command.
- `-avoid_negative_ts make_zero` stops negative timestamps that break some players.
- Beat grid reminder: bar seconds = `240/BPM` (120 BPM = 2.0 s, 134 = 1.791 s, 140 = 1.714 s); trim lengths to whole bars/beats so cuts land on the grid.

## 3. Concat: demuxer (copy) vs filter (re-encode)

```bash
printf "file 'a.mp4'\nfile 'b.mp4'\n" > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
ffmpeg -i a.mp4 -i b.mp4 -filter_complex \
  "[0:v]scale=1080:1920,fps=30,setsar=1[v0];[1:v]scale=1080:1920,fps=30,setsar=1[v1];\
   [v0][0:a][v1][1:a]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 17 -c:a aac joined.mp4
```

- Demuxer: `-f concat` reads the list, `-safe 0` allows absolute/`..` paths, `-c copy` joins without decoding. Requires **identical** codec, resolution, fps, pixel format, sample rate, channel layout and time base in every file — mismatches mux "successfully" then glitch/freeze on playback. Apostrophes in filenames must be escaped in the list.
- Filter: decodes everything, so normalise each input (scale/fps/setsar, audio `aresample=48000`) **before** `concat=n=…:v=1:a=1` (n segments, 1 video + 1 audio each, labels interleaved `[v0][a0][v1][a1]`). Gotcha: a clip with no audio track breaks `a=1` — add silence (`-f lavfi -i anullsrc=cl=stereo:r=48000`, trim to length) or use `a=0` for all. Straight cuts are the default (guide 03).

## 4. Fit to 1080×1920: crop-fill, pad, blurred-background fill

```bash
# A. Crop-fill (no bars, loses edges): scale to cover, centre-crop
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1" -c:a copy out.mp4
# B. Pad (whole frame, black bars): scale to fit, pad centred
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:a copy out.mp4
# C. Blurred-background fill (landscape/square -> vertical, nothing lost)
ffmpeg -i in.mp4 -filter_complex \
  "[0:v]split=2[bg][fg];\
   [bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.08[blur];\
   [fg]scale=1080:-2[main];[blur][main]overlay=(W-w)/2:(H-h)/2,setsar=1[v]" \
  -map "[v]" -map 0:a -c:v libx264 -crf 17 -c:a copy out.mp4
```

- `force_original_aspect_ratio=increase/decrease` = cover/contain; `flags=lanczos` is the sharper scaler. `scale=1080:-2` keeps aspect, `-2` rounds to an even number (H.264/yuv420p requires even dimensions — odd sizes error out).
- `crop=w:h:x:y` defaults to centre; `pad` colour defaults to black (`color=white` etc.). `setsar=1` kills anamorphic stretch. In C, `split` duplicates the stream, `gblur=sigma=40` + slight darken makes the backdrop recede, `overlay` centres the sharp copy (`W/H` = background, `w/h` = foreground size).
- Gotchas: crop-fill can decapitate subjects — check headroom, or shift crop `y`. Upscaling a small source to 1080 wide adds no detail (guide 02 order still applies).

## 5. Frame-rate conversion

```bash
ffmpeg -i in.mp4 -vf "fps=30" -c:a copy out.mp4          # CFR convert (dup/drop)
ffmpeg -i in.mp4 -r 30 -c:a copy out.mp4                  # output rate (similar)
ffmpeg -i in.mp4 -vf "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1" -c:a copy out.mp4
```

- `fps=30` duplicates/drops frames to constant 30 — right for 60→30, VFR phone clips, and before `xfade`/`concat` (both want matched rates). 24/25→30 judders slightly; that is inherent without interpolation.
- `minterpolate` motion-interpolates (smooth slow-mo/conversions) but is **slow** and warps around occlusions/hands/text. Test on 2 s first. Never use it to fake frame rate on text-heavy screen recordings.

## 6. Speed change (video + audio together)

```bash
ffmpeg -i in.mp4 -filter:v "setpts=0.5*PTS" -filter:a "atempo=2.0" \
  -c:v libx264 -crf 17 -c:a aac fast2x.mp4
ffmpeg -i in.mp4 -filter:v "setpts=4.0*PTS" -filter:a "atempo=0.5,atempo=0.5" \
  -c:v libx264 -crf 17 -c:a aac slow4x.mp4
```

- `setpts=PTS/speed`: 0.5 = 2× faster, 4.0 = 4× slower. `atempo=speed` changes audio tempo without pitch shift. They must be reciprocals or lip-sync drifts.
- `atempo` range is version-dependent: older builds accept only 0.5–2.0 per instance, so **chain** instances (`atempo=0.5,atempo=0.5` = 0.25×) — chaining works on every build; current builds accept a wider single range (verify: `-h filter=atempo`).
- Gotchas: slowing below the source fps = repeated frames unless interpolated (recipe 5); AAC priming can add ~20–70 ms, so re-check exact duration with ffprobe.

## 7. Zoompan done right (still image or slow push-in)

```bash
ffmpeg -loop 1 -i photo.jpg -vf \
  "scale=2160:3840:flags=lanczos,zoompan=z='min(1+0.0015*on,1.35)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=150:s=1080x1920:fps=30,format=yuv420p" \
  -t 5 -c:v libx264 -crf 17 out.mp4
```

- **Pre-scale to at least 2× output (2160×3840) first** — zoompan crops integer pixels from its input, so zooming a 1080-wide source jitters and softens (guide 02).
- `z` = zoom expression (`on` = output frame number; here +0.15%/frame to 1.35×), `x/y` = top-left of the crop window (centred formula above), `d` = output frames per input frame (150 = 5 s at 30 fps for a still), `s` = output size, `fps` = rate.
- Gotchas: for video input use `d=1` or every frame multiplies; expressions need single quotes inside double quotes; ease the zoom (guide 22) — linear `z` looks robotic. Emphasis punch-ins and pulse variants: guides 01/03.

## 8. xfade transitions + acrossfade (offset maths)

```bash
# Clip A = 4.0s, B = 3.0s, fade 0.5s -> offset = 4.0 - 0.5 = 3.5; total = 4+3-0.5 = 6.5s
ffmpeg -i a.mp4 -i b.mp4 -filter_complex \
  "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=3.5[v];\
   [0:a][1:a]acrossfade=d=0.5[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 17 -c:a aac out.mp4
```

- `offset` = when the transition **starts, relative to the first clip's timeline** = `duration_A − duration_transition`. Chain of clips: each new offset = (sum of durations so far) − (transitions so far × duration) − duration_transition.
- `transition=` names include `fade, fadeblack, fadewhite, slideleft/right/up/down, wipeleft…, circleopen/close, dissolve, pixelize, smoothleft…` (full list: `-h filter=xfade`). Whip pan = `slideleft:duration=0.133` (4 frames @30 fps); b-roll crossfade = `fade:duration=0.066` (2 frames) — durations/choice: guide 03.
- Requirements/gotchas: both inputs same resolution, fps, pixel format, SAR and time base — normalise first (recipes 3–5) and add `format=yuv420p,fps=30` per input if unsure. Offset ≥ clip A duration = frozen/black tail. Audio does **not** crossfade automatically: pair every xfade with `acrossfade=d=<same>` (curves: `c1/c2`, default linear `tri`; `qsin` sounds smoother). Flash cut alternative: `fade=t=in:st=<T>:d=0.033:color=white` (1 frame). Glow: split + `gblur=sigma=25–35` + screen blend at 0.15–0.20 opacity (guide 03).

## 9. Text overlay: drawtext, PNG overlay, ASS burn-in

```bash
ffmpeg -i in.mp4 -vf "drawtext=fontfile=/path/font.ttf:text='Hook line':fontsize=64:\
fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.62:\
enable='between(t,0.5,3.0)'" -c:a copy out.mp4
ffmpeg -i in.mp4 -i logo.png -filter_complex "[1:v]scale=240:-1[logo];[0:v][logo]overlay=W-w-40:40:enable='gte(t,1)'[v]" \
  -map "[v]" -map 0:a -c:a copy out.mp4
ffmpeg -i in.mp4 -vf "ass=captions.ass:fontsdir=/path/fonts" -c:a copy out.mp4
ffmpeg -i in.mp4 -vf "subtitles=captions.srt:force_style='FontSize=28,Alignment=2,MarginV=320'" -c:a copy out.mp4
```

- drawtext: `x/y` expressions use `w/h` (frame) and `text_w/text_h`; `box=1: boxcolor=black@0.5:boxborderw=16` adds a pill background; `enable=` is timeline gating. Gotchas: `:` `'` `%` inside `text=` need escaping (`\:` `\'` `%%`) — use `textfile=` for anything long; no `fontfile` + no fontconfig = "Cannot find a valid font" error. Keep text inside safe zones (guide 19).
- PNG overlay: scale the overlay first, `overlay=x:y`, alpha is honoured.
- `ass=` burns styled ASS (karaoke/word highlight, guide 05) via libass; `subtitles=` accepts SRT too, `force_style` overrides style fields. Both need a build with libass; burn-in is permanent — keep a clean master.

## 10. Loudnorm two-pass (measured values, linear mode)

```bash
ffmpeg -i in.mp4 -vn -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
ffmpeg -i in.mp4 -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=<input_i>:\
measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:\
offset=<target_offset>:linear=true" -ar 48000 -c:v copy -c:a aac -b:a 192k out.mp4
```

- Pass 1 measures and prints JSON to stderr; copy `input_i/input_tp/input_lra/ input_thresh/target_offset` into pass 2's `measured_*/offset` (keep minus signs).
- `I` = integrated target LUFS (−14 single social master; TikTok measured zone −14 to −16, guide 19; filter range −70…−5, default −24), `TP` = true-peak ceiling dBTP (range −9…0), `LRA` = loudness-range target (1…50). `linear=true` = one constant gain, dynamics intact.
- Gotchas: if the needed gain would breach `TP`, or `measured_LRA > LRA`, it **silently falls back to dynamic** (compressing) mode — check `normalization_type` by adding `print_format=json` to pass 2. Dynamic mode upsamples internally, so set `-ar 48000` explicitly or output sample rate surprises you. Re-measure the output; within ±0.5 LU of target is a pass. Never loudnorm twice in a chain.

## 11. Ducking music under voice (sidechaincompress)

```bash
ffmpeg -i video.mp4 -i music.mp3 -filter_complex \
  "[1:a]volume=0.35[mus];[0:a]asplit=2[voice][key];\
   [mus][key]sidechaincompress=threshold=0.02:ratio=8:attack=5:release=300[ducked];\
   [voice][ducked]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k out.mp4
```

- First input to `sidechaincompress` is compressed (music); second is the key (voice) that triggers it — hence `asplit` so voice is also heard. `threshold` 0.00098–1 (linear, 0.02 ≈ −34 dBFS), `ratio` 1–20, `attack/release` in ms.
- Aim: music drops ~12–15 dB under speech (guide 19). Gotchas: `amix` defaults `normalize=1` in newer builds, quietly halving levels — set `normalize=0` and balance with `volume=`; `duration=first` ends with the voice; duck **before** loudnorm (recipe 10), never after. Slow release = audible pumping.

## 12. Fades, silence trim

```bash
ffmpeg -i in.mp4 -vf "fade=t=in:st=0:d=0.4,fade=t=out:st=9.6:d=0.4" \
  -af "afade=t=in:st=0:d=0.4,afade=t=out:st=9.6:d=0.4:curve=qsin" -c:v libx264 -c:a aac out.mp4
ffmpeg -i in.mp4 -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1:\
stop_periods=-1:stop_threshold=-45dB:stop_silence=0.2" -c:v copy out.mp4
```

- `fade/afade`: `t=in|out`, `st` = start seconds, `d` = duration; fade-out `st` = total duration − `d` (probe first). `color=` for video (black/white); audio `curve=` shapes the ramp (`qsin` smoother than default linear `tri`).
- `silenceremove`: trims head/tail silence below threshold, keeping `start_silence/stop_silence` seconds of breathing room. Gotchas: thresholds are amplitude (accept `dB` suffix); too high eats soft word onsets/breaths — audition; trimming audio alone desyncs video, so trim A/V together or re-time captions. Find silences first with `silencedetect=noise=-45dB:d=0.3` (prints timestamps).

## 13. Thumbnail / frame extract, contact sheet

```bash
ffmpeg -ss 2.5 -i in.mp4 -frames:v 1 -q:v 2 thumb.jpg
ffmpeg -i in.mp4 -vf "thumbnail=n=150,scale=1080:1920" -frames:v 1 thumb.jpg
ffmpeg -i in.mp4 -vf "fps=1/2,scale=270:480,tile=5x4" -frames:v 1 sheet.jpg
```

- `-ss` before `-i` + `-frames:v 1` = fast single frame; `-q:v 2` = high JPEG quality (2–5 sensible; lower is better, scale is inverted vs CRF intuition).
- `thumbnail=n=150` picks the most representative frame per 150-frame batch — good auto-cover candidate. `tile` builds a contact sheet for eyeballing a whole edit. Gotcha: pick covers by face/contrast, not frame 0 by default (guide 19).

## 14. GIF / lightweight preview

```bash
ffmpeg -ss 1 -t 3 -i in.mp4 -vf "fps=12,scale=360:-1:flags=lanczos,split[s0][s1];\
[s0]palettegen=max_colors=128[p];[s1][p]paletteuse=dither=sierra2_4a" -loop 0 prev.gif
ffmpeg -i in.mp4 -vf "scale=540:960" -c:v libx264 -preset veryfast -crf 28 \
  -c:a aac -b:a 96k preview.mp4
```

- Two-stage palette (`palettegen` → `paletteuse`) is what makes GIFs look clean; single-pass GIF = banded mush. `fps=10–15`, width 320–480, `max_colors` 64–256 (fewer = smaller). `-loop 0` = loop forever. GIF has no audio and balloons fast — for anything over ~5 s send the MP4 preview instead (half-res, CRF 28).

## 15. Batch loop (same recipe, many files)

```bash
mkdir -p out
for f in clips/*.mp4; do
  ffmpeg -nostdin -y -i "$f" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1" \
    -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k \
    -movflags +faststart "out/$(basename "${f%.*}").mp4" || echo "FAILED: $f"
done
```

- `-nostdin` stops ffmpeg eating the loop's stdin (classic batch hang); `-y` overwrites without prompting; quote `"$f"` for spaces; log failures, don't die on the first bad file. Probe-inside-loop before xfade offsets — durations vary. Windows: use PowerShell `Get-ChildItem` + `ForEach-Object`, same flags.

## 16. Hardware encoding (fast drafts/previews, not final masters)

```bash
ffmpeg -hide_banner -encoders | grep -E "nvenc|qsv|vaapi|videotoolbox|amf"
ffmpeg -i in.mp4 -c:v h264_nvenc -preset p5 -rc vbr -cq 20 -b:v 0 -c:a copy out.mp4        # NVIDIA
ffmpeg -i in.mp4 -c:v h264_qsv -global_quality 20 -preset medium -c:a copy out.mp4          # Intel
ffmpeg -vaapi_device /dev/dri/renderD128 -i in.mp4 -vf "format=nv12,hwupload" \
  -c:v h264_vaapi -qp 20 -c:a copy out.mp4                                                  # Linux VAAPI
ffmpeg -i in.mp4 -c:v h264_videotoolbox -b:v 12M -c:a copy out.mp4                           # macOS
```

- Encoder listed ≠ hardware present; first real encode proves it. Quality knobs are vendor-specific and **not** CRF-equivalent: NVENC `-cq` (with `-rc vbr -b:v 0`), QSV `-global_quality`, VAAPI `-qp`, VideoToolbox `-b:v` (or `-q:v 1–100` on Apple silicon), AMF `-qp_i/-qp_p`. Presets: NVENC `p1` fastest → `p7` slowest/best.
- Trade-off: hardware encoders are much faster but typically worse quality per bit than libx264 `slow` — use for previews/proxies/long renders, software for the upload master. Gotchas: CPU filters + `-hwaccel_output_format` frames mismatch (drop the hwaccel output format or use GPU filters); VAAPI needs `hwupload`; driver too old = "No NVENC capable devices found" class errors.

## 17. Error diagnosis

| Error (essence) | Cause | Fix |
|---|---|---|
| `width/height not divisible by 2` | Odd dimension, yuv420p | `scale=…:-2`, crop/pad to even |
| `Filtering and streamcopy cannot be used together` | `-vf`/`-af` with `-c copy` | Re-encode that stream, or drop filter |
| `matches no streams` / `Stream map … matches no streams` | `-map` index/label wrong, no audio track | Probe streams; add `?` (`-map 0:a?`) or silence |
| `Invalid argument` on xfade | Inputs differ in size/fps/format/SAR, offset too big | Normalise inputs; offset = durA − transition |
| `Conversion failed!` + timestamp warnings | VFR input, broken timestamps | `fps=30` + `setpts=N/(30*TB)`; re-encode, not copy |
| `Unknown encoder 'libx264'` / `Unknown filter` | Build lacks lib / filter | Check `-encoders`/`-filters`; install full build |
| `Cannot find a valid font` (drawtext) | No fontfile/fontconfig | Pass `fontfile=/path/font.ttf` |
| `Error parsing filtergraph` / option not found | Unescaped `:` `'` `,` in text/paths | Escape, or `textfile=`; quote the whole graph |
| Output has no audio / audio ends early | `-shortest`, `amix duration`, missing map | Map explicitly; check durations with ffprobe |
| `moov atom not found` | Truncated file / faststart on pipe | Re-export to file; source is corrupt if input |
| Loudnorm output still off target | Dynamic fallback, measured values stale | Check `normalization_type`; re-measure pass 1 |
| `No NVENC capable devices found` | GPU/driver/build mismatch | Update driver; verify `-h encoder=h264_nvenc` |

Debugging habit: re-run with `-hide_banner` removed and read the **first** error, not the last; test the filtergraph on `-t 2` seconds before a full render; add `-vf "…,showinfo"` / `-af "…,astats"` only when diagnosing, remove for delivery.

## References

- FFmpeg filters documentation (xfade offset, zoompan, loudnorm, atempo, sidechaincompress, silenceremove, palettegen/use options): https://roundup.ffmpeg.org/ffmpeg-filters.html
- FFmpeg FAQ — concatenating: filter vs demuxer vs protocol: https://ffmpeg.org/faq.html
- Hardware encoders by vendor, quality trade-off vs software: https://ffmpeg.eu/guides/gpu-encoding/
- Local build verification (FFmpeg 9.1): `ffmpeg -h filter=<name>` option ranges quoted above (atempo, loudnorm I/TP/LRA, sidechaincompress, xfade transitions).

## Confidence

- Knows: option names/ranges verified against the filters documentation and the local FFmpeg 9.1 `-h filter=` output; deep-guide cross-links checked against guides 01/02/03/19/21 so this file adds commands, not duplicated theory.
- Can execute: every recipe is a standard, documented pattern with explicit flags.
- Tested this session (synthetic clips): blurred-background fill to exactly 1080×1920; xfade+acrossfade offset maths (4 s + 3 s − 0.5 s = 6.5 s output); 2× setpts/atempo; palette GIF; loudnorm pass-1 JSON measurement.
- Not run this session: drawtext/ASS burn-in (font/libass dependent), hardware encoders (no GPU in this environment), silenceremove thresholds, minterpolate quality, batch loop on real folders — documented/standard, verify on first use. Platform loudness/safe-zone targets are inherited from guide 19, not re-verified.
