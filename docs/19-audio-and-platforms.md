# 19 · Audio Engineering & Platform Cheat Sheets

> Rewritten 2027-01-02 (bulk study). Evidence labels: **[OFFICIAL]** platform/standard documentation · **[MEASURED]** dated independent measurement · **[PRACTICE]** professional starting point, verify by ear/meter · **[UNVERIFIED]** folklore or single-source claim, do not cite as fact · **[CORRECTION]** supersedes an earlier claim in this guide. Craft depth: [34-sound-editing.md](34-sound-editing.md), [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md). Colour/platform evidence: [42-colour-sound-platforms.md](42-colour-sound-platforms.md). FFmpeg cookbook: [16-ffmpeg-recipes.md](16-ffmpeg-recipes.md). Safe zones/typography: [46-social-formats-typography-marketing.md](46-social-formats-typography-marketing.md).

## 1. Principles

1. **One clean master beats three platform guesses.** A single 1080×1920, 30 fps, H.264 High, yuv420p, Rec.709 SDR, AAC 48 kHz file at about −14 LUFS integrated / ≤−1 dBTP is the safest cross-platform deliverable [PRACTICE]. Platform variants change safe-zone layout, cover, caption and audio licensing — rarely the loudness target.
2. **Loudness is a delivery measurement, not a quality score.** Where normalisation applies, mastering louder than the reference only loses dynamics; mastering quieter is not reliably turned up [MEASURED, YouTube; PRACTICE elsewhere].
3. **Intelligibility before loudness.** Speech must survive a phone speaker at low volume in a noisy room. Protect consonants first, then set overall level (see [34-sound-editing.md](34-sound-editing.md) §1).
4. **Never normalise by ear.** Consequence: every upload sits at a different volume next to its neighbours in the feed, and the thumb keeps scrolling.
5. **Design sound-on, legible muted.** First frame + on-screen text carry the premise silently; audio rewards the unmute in the first second. The "85% watch muted" figure is a 2016 Facebook-content statistic, not a 2027 Reels/TikTok/Shorts fact [MEASURED — myth audit in 42].
6. **Upload the cleanest source, expect a transcode.** Every platform re-encodes to multiple renditions; your job is a correctly tagged source that wastes no bits on noise, grain, oversharpening or wrong colour tags [OFFICIAL/MEASURED, 42].

## 2. Terminology

| Term | Meaning | Why it matters |
|---|---|---|
| LUFS / LKFS | Loudness Units relative to Full Scale, ITU-R BS.1770 K-weighted, gated average over the whole programme | The number platforms compare; same unit, two names [OFFICIAL] |
| Integrated loudness | One gated number for the whole file | On a 15–30 s clip it is dominated by the loudest section; a loud intro can hide buried dialogue [PRACTICE] |
| Short-term loudness | ~3 s sliding window | What the listener judges in the hook; check it separately from integrated |
| Momentary loudness | 400 ms window | Catches single shouts/impacts the integrated number smooths away |
| True peak (dBTP) | Oversampled estimate of inter-sample peaks | Always ≥ sample peak; lossy AAC/Opus re-encode can raise peaks ~0.5–1.5 dB [PRACTICE] |
| LRA | Loudness Range, spread of loudness over time (LU) | High LRA on short-form = quiet parts vanish on a phone |
| PLR / PSR | Peak-to-loudness / peak-to-short-term ratio | PLR ~8–13 dB is a sane short-form density zone [PRACTICE, vendor-measured] |
| Ducking | Lowering music while voice plays, by hand or sidechain | Total separation = starting level + duck depth + EQ carving, not one knob |
| Sidechain / key | Signal that triggers a compressor on another signal | Duck depth depends on key level above threshold, not the ratio headline |
| Normalisation | Playback gain adjustment toward a reference loudness | Removes loudness advantage; does not repair clipping or a bad mix |
| Safe zone | Frame area free of platform UI overlays | Text outside it is covered, whatever the editor preview showed |
| xHE-AAC | Extended HE-AAC with loudness/dynamic-range metadata | Instagram's environment-adaptive playback path; no single fixed target follows from it [42] |

## 3. Loudness: what is actually known (Jan 2027)

**[CORRECTION]** The previous version of this guide listed "TikTok −16 LUFS" in a spec table as if TikTok published it. It does not. No official Instagram or TikTok loudness specification was found in this study, in [34-sound-editing.md](34-sound-editing.md), or in [42-colour-sound-platforms.md](42-colour-sound-platforms.md). The honest picture is dated measurements that disagree — because they measure different things:

