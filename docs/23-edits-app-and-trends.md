# 23 · Instagram Edits App + Trending Audio/Effects/Transitions

> Rewritten 2027-01-02 (bulk study). Evidence labels: **[OFFICIAL]** Meta/platform documentation or launch posts · **[REPORTED]** reputable press/creator-guide reporting of official material, check in app · **[PRACTICE]** professional starting point · **[UNVERIFIED]** single-source, stale or method-free claim · **[CORRECTION]** supersedes an earlier claim here. Edits ships weekly and rolls out by region/account/version: every feature below is "verify in your installed app". Companions: [21-mobile-before-after-pipeline.md](21-mobile-before-after-pipeline.md), [19-audio-and-platforms.md](19-audio-and-platforms.md), [46-social-formats-typography-marketing.md](46-social-formats-typography-marketing.md), [29-hashtags-and-caption-seo.md](29-hashtags-and-caption-seo.md), [05-captions.md](05-captions.md).

## 1. Principles

1. **Edits' edge is native integration, not magic reach.** Licensed audio with audio-page tagging, templates, insights (including skip rate) and no watermark — in one free app. Editing in Edits does not by itself confer distribution; a clean export from any editor is the requirement [REPORTED, guide 46].
2. **Trends are perishable inventory.** A trending-audio list is a dated snapshot with a half-life of days. Teach and use the verification method (Section 6), never a memorised song list.
3. **Watch the reference before rendering the trend.** Frame-by-frame mechanics — direction, timing, text position, loop point — before building anything. Text research alone gets mechanics wrong.
4. **Captions and audio are ranking-relevant behaviour**, not decoration: watch time, sends/reach and audio-page taps are the signals audio influences [42]. Design sound-on, legible muted.
5. **Licence follows the destination.** A track added from Instagram's library is licensed for Instagram use; baking it into an export for TikTok/Shorts is a different legal situation. Re-add natively per platform or use royalty-free/original audio.

## 2. Terminology

| Term | Meaning |
|---|---|
| Ideas tab | Saved reels/sounds/collections + sticky notes/storyboards inside Edits |
| Inspiration tab | Trend/template feed; "Use template" fills a template with your clips |
| Kit | Saved combination of colour/text/caption/audio styles for reuse [REPORTED Oct 2026] |
| Cutout | AI background removal from a clip/image, placeable over any layer |
| Restyle | AI look transformation of footage from a prompt/preset; generation limits and country availability may apply |
| Volume ducking | Music automatically dips under voiceover/speech |
| Voice enhance | Noise reduction + levelling for phone-recorded voice |
| Bilingual captions | Spoken-language captions plus a translated second line, burned in together |
| Skip rate | Share of viewers who skip early; the hook verdict in Insights |
| Audio page | The page listing every reel using a sound; discovery surface + format signal |
| Trending arrow (↗) | Reported climbing marker next to an audio name in-app [UNVERIFIED in Meta help — treat as a hint] |
| Trial Reel | Reel shown first to non-followers; publishable from Edits desktop [REPORTED] |

## 3. Edits app: state as of Jan 2027