| Platform | Claim | Evidence and date | Status |
|---|---|---|---|
| YouTube | Reference ≈ −14 LUFS; louder turned down, quieter **not** turned up | Player "Stats for nerds" content-loudness/target readings; 26 public videos read 20 Oct 2026 matched loudness − (−14) within 0.02 dB; independent checks Sep–Dec 2026 agree | [MEASURED] consistent; YouTube Help publishes no figure |
| YouTube | Stable volume / Voice boost may further reshape dynamics for viewers | YouTube Help, "Video & audio quality enhancements" (read Jan 2027); creator opt-out in Studio for future uploads | [OFFICIAL] |
| Instagram | No fixed target; xHE-AAC environment-adaptive playback | Meta engineering material summarised in [42-colour-sound-platforms.md](42-colour-sound-platforms.md) | [OFFICIAL-adjacent] no creator-facing number |
| TikTok | Effective zone −14 to −16 LUFS integrated, −1 dBTP | Mastering-vendor testing (JSM Loudness, updated ~Sep 2026; MagicMaster, Nov 2026) | [MEASURED/vendor] reverse-engineered, method not published |
| TikTok | CapCut's TikTok loudness preset aims at −12 LUFS (YouTube preset −14) | Menu check 23 Dec 2026 (Splycer) | [MEASURED] an editor preset, not a TikTok spec |
| TikTok | In-app recordings averaged −16 LUFS (iPhone) vs −13 LUFS (Android), ~12 kHz low-pass, frequent mono downmix | Univ. of Denver thesis, 2 Dec 2025 | [MEASURED] describes capture/transcode, **not** a normalisation target |
| TikTok/Reels/Shorts | 21 of 24 published creator clips measured quieter than −15 LUFS, median −20 LUFS | Splycer measurement, 23 Dec 2026 | [MEASURED] describes what creators upload, not what platforms demand |

Reading the disagreement: −16 appears as an iPhone-recording average and as the quiet end of a vendor zone; −12 appears as one editor's preset; −14 is the only figure with a player-visible reference behind it (YouTube). None of these is a TikTok specification.

### Decision table: what to master to

| Situation | Target | True peak | Notes |
|---|---|---|---|
| One master for Reels + TikTok + Shorts | **−14 LUFS integrated** | ≤ −1 dBTP | Default. Sits at YouTube's reference; inside every measured TikTok/IG zone [PRACTICE] |
| Speech-led, calm/mood piece | −14 to −16 LUFS | ≤ −1 dBTP | A clean −15 voice beats a distorted −13; check short-term dialogue level, not only integrated |
| Music-led, dense hook | −14 LUFS, short-term peaks ≈ −11 to −9 LUFS | ≤ −1 dBTP | PLR 8–13; louder integrated buys nothing where normalisation applies |
| Loud/bass-heavy master | −14 LUFS | ≤ −2 dBTP | Extra headroom for lossy re-encode peak growth |
| Podcast/long-form audio reuse | −16 LUFS | ≤ −1 dBTP | Apple Podcasts recommendation [OFFICIAL]; do not reuse this number as a "TikTok spec" |
| Broadcast delivery | −23 LUFS (EBU R128) / −24 LKFS (ATSC A/85) | ≤ −1 / −2 dBTP | Only when a broadcaster asks; far too quiet for feeds [OFFICIAL] |

## 4. Workflow: two-pass loudnorm (measure, then apply)

```bash
# Pass 1 — measure only, writes nothing; JSON lands on stderr
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -

# Pass 2 — feed the measured values back; linear=true = one constant gain
ffmpeg -i in.mp4 -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true,aresample=48000" \
  -c:v copy -c:a aac -b:a 192k out.mp4

# Verify the encoded file with a different meter — never trust the command
ffmpeg -hide_banner -i out.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 20
```

Rules that make this work [OFFICIAL FFmpeg docs + PRACTICE]:

- `loudnorm` defaults (I=−24, TP=−2, LRA=7) are broadcast values. Always set I/TP/LRA explicitly.
- Linear mode is silently dropped to dynamic mode if the required gain would breach the TP ceiling or the LRA target is below the measured range. Read the `normalization_type` in pass-2 output; "dynamic" means your dynamics were reshaped — decide if you accept that or lower the target / limit peaks first.
- `loudnorm` upsamples internally (192 kHz dynamic path); append `aresample=48000` so the deliverable is 48 kHz, matching platform audio expectations.
- Worked example: a file at −19.5 LUFS / −3.0 dBTP needs +5.5 dB to reach −14, putting true peak at +2.5 dBTP — impossible linearly. Limit/compress ~4.5 dB of peaks first, or accept a quieter, cleaner master.
- Normalise **last**, after every balance-changing step (ducking, SFX, fades). Normalising clips individually then mixing re-clips the sum.

## 5. Auto-ducking music under voice

Target **total separation of roughly 12–18 dB** between dialogue and music while speaking on short-form, recovering in gaps [PRACTICE; film score 3–6 dB, podcast bed 6–10 dB — context table in 34 §11]. If music already starts 12 dB under the voice, ducking another 15 dB buries it.

```bash
ffmpeg -i video.mp4 -i music.mp3 -filter_complex \
"[1:a]volume=0.35[mus];[0:a]asplit=2[voice][key];[mus][key]sidechaincompress=threshold=0.02:ratio=8:attack=5:release=300[ducked];[voice][ducked]amix=inputs=2:duration=first[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k out.mp4
```

- Attack 5–50 ms (music gone before the first syllable), release 200–500 ms. Release under ~100 ms pumps in word gaps; ~1000 ms leaves a hollow hole after speech [PRACTICE].
- Ratio 4:1–8:1 for assertive ducking; set threshold from the actual voice level. Measured locally (34 §11): a key ~10 dB over threshold at ratio 8 ducked the stem 8.3 dB — quote duck depth in measured dB, never as a ratio.
- Filter the key toward the speech band so breaths and rumble do not duck the music. Never duck ambience/effects with the music or the whole world pumps per line.
- Hand-ridden automation beats pure sidechain at featured moments (drop, reveal, punchline): duck deeper on the line, let music breathe in the pause.

## 6. SFX timing rules

| Moment | SFX | Timing | Consequence if missing/late |
|---|---|---|---|
| Whip pan | Whoosh | Starts ~2 frames before cut | Cut feels like a glitch |
| Hook payoff / reveal | Impact / boom | Exactly on the reveal frame | Payoff lands soft |
| Chapter / card pop | Soft pop or click | On pop frame | Motion feels weightless |
| Checkmark / list item | Ding | On each stamp | List feels like a slide |
| Zoom punch | Riser (short) | During the ~4-frame punch | Zoom reads as crop error |

- SFX sit under voice, never over it (roughly −18 to −24 dB relative as a starting point). Consequence: viewers mute you.
- One SFX family per video. Consequence of mixing families: meme-compilation energy, no sonic identity.
- Silence before a hit is an effect: pull score out 0.5–1.5 s before a reveal line, keep one micro-sound (room tone, breath) so playback does not read as frozen [PRACTICE, 34 §12].

## 7. Platform cheat sheets (1080×1920 everywhere)

### Shared file spec

| Item | Value | Status |
|---|---|---|
| Frame | 1080×1920 (9:16), 30 fps (match source; 60 only if shot/needed) | [PRACTICE] |
| Video | H.264 High, yuv420p, Rec.709 SDR tags, faststart MP4 | [OFFICIAL YouTube; PRACTICE IG/TikTok] |
| Video bitrate | YouTube recommends 8 Mbps at 1080p30 SDR, 12 Mbps at 48–60 fps, no cap; IG/TikTok publish no served-bitrate table — 10–20 Mbps VBR upload is a practitioner start | [OFFICIAL YT; PRACTICE others, 42] |
| Audio | AAC-LC, 48 kHz, stereo; YouTube recommends 384 kbps stereo / 128 kbps mono; 192 kbps is a sane social floor | [OFFICIAL YT; PRACTICE others] |
| Loudness | ≈ −14 LUFS, ≤ −1 dBTP (Section 3) | [MEASURED/PRACTICE] |
| Length for discovery | Reels ≤ 3 min recommended to new audiences (up to 20 min recordable); Shorts ≤ 3 min square/vertical; TikTok web upload ≥720×1280 | [OFFICIAL help pages, read Dec 2026–Jan 2027] |

### Instagram Reels

- Safe zone (strict, design to this): Meta Ads Guide percentages — top 14% (**269 px**), bottom 35% (**672 px**), sides 6% (**65 px**) free of essential text/logos on 1080×1920, leaving a ~950×979 px box, y 269–1248 [OFFICIAL ads guidance, applied to organic as PRACTICE; guide 46]. Disclaimer ads: bottom 40% (768 px). Organic UI is usually less strict, but long captions and the right action rail still bite.
- Help Centre floor: aspect 1.91:1 to 9:16, at least 720 px, at least 30 fps; cover recommended 420×654 px (1:1.55) — keep cover face/words inside the centre crop that survives grid/profile crops [OFFICIAL, read Dec 2026].
- Turn on **Upload at highest quality** (Profile → Menu → Media quality). It prevents client/data-saver reduction; it does not stop server transcoding [OFFICIAL/PRACTICE, 42].
- Loop: end frame/beat flows into the first; cover frame is a chosen face/contrast frame, not frame 0 by default.
- Audio added from Instagram's library inside Instagram/Edits keeps its audio-page tagging; the same song baked into an export does not (licensing + discovery consequences, guide 23).