- Launched **22 Apr 2025**, free, iOS/Android, sign in with Instagram [OFFICIAL]. **Desktop version for macOS (Apple silicon, M1 or later) launched 5 Nov 2026** — multi-track timeline, keyframes, audio waveforms, colour wheels/curves/log conversions, imported LUTs and fonts, keyboard shortcuts, direct publish including Trial Reels, 4K watermark-free export; no Windows version [OFFICIAL launch post via press]. **[CORRECTION]** The previous version described Edits as phone-only.
- Five mobile tabs: **Ideas** (notes, saved reels/sounds/collections, storyboards), **Inspiration** (trends/templates), **Projects**, **Camera**, **Insights** (7/30-day numbers, per-reel skip rate, comment summaries — check skip rate first, it is the hook verdict) [REPORTED].
- Timeline: every clip/image/text/sound/caption is a layer; split, trim, reorder, speed, colour, replace, slip, duplicate, delete; frame-level precision claimed [REPORTED]. Project versions, alignment guides for text/stickers, templates with overlays and locked clips added Aug 2026 [REPORTED].
- Text: 200+ fonts added Dec 2026 (some guides report 250+ total), 50+ text animations, safe-zone guides [REPORTED Dec 2026]. Captions: 30+ styles, multi-language, bulk typo/timing editor, punctuation/title-case/profanity controls [REPORTED].
- **[CORRECTION] Bilingual captions shipped Jul 2026** — 15 languages including Hindi, Gujarati, Bengali, Kannada, English, Spanish, Portuguese, Korean, Japanese, French, German, Indonesian, Russian, Italian, Thai [REPORTED from Meta's Edits blog]. The previous version said "still on roadmap"; that is stale. Lyrics captions from a chosen music track were added in the same period [REPORTED].
- Links overlays (tappable pointers to reels/accounts that allow reuse) work only when exporting directly from Edits to Instagram [REPORTED from Help Centre].
- Colour: filter presets, Adjust, white balance, HSL, colour wheels, curves [REPORTED]. **LUT import is documented for desktop**; mobile LUT import via "Labs" was claimed in the previous version and remains **[UNVERIFIED]** — check your build before planning a log workflow on the phone.
- Speed curves: still **not confirmed shipped** on mobile as of Dec 2026 guides [UNVERIFIED]. Plan velocity ramps in CapCut/FFmpeg (guide 21) until you see the curve editor in your app.
- **December 2026 additions [REPORTED, re-verified 2027-01-02]:** four aspect ratios (9:16, 3:4, 1:1, 16:9) from 17 Dec, 20 restyle effects, 200+ fonts, custom caption rules/styles + personal caption dictionary, carousel frames, animated doodles, smooth slow motion; **Edits Cloud** 10 GB free project storage (same-platform sync) and **Edits Plus** $4.99/mo (200 GB, higher AI limits, US-only at launch; core tools stay free); iOS **Check copyright** before posting (5 checks/day). Subject tracking on Android was only a test in Dec 2026 — do not plan around it.
- Export: up to **4K at 60 fps, HDR selectable**, no watermark [REPORTED from official guide]; iOS exports up to 15 minutes [REPORTED]. Share direct to Instagram/Facebook or save to camera roll.

## 4. Step-by-step workflows (mobile, verify labels in app)

### Keyframes (zoom/position on clips, text, overlays, cutouts)
1. Select the layer → move playhead to animation start → tap the diamond-with-plus to add a keyframe.
2. Move playhead to the end → pinch to zoom / drag to reposition → second keyframe auto-creates.
3. Slow push-in on a still: 100% → 110–115% over the full clip. Keep the move ≤15% or it reads as a zoom effect, not cinema [PRACTICE].
4. Zoom punch: two keyframes ~4 frames apart, 100% → ~112% on the beat, hold, release.

### Auto captions (including bilingual)
1. Finish cutting first — moving clips after generating desyncs captions. Mute clips whose audio should not be captioned.
2. Deselect all (project-level tools appear) → **Captions** → choose spoken language/style → **Generate captions**. Generation may run in the background on recent versions; keep editing.
3. Bilingual: **Captions → Bilingual captions →** pick secondary language (15 supported, Section 3) → **Generate captions**. Two lines take twice the room: shorten lines, keep the second line off faces and out of the safe-zone margins.
4. Open the bulk editor; fix names, numbers, slang and Hinglish/code-switched words by hand. Restyle font/colour/position; save as a Kit/preset.
5. Play through once sound-on, once muted, at phone size. Caption craft: [05-captions.md](05-captions.md).

### Green screen / cutout
- While recording: Camera → Green screen → Change background → pick photo/video → pinch to frame subject and background separately.
- After recording: select clip → **Cutout** → background removed → place subject over any layer below. Check hair/edge flicker at full screen before export.

### Teleprompter
Camera → Teleprompter → paste script → set scroll speed + text size → drag/resize the box near the lens so eyes stay on camera. Best for 10–15 s spoken hooks; also reported for voiceover. Practise once — reading eyes are visible.

### Camera
- Quality setting: HD/2K/4K, 30/60 fps, dynamic range (SDR/HDR) selectable [REPORTED]. Default to 30 fps SDR unless slow-motion/HDR is deliberate (guides 19, 21).
- Record speed options (slow/fast), timer/countdown, retouch, filters, flash/screen-light as face light.
- Add audio before filming and it plays while recording — the lip-sync/dance workflow. Wear one earbud so the track does not bleed into the take if clean voice matters.

### Audio
1. Audio tab → licensed + royalty-free library, sound effects, imported audio, voice effects [REPORTED].
2. Voiceover records straight onto the timeline; **Voice enhance** cleans phone-recorded voice (start moderate — over-processing goes thin/watery/lispy).
3. **Volume ducking ON** dips music under speech automatically [REPORTED]; still check total separation by ear (music ~12–18 dB under dialogue while speaking, guide 19 §5). No documented LUFS meter — measure the export externally.
4. **Beats** adds beat markers for cut placement [REPORTED]; cut on downbeats/phrase starts, not every marker.

### Effects and Restyle
- Object/person-targeted AI effects (reported names include Scribble, Outline, Glitter), object blur, outfit tagging; regular effects: flicker, blur/pixelate, camera pan, cinema zoom, shake, reverse, speed slider; in/out animation effects added Aug 2026, initially iOS-only [REPORTED].
- **Restyle** transforms the look with AI (render time and generation limits vary; country availability may apply). Check for any AI watermark, and set the **AI-info label** on the post — from 2 Dec 2026 unlabelled realistic AI can lose recommendation eligibility (guide 19 §10).
- Wait for AI effects to finish rendering before export, or they may be missing from the file.

### Export
1. Tap the quality control next to **Export** (some versions show **Next**).
2. Default choice: **1080×1920 (or 2K), 30 fps, SDR** for most reels — Instagram recompresses regardless; 4K only from a true 4K detailed source; 60 fps only if shot/needed; HDR only deliberate and SDR-checked [PRACTICE].
3. Destination: **Instagram** (keeps audio tagging, Links overlays, insights) or **Download** (clean file for other platforms — re-check music licence first).
4. Preview the exported/shared result in Instagram full-screen before announcing it anywhere.

## 5. Decision table: Edits vs CapCut vs FFmpeg

| Job | Pick | Why |
|---|---|---|
| Reel with library audio + captions + insights | Edits | Native tagging, bilingual captions, skip rate, no watermark |
| Talking-head hook, teleprompter, green screen | Edits | Capture and edit in one app |
| Template/effect-heavy edit, speed curves | CapCut (if available in your region) | Deeper template/effect library; curve editor |
| Exact loudness, batch variants, repair/upscale | FFmpeg | Measured specs, scriptable (guides 16, 19, 21) |
| Desktop multitrack with LUTs/fonts | Edits for Mac (Apple silicon) or CapCut desktop | Edits adds native publish/Trial Reels; CapCut covers Windows |
| Cross-posting one edit everywhere | Any editor → clean master | Re-add music natively per platform; never post a watermarked download |

## 6. Trending audio: dated snapshot + verification method

**Honest status, 2 Jan 2027:** current trends cannot be verified from secondary sources alone, because the sources disagree in method and count. Examples from the same week: Virlo's sample ranked "Kangana Tera Ni" (Abeer Arora) first with only **76 new reels in 7 days** to 1 Jan 2027 — a small tracked sample, not platform totals; TrendRundown's 1 Jan list led with "Coming Up Roses", "I'm With You", "Time", "Back in Black" (counts from other trackers, e.g. ~549k reels for "Time" on 29 Dec, ~234k for "Human Nature" in December); a chart archive for 1 Jan led with seasonal tracks ("Snowman", "December Magic", "Last Christmas") that decay immediately after New Year. **[UNVERIFIED as a ranking]** — three methods, three answers. The previous version's song list (28 Dec 2026–1 Jan 2027) is therefore retired as guidance; seasonal/New Year audio should be assumed dead after its date, and any named track must be re-verified in-app on the day of use.

### Verification method (use this instead of lists)
1. **In-app first**: Professional Dashboard → Inspiration/trending audio (availability varies by country/account), Edits Inspiration tab, and the audio page of any reel using the sound (use count + how recent the newest reels are). Note the ↗ climbing marker if present [UNVERIFIED marker — hint only].
2. **Judge the window**: rising use count with many reels in the last few days = early window; hundreds of thousands of uses with old/flat recent reels = saturated, format must carry it. Exact "ideal creation counts" and view multipliers from blogs are [UNVERIFIED] — no platform controlled study supports them [42].
3. **Niche fit beats global rank**: a sound several accounts in your niche used this week outranks a global #1 with no fit for your format.
4. **Watch 3–5 reference reels frame by frame**: hook timing, text position, transition mechanics, loop point. Copy mechanics exactly for a trend; personalise only the specific instance.
5. **Check licence for your account type**: business accounts get a restricted library; a greyed-out track usually means account-type/country licensing. Creator accounts see more. Saved audio can disappear on licensing changes.
6. **Log it**: sound, date spotted, use count, your result (completion, sends/reach). Local evidence compounds; blog lists do not (guide 29).

### Using trending audio well [PRACTICE]
- Message first: the reel must work muted; audio low under voice/text; hook cut on the beat/lyric inside the first 3 s.
- Recognition is the asset: familiar sound + new payoff. A trend with no twist is a repost with better music.
- Original audio is the alternative asset: ownable voice/phrase, reuse attribution if others adopt it, no trend dependence — at the cost of no recognition hook.
- Never layer a trend at 1–3% under voiceover "for categorisation": unrecognised tagging, muddy mix, licensing still applies, no creative benefit [UNVERIFIED claim, rejected in 42].

## 7. Trending transitions + how to replicate

Five mechanics cover almost everything: fast camera move, object passes lens, identical shape match, repeated body position, generated bridge frame.

| Transition | Recipe | Edits app | FFmpeg |
|---|---|---|---|
| Whip pan | End A panning fast, start B same direction/speed, cut mid-blur, whoosh on cut; blur section 0.3–0.5 s | Shoot the pan in-camera; trim to peak blur; add whoosh SFX | `xfade=transition=slideleft:duration=0.13` + motion blur, ~4 frames |
| Speed ramp | 100→400% over last ~8 frames of A, cut, 400→100% first ~8 frames of B; shoot 60 fps | Speed slider only (curves unconfirmed) — approximate with split + stepped speeds | `setpts` time-varying factor or segment concat, audio matched |
| Object/hand wipe | Palm/object covers lens fully, hold ~3 frames, cut to B uncovering | Shoot it; cut on the full-cover frame | Hard cut at cover frame; no filter needed |
| Match cut | Same shape/position/framing across two shots | Alignment guides; overlay B at ~50% opacity to match, then remove | `overlay` ghost frame to align, then hard cut |
| Zoom punch | Scale 100→112% in ~4 frames on beat, hold, release | Keyframes: two diamonds ~4 frames apart | Eased `scale+crop`/`zoompan` (guide 22) |
| Morph/glitch | Warp blend or RGB split; keep <1 s, hide behind motion blur | Restyle/AI animation for morph; flicker effect for glitch | `rgbashift`, short `xfade=fade`, frame-repeat datamosh |
| Flash cut | 1-frame white on beat drop | White overlay 1 frame / flicker effect | 1-frame `fade` or white `color` segment (0.033 s at 30 fps) |

Timing rules [PRACTICE]: one visual event every 1.5–3 s; fastest transition saved for the payoff, not the opening; the transition expresses a change (place = whip, outfit = wipe, time = ramp, idea = morph). Lock exposure/white balance and frame rate across a transition pair or morphs go muddy. Shutter ≈ 2× fps for natural motion blur when shooting for transitions.

### Worked example: trend reel built in Edits (45-minute budget)
1. **Verify (10 min)**: open the audio page; note use count and newest-reel dates; watch 3 reference reels frame by frame; write down hook frame, text position, transition type, loop point.
2. **Shoot (15 min)**: Camera at 30 fps SDR; add the trend audio before filming if lip-sync/beat action matters; lock exposure/white balance across the transition pair; shoot 2 s handles either side of every action.
3. **Assemble (10 min)**: trim to peak-blur/cover frames for transitions; keyframe any zoom punch on the beat; hook text inside the safe box (269/672/65 px, guide 19), readable muted.
4. **Audio/captions (5 min)**: volume ducking on if voice is present; captions generated after the last cut, names/numbers proofread, bilingual line only if the second audience is real.
5. **Export/check (5 min)**: 1080×1920, 30 fps, SDR, direct to Instagram (keeps audio tagging); preview posted reel full-screen; log sound, use count and date for the 24 h/7 d check.

### Worked example: original-audio explainer (no trend)
1. Teleprompter hook (10–15 s) recorded in Camera, eyes near lens, one idea.
2. Cutout/green-screen over the artefact being explained; alignment guides keep labels off the face.
3. Voice enhance at moderate strength; royalty-free bed ducked under speech; SFX only on reveals (guide 19 §6).
4. Bilingual captions if the topic travels; otherwise single-language, bulk-edited, Kit saved for the series.
5. Export clean master; post natively per platform; judge on skip rate + sends/reach, not raw views.

## 8. Common mistakes

- Building from a blog's trend list without opening the audio page that day — or after the seasonal date has passed.
- Generating captions before the final cut, then re-cutting into desync.
- Exporting before AI effects finish rendering; posting Restyle output without the AI-info label.
- Baking Instagram-library music into a download and posting it to TikTok/Shorts (licence + lost audio-page tagging).
- Assuming a feature exists because a guide named it: mobile LUT import, speed curves, exact menu labels and regional availability all vary — verify in app.
- Exporting 4K60 HDR by default from 1080p30 SDR footage: bigger file, wrong tags, no extra detail.
- Using a saturated trend (>hundreds of thousands of uses, flat recent reels) with no format twist, then blaming the algorithm.
- Judging the edit in the editor preview instead of the posted reel: safe zones, caption size and skip rate only exist in the real UI.
- Ignoring Insights: skip rate is the hook verdict; average watch time and sends/reach decide whether the format repeats (guide 46 §6).

## 9. Advanced techniques

- **Kit-based series production**: one Kit (caption style, hook title, colour, ducking) + one template project = consistent series identity with varied instances (guide 28).
- **Storyboard → shoot → edit loop**: plan shots in Ideas/storyboards, shoot with teleprompter/green screen in Camera, edit without leaving the app; fewer transfers, fewer sync errors.
- **Desktop finishing**: start on phone, finish complex multitrack/colour on Edits for Mac (waveforms for beat-accurate cuts, LUT/font import, keyboard shortcuts); seamless phone↔Mac project handoff was still "working on it" at launch [REPORTED] — verify current state.
- **Trend log as data**: date, sound, use count at adoption, reference mechanics noted, result at 24 h/7 d. After ~10 entries your own window judgement beats any tracker.
- **A/B one variable**: same format, two hooks or two sounds, judged on skip rate + sends/reach; small samples cannot prove causality under distribution noise — look for repeated direction, not one viral outlier.

## 10. References (accessed Jan 2027 unless dated)

- Edits for Mac launch reporting (5 Nov 2026): https://www.cined.com/instagram-edits-for-mac-released-multi-track-timeline-lut-import-and-watermark-free-4k-export/ · https://www.gadgets360.com/apps/news/edits-app-macos-launched-instagram-features-availability-12290898
- Edits features/export checked Dec 2026: https://buzzwire.io/blog/instagram-edits-app · https://visu.to/blog/instagram-edits-app
- Bilingual captions (Jul 2026, 15 languages): https://www.moneycontrol.com/technology/instagram-rolls-out-bilingual-captions-clip-locking-and-new-templates-in-edits-app-article-13964443.html · https://makemoonshot.co/blog/how-to-add-captions-in-edits-app
- Edits audio tools (voice enhance, volume ducking, beats): https://no-lang.com/en/learn/how-to-edit-videos-for-instagram
- Trend snapshots that disagree (1 Jan 2027): https://virlo.ai/data/trending-songs-on-instagram · https://trendrundown.com/x/trending-instagram-reels-songs-right-now · https://trendingsongsnow.com/charts/2027-01-01/trending-instagram-songs/ · https://www.socialpilot.co/blog/instagram-reels-trends
- Instagram Reels guide (Edits description): https://about.instagram.com/blog/tips-and-tricks/how-to-make-instagram-reels

## 11. Confidence

- **Knows**: Edits launch/desktop dates and platform limits; bilingual captions shipped (15 languages); export ceiling/no-watermark; licensing and AI-label consequences; why trend lists disagree.
- **Can execute**: keyframe, caption/bilingual, cutout, teleprompter, ducking and export workflows; trend verification method; transition recipes in Edits and FFmpeg.
- **Tested**: transition/loudness mechanics via [16-ffmpeg-recipes.md](16-ffmpeg-recipes.md) and [19-audio-and-platforms.md](19-audio-and-platforms.md). **Not tested** on a live device/account here: exact menu labels, mobile LUT import, speed curves, regional feature availability, and any current trending sound — all flagged verify-in-app, by design.