### TikTok

- No published organic loudness or bitrate spec (Section 3). Practitioner upload: 1080×1920 H.264 30 fps, ~8–12 Mbps (12–16 for 60 fps/heavy motion), AAC 48 kHz [PRACTICE, 42].
- Safe zone: no official pixel spec found. Working margins ≈ 240 px top, ≈ 660 px bottom, ≈ 120 px sides, wider right rail lower down — treat as [PRACTICE] and verify in-app per device/language; older "~200/~300 px" figures in this guide were too optimistic for caption + rail overlap **[CORRECTION]**.
- Auto-captions: large bold sans, 4–6 words per line, centre-lower third but inside the safe box; correct names/numbers by hand (guide 05).
- First second decides on cold audiences; do not spend it on a logo or a fade-in.

### YouTube Shorts

- A Short is square/vertical and ≤ 3 min [OFFICIAL]. Same encoding table as long-form: 1080p SDR 8 Mbps at 24–30 fps, 12 Mbps at 48–60 fps; AAC-LC/Opus 48 kHz, 384 kbps stereo [OFFICIAL].
- Loudness reference ≈ −14 LUFS, turn-down only (Section 3). Check your own upload in Stats for nerds (desktop) instead of guessing.
- Safe zone: keep text centre; bottom title block + right rail overlap more than Reels. Design to the strict box above and preview in-app.
- Thumbnail/cover: make one frame thumbnail-worthy (face + ≤3-word text); no end screens on Shorts — loop or hard CTA instead. Dead last 2 s = swipe.

## 8. Decision table: one file or per-platform variants?

| Difference | One master OK? | Variant needed when… |
|---|---|---|
| Loudness | Yes, −14/−1 | Never for TikTok "−16" folklore; only for broadcast/podcast deliverables |
| Safe-zone layout | Yes if designed to strict box | Caption block must sit lower for one platform's UI; hook text collides with a rail |
| Music | No — licensing differs | Track added from IG library must be re-added natively per platform, or replaced with royalty-free/original |
| Cover/thumbnail | Mostly | Grid crop (IG) vs Shorts frame vs TikTok cover emphasise different areas |
| Caption style | Mostly | Bilingual captions or platform auto-caption language support differs (guides 05, 23) |
| Watermark/logo | Never bake one in | A file downloaded from another app carries its logo + a second compression generation — re-export clean |

## 9. Common mistakes

- **Quoting folklore as specification**: exact IG/TikTok bitrate caps, "TikTok = −16 LUFS", trend multipliers. If no primary source exists, label it [UNVERIFIED] and master to the measured-safe centre.
- **Peak-normalising instead of loudness-normalising**: a −29 LUFS voice with one −0.3 dBTP spike cannot be "turned up"; it needs compression/limiting, then gain [MEASURED example, Dec 2026].
- **Normalising voice and music separately**, then summing into clipping.
- **0 dBFS peaks with no true-peak headroom** before AAC re-encode.
- **Music at full volume under speech**, or ducking so deep the bed disappears and pumps.
- **Bass that only exists below ~150 Hz**: phone speakers reproduce little of it; give bass harmonics/mid-bass presence instead of boosting sub (34 §14).
- **Stereo widening that cancels in mono** (Haas delays 10–25 ms comb-filter when summed). Mono-check every mix.
- **Text under UI / over faces**, judged only in the editor preview at full screen.
- **Posting the identical downloaded file everywhere**, watermark and all (Section 10).
- **Accidental HDR** (iPhone Dolby Vision) into an SDR workflow: washed or blown tone-mapping on some platforms. Decide HDR deliberately or convert to SDR Rec.709 and approve that version [42].

## 10. Red flags — recommendation eligibility

Stated as platform policy where documented; treat the rest as risk, not certainty:

- **Watermarks/logos from other platforms**: Instagram says reels with borders, logos or watermarks may be shown less often [OFFICIAL ranking/help material, read Dec 2026]; TikTok's originality policy (updated Sep 2026) lists another's visible watermark/logo as unoriginal, removable from For You [OFFICIAL-adjacent reporting].
- **Unoriginal/reused content**: since 30 Apr 2026 Instagram accounts mainly posting others' content lose recommendation eligibility, assessed over a rolling 30 days; a border, watermark, subtitles or credit do not make a repost original [OFFICIAL reporting]. TikTok: copied/repurposed without creative edits may leave For You. YouTube Shorts prioritises original over re-uploads (Oct 2026 reporting) — verify current Help text before relying on dates.
- **Unlabelled realistic AI**: from 2 Dec 2026 Meta makes unlabelled photorealistic AI images/video and realistic-sounding audio ineligible for recommendations until labelled or review succeeds; minor edits and clearly stylised work are exempt [OFFICIAL reporting, Dec 2026]. Label AI info when posting.
- **Copyrighted audio baked into the export** outside each platform's library/licence, especially on business accounts with restricted libraries.
- **Engagement-bait text** ("comment YES", "tag 3 friends"): [PRACTICE] risk to trust and possibly distribution; no exact penalty is published — do not claim one.
- **Loudness far off target, blurry/low-resolution upload, mostly-text frames**: documented as shown-less-often categories on Instagram [OFFICIAL-adjacent]; fix the file, not the caption.

## 11. Advanced techniques

- **Short-term hook check**: measure the first 3 s separately. Integrated −14 with a −20 LUFS opening still sounds quiet where the swipe decision happens; aim for speech/hook short-term within ~3 LU of the integrated figure [PRACTICE].
- **Dialogue anchor check**: measure a speech-only section; if dialogue sits >3 LU below integrated because music/impacts dominate, the mix — not the normaliser — is wrong.
- **True-peak limiter last**, ceiling −1 dBTP (−2 for loud/bass-heavy), then re-measure the **encoded** file, not the session.
- **Private test upload per platform**: one chart clip (face, sky gradient, dark room, saturated clothing, white text, yellow highlight, fine pattern) compared as served; log what each transcode did (42).
- **Log local evidence**: audio source, trend age, reuse count, hook type, completion, sends/reach, audio-page taps. Local data beats generic multipliers (guides 29, 46).
- **Loop engineering**: match last/first frame composition and beat phase; a level jump or chopped reverb tail at the loop point breaks rewatch even when the picture loops.

## 12. References (accessed Jan 2027 unless dated)

- YouTube Help, "Recommended upload encoding settings": https://support.google.com/youtube/answer/1722171?hl=en-GB
- YouTube Help, "Video & audio quality enhancements" (Stable volume): https://support.google.com/youtube/answer/16619284
- YouTube Help, upload/Shorts ≤3 min: https://support.google.com/youtube/answer/57407?co=GENIE.Platform=Android&oco=0#zippy=,how-many-videos-you-can-upload-per-day
- Instagram Help Centre (reel size/aspect): https://help.instagram.com/1094465748891793
- Instagram ranking explainer: https://about.instagram.com/blog/announcements/instagram-ranking-explained
- Meta Ads Guide safe-zone percentages, summarised with pixel maths: https://www.solidlabs.com/social-safe-zones
- YouTube loudness measurements: https://www.markstudios.com/tools/lufs-meter · https://umbrellacreators.com/blog/how-to-normalize-audio-for-youtube
- TikTok loudness disagreement: https://jsm-loudness.com/articles/tiktok-loudness · https://magicmaster.pro/blog/tiktok-mastering-loudness · https://www.splycerai.com/fix/video-too-quiet · https://digital.auraria.edu/works/publication-dissertation/hws4c-yw668
- FFmpeg loudnorm behaviour: https://reelsdk.com/guides/ffmpeg-loudnorm · https://www.charj.it/blog/ffmpeg-loudness-normalization
- Platform comparison from help pages (Nov 2026): https://www.whattoupload.com/blog/instagram-reels-vs-tiktok-vs-youtube-shorts

## 13. Confidence

- **Knows**: BS.1770 measurement shape; YouTube ≈−14 turn-down-only behaviour [MEASURED, replicated]; no published IG/TikTok loudness spec found; Meta safe-zone percentages and pixel conversion; YouTube encoding table; watermark/originality/AI-label eligibility direction.
- **Can execute**: two-pass loudnorm with linear/dynamic check, sidechain ducking to a measured depth, SFX timing table, strict-box layout, per-platform variant decision.
- **Tested**: ducking depth maths and loudnorm recipes verified locally in [34-sound-editing.md](34-sound-editing.md) (FFmpeg 9.1, 2027-01-02). Platform served quality, TikTok normalisation behaviour and exact UI overlays are **not** tested here — verify with a private upload and in-app preview on the target device/account before teaching them as fact.
