# 35 · AI Video Models — Verified Matrix (deepened 2027-01-02)

> Snapshot: prices/specs checked late Dec 2026–2 Jan 2027, USD list unless stated. Models change monthly — re-verify version, duration and price on the exact surface (app / API / third-party host) before budgeting.
> Confidence tags: **official** = vendor docs/pricing read directly or quoted with a check date; **reported** = secondary summary of official pages; **conflicting** = sources disagree, flagged inline; **unverified** = no primary source found in this pass.
> Companions — do not duplicate them here: [06 AI Generation](06-ai-video-generation.md) (workflow/identity basics), [36 Image Models](36-ai-image-models-verified.md) (source stills), [37 Consistency Systems](37-ai-consistency-systems.md) (LoRA/adapters/repair), [38 Prompting & Production](38-ai-prompting-and-production.md) (prompt grammar, cost ladder, disclosure detail), [51 Photorealistic I2V](51-photorealistic-image-to-video.md) (realism/reject criteria).

## Headline changes since the old 5–10s era

1. **Sora is discontinued** (web/app 26 Apr 2026, API 24 Sep 2026, official OpenAI help). No replacement API. Do not plan production on it; Cameo/remix tutorials are obsolete. Export route was `sora.chatgpt.com/sunset` (reported Dec 2026).
2. **Duration ceilings moved twice:** 30s flagship (Kling 4.0, Seedance 2.6, Muse Video 2, Wan 3.0), then **45s** (Kling 4.5 Preview, HappyWan) and **60s beta** (PixVerse V7, ≤40 shots). Preview/beta length is not production length — see failure modes.
3. **Veo split by surface.** Gemini API Veo 3.1 previews shut down 22 Oct 2026; Flow retired Veo 3.1 Fast/Quality + Omni 1.1 on 5 Dec 2026, keeping Veo 3.1 Lite + Gemini Omni Flash 1.2. Full Veo 3.1 is mainly Google Cloud (retirement listed 4 May 2027 or later, reported).
4. **Reference counts exploded:** Veo Ingredients ≤3 images; MiniMax H3 ≤12 files; Kling Omni ≤15 assets; Seedance flagship ≤50 files. An *identity reference* is not a *multimodal production brief* — budget and prompt them differently.
5. **Native audio is the default expectation** (Veo/Omni, Kling, Seedance, MiniMax H3, Muse Video 2, Wan, PixVerse). Runway Gen-4.5, Luma Ray3.2 and Pika 2.5 generate silent; voice/lip-sync is a separate step and cost.
6. **Video editing is its own model class** (Runway Aleph 2.0, Luma Modify, Seedance/Omni/Muse edit+extend). Never describe V2V editing as text-to-video.
7. **Budget by cost per accepted second**, not per generated second (formula and keep-rates in Guide 38).
8. **Leaderboards flipped:** Artificial Analysis with-audio boards read 27–29 Dec 2026 put Kling 4.5 Preview #1 T2V/I2V (1,269/1,246 Elo, provisional), Muse Video 2 #2 T2V (1,262, statistical tie), Seedance 2.6 #3 T2V / #2 I2V, PixVerse V7 and HappyWan next; Veo 3.1 sat ~#36. Elo is blind preference at benchmark settings, not identity lock, Hindi dialogue, or your keep-rate.

## Principles

- **Surface is part of the model name.** "Veo 3.1" in Flow, Gemini API, Vertex/Cloud and a reseller are four different products (duration, references, price, watermark). Write recipes as `model + surface + date`.
- **First frame beats prompt for identity; references beat first frame for recurring subjects; V2V beats both for repairing real performance.** Escalate in that order (Guides 06/37/51).
- **Longer single-pass ≠ fewer retakes.** A failed 30s take wastes 3–6× a failed 5–8s take and fails somewhere in the middle. Long modes pay only when continuity across cuts is the hard part.
- **Draft cheap, finish once:** 360–540p / Flash / Lite / Draft tiers exist on Google, Kling, Seedance, MiniMax, PixVerse, Pika. Judge composition/dialogue at draft, identity/skin only at final res.
- **Audio is generated, not dubbed,** on native-audio models: dialogue, ambience, SFX and music arrive baked together. Separating stems later is lossy; if you need clean dialogue, generate silent (where allowed) or plan separate voice work (Guide 38).
- **Resolution labels are not comparable:** 720p/1080p/2K/4K may be native, regenerated (MiniMax 2K), upsampled (Omni 1080p/4K) or host-upscaled. Ask "native or upsampled?" before paying the tier jump.
- **Credits are not currency.** Convert every plan to $/generated-second at your exact settings, then to $/accepted-second with your measured keep-rate.

## Terminology

| Term | Meaning in Jan 2027 usage |
|---|---|
| T2V / I2V / R2V / V2V | Text-, image-, reference-, video-to-video. R2V = multimodal references guide a new clip; V2V = transform supplied footage |
| First / last frame (FLF) | Pin start (and end) image; model interpolates. Strongest pose/composition lock, weakest surprise |
| Ingredients / Elements / Omni Reference | Vendor names for bound reference sets (Google / Kling / Kling+MiniMax). Caps and mixing rules differ per vendor |
| Keyframes (multi-) | Pinned frames at chosen timestamps inside one generation (Kling ≤10, Luma 16 app / 64 API-reported, Pika 2–5) |
| Extend / continuation | Generate beyond the end using prior clip as context; usually drops resolution or bills input seconds |
| Draft / Flash / Lite / Fast | Cheaper tier of same family; check which features silently disappear (references, audio, keyframes) |
| Native audio | Dialogue/SFX/music generated with picture, lip-sync included; not a TTS overlay |
| Motion Control / Act-Two | Drive a character from a reference performance video (Kling / Runway); moves the character, not the camera |
| camera_fixed | Seedance API boolean locking camera position — a rare real camera parameter (see Camera control) |
| Keep-rate | Accepted seconds ÷ generated seconds; the only honest cost denominator |

## Matrix (January 2027 snapshot)

| Family | Current version | One generation | Resolution/fps | Aspect | Modes | Native audio | Price anchor (snapshot) | Best use |
|---|---|---|---|---|---|---|---|---|
| Google Veo / Omni | Veo 3.1 (Cloud), Lite (Flow), Gemini Omni Flash 1.2 | Veo 4/6/8s, extend +7s ×20 (max 148s @720p, reported); Omni 3–15s | 720p/1080p/4K, 24fps; 1080p/4K + references need 8s | 16:9, 9:16 | T2V, I2V, first+last, Ingredients ≤3, extend, Omni edit | Yes: dialogue/SFX/ambience/lip-sync | Cloud reported: Lite $0.05/s 720p w/audio, Fast $0.10–0.30, full $0.40 (720/1080p) / $0.60 4K; Omni API ~$0.07/s 720p; Flow Lite 10 credits/clip, Omni 3 credits/s 720p, 50 free credits/day | 8s dialogue/product shots, 9:16, ingredient-locked recurring subject, cheap daily iteration in Flow |
| Meta Muse Video | Muse Video 2 (16 Dec 2026) | 4–30s, default 10s | 720p only, 24fps H.264/AAC | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 | T2V, reference image/video/audio, edit, continuation | Yes: dialogue/SFX/music | API $0.08/s output **plus** $0.08/s input video on edit/continue (reported from Meta docs) | Long cheap dialogue scenes where 720p is enough; top blind-vote quality per dollar |
| Runway | Gen-4.5 generation; Aleph 2.0 editing; Act-Two performance | Gen-4.5 2–10s; Aleph edits 2–30s input | Gen-4.5 720p 24/25fps; Aleph to 1080p | T2V 16:9 only; I2V adds 9:16, 1:1, 4:3, 3:4, 21:9 | T2V, I2V; Aleph V2V instruction/keyframe edit | No (separate TTS/voices/lip-sync) | Gen-4.5 12 credits/s ≈ $0.12/s API; Aleph 28 credits/s, 56-credit minimum; Standard $15/mo = 625 credits | Director-controlled first-frame shots; repairing/restyling near-final footage |
| Kling (Kuaishou) | 4.0 flagship, 4.5 Preview (14 Dec 2026), 4.0 Flash, 3.0 legacy | 4.0 3–30s; 4.5 Preview 3–45s; Flash 3–20s; 3.0 3–15s | 4.0 720p/1080p/4K (API docs); 10-bit HDR **conflicting/coming-soon**; 4.5 Preview 480p draft / 1080p final, no 4K | 21:9, 16:9, 4:3*, 1:1, 3:4*, 9:16, Auto (*4.5) | T2V, I2V, ≤10 keyframes (4.0), Omni Reference ≤15, Elements, Motion Control, edit; 4.5 Preview drops Elements/keyframes/V2V (reported) | Yes: stereo dialogue, 9 languages on 4.0 incl. Hindi + Indian English accent; 26 languages claimed 4.5 Preview (reported) | Membership 660–57,000 credits ($10–$619 list); API reported 4.0 ~$0.157/s 720p, $0.235/s 1080p, 4K 3.5 units/s; 4.5 Preview list $0.066/s draft, $0.246/s 1080p (promo/host rates lower — conflicting) | Long directed scenes, multi-shot dialogue, keyframed action, Hindi/Indian-English dialogue |
| Seedance (ByteDance) | 2.6 / 2.6 Flash (18 Dec 2026 API); 2.5, 2.0 listed | 2.6/2.5 4–30s; 2.0 4–15s | 24fps; 2.6 720p–4K (10-bit H.265 ≥1080p reported); Flash 480p–1080p | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9, adaptive | T2V, I2V, first+last, multimodal reference ≤50, edit, extend | Yes; audio does not change BytePlus price; 11 speech languages reported | BytePlus 720p: 2.6 $0.253/s, Flash $0.102/s, 2.5 $0.231/s, 2.0 ~$0.151/s; 2.6 1080p $0.622/s, 4K $1.011/s; token billing, reference-video seconds billed | Reference-heavy ads, timed multi-shot, edit/extend, native 4K |
| MiniMax Hailuo | H3 flagship; Highspeed/Lite/Max; 2.3/02 legacy | H3 4–15s integer (app page says 5–15 — conflicting); legacy 6s @1080p, 6/10s @768p | H3 768p/2K 24fps; Highspeed/Lite 480p/768p | 21:9…9:16, adaptive | T2V, I2V, first+last, reference image/video/audio ≤12 files, edit | H3 native 32kHz stereo dialogue; 11 stable languages, Hindi **not** listed — test before planning | API: H3 $0.08/s 768p, $0.13/s 2K; Highspeed $0.04/$0.06; Lite $0.025/$0.04; Max $0.05/$0.08; first 5 ref images free, then $0.04 (H3) | Cheap reference-driven dialogue, motion/voice borrowing, vertical iteration, open-weight option |
| Alibaba Wan / HappyWan | Wan 3.0 (`wan3.0-video`, Prime), HappyWan (8 Dec 2026), HappyHorse 1.1 | Wan 2–30s; HappyWan to 45s; HappyHorse 3–15s | 480p/720p/1080p, 30fps reported for Wan | Multiple incl. 9:16 (verify per endpoint) | T2V, I2V, R2V (≤10 ref images reported for Wan), edit | Yes (optional on some endpoints) | Singapore API: Wan/HappyWan $0.05/$0.10/$0.20 per s (480/720/1080p); Prime $0.068/$0.14/$0.28; input+output seconds billed | API-first long clips at mid price; benchmark-strong (HappyWan top-5 T2V, Dec 2026) |
| PixVerse | V7 (15 Dec 2026), V6 legacy | V7 3–60s beta, ≤40 shots; V6 1–15s | V7 480p–2K; V6 to 1080p | 8 ratios incl. 9:16 (reported) | T2V, I2V, R2V, timestamp cues at 0.1s steps | Yes, no extra charge (API) | API credits 225 = $1: V7 8/16/32/60 credits/s = ~$0.036/$0.071/$0.142/$0.267 per s; free Basic 30 credits/day, watermarked, non-commercial (reported) | Longest single-pass beta, timed multi-shot drafts, cheap 720p volume |
| Luma | Ray3.2 (Ray3.14 listed) | T2V/I2V 5 or 10s; Modify ≤20s @24fps (15s @30fps, 7s @60fps reported) | 360p–1080p; native 16-bit HDR, EXR ACES2065-1 | 9:16, 3:4, 1:1, 4:3, 16:9, 21:9 | T2V, I2V, multi-keyframe, Modify V2V, Reframe, extend | No; Modify/Reframe preserve source audio | App credits 5s SDR: 20/50/100/400 by res; 10s = 3× 5s; HDR 2×, HDR+EXR 3×; plans from $30/mo, no free plan (reported) | Grading/compositing handoff (HDR/EXR), keyframe direction, restyling real performance |
| Pika | 2.5 + H3 Flex (hosts third-party models too) | Base 5/10s; Pikaframes 2–5 keyframes, 1–5s between (10s with exactly 2) | 480p/720p/1080p; fps unverified (~24 reported) | Reported 16:9, 9:16, 1:1, 4:5… verify in app | T2V, I2V, Pikaframes, Pikascenes, Pikaffects/swaps/additions, Pikaformance lip-sync | No native dialogue; separate SFX/speech/music + lip-sync | Starter $10/mo 600 credits; 2.5 720p/5s = 20 credits, 1080p/5s = 45; API ~$0.04/s 720p reported; free = 0 monthly credits, no commercial use | Meme/object gags (melt/inflate/crush), inserts/swaps, cheap social drafts |
| OpenAI Sora | **Discontinued** | Historical 10–25s | Historical 720p–1080p | — | Historical only | Historical native | No purchase route | History only |

## Per-model rules that change workflow

### Google Veo / Omni
- Reference images, 1080p and 4K force an 8s Veo clip; extension drops to 720p. Lite has no reference/extension mode in the API table (reported), yet Flow lists Lite ingredients at 8s only — **conflicting by surface**, check your panel.
- Flow economics (Dec 2026, reported from Google help): 50 free credits/day, no rollover, peak-hour block possible ~14:00–17:00 UTC for free users; Lite flat 10 credits/clip (5 on Ultra) so always take 8s; Omni 720p 3 credits/s to 10s, seconds 11–15 double (6/s, paid only), 360p draft 1 credit/s. Credits charge per generation, not per prompt.
- Omni Flash: 3–15s in 1s steps, first+last limited to 3–10s, ≤6 reference images + reference video (≤3 short or 1 long, reported), conversational edits, extension to ~30s cumulative (reported). API token math: $12/1M video-output tokens ≈ $0.07/s at 720p, ~$0.104/s 1080p upsampled, ~$0.209/s 4K upsampled.
- Prompt dialogue explicitly or the model invents a soundtrack. Lip-sync is a consequence of native audio, not a dubbing tool.
- Only two aspect ratios on Veo. Name the surface in every recipe; consumer and Cloud no longer expose identical models.

### Meta Muse Video 2
- 720p ceiling is the trade: top-tier blind-vote quality and $0.08/s, but no native 1080p/4K — plan upscale/finishing (Guide 38) or deliver 720p-native formats.
- Edit/continuation bills input **and** output seconds ($0.16/s effective for equal lengths). Input must be MP4/MOV at exact output size, 24fps, no rotation metadata, ≤30s total (reported from Meta docs) — normalise with FFmpeg first (Guide 16).
- Meta's own docs warn identity is consistent "but not always exactly", voices can change between clips, music can drift on continuation. No zero-data-retention; API geo-exclusions reported (incl. Illinois/Texas) — check before client work.

### Runway Gen-4.5 + Aleph 2.0
- **Vertical rule:** T2V is 16:9 only. For Reels/Shorts build a 9:16 first frame (Guide 36) and use I2V; never generate wide and crop.
- No documented Gen-4.5 reference/ingredients, first+last, extension or native audio. Identity control = approved first frame (Guides 06/37/51).
- Aleph 2.0: 2–30s input, to 1080p, swap/remove/add, relight, restyle, propagate an edited keyframe across shots while preserving motion/audio. ProRes/PNG export on Max+ adds ~5 credits/s (reported).
- Standard plan 625 credits ≈ 52s of Gen-4.5 or 22s of Aleph **before retries**; one 30s Aleph edit (840 credits) exceeds a Standard month. Free 125 one-time credits ≈ 10s Gen-4.5, and Gen-4.5 may be paid-plan-only in app (reported — verify).

### Kling 4.0 / 4.5 Preview
- 4.0 modes: ≤10 keyframes anywhere; Omni Reference ≤15 assets (≤10 images, ≤5 videos totalling 30s, ≤7 Elements, ≤3 voice profiles); multi-shot on by default in Omni workflows; prompts to 8,000 tokens (reported).
- **Conflicts to verify live:** 10-bit HDR availability (announced vs "coming soon" on different official pages, Nov–Dec 2026); native-audio parity on third-party hosts; reports that Elements + spoken dialogue disable while multi-keyframes are active; 4.5 Preview API price ($0.246/s list vs $0.197/s promo/host).
- 4.5 Preview is a trade, not an upgrade: 45s + 480p Draft Mode, but 1080p cap, no 4K/HDR, and Elements/keyframes/V2V reportedly absent until GA. Draft promotion bills the full 1080p rate on top; drafts expire in 14 days (reported). Draft only pays with ≥2–3 candidate takes.
- No fixed in-app credits/second published; the Generate-panel estimate is authoritative. Third-party host credits are not comparable.
- Hindi + Indian English are listed for 4.0 dialogue — still test your exact lines; accent lists are vendor claims, not intelligibility scores.

### Seedance 2.6
- Reference limits: flagship ≤30 images + 10 videos + 10 audio (reference video/audio each ≤30s total); Flash ≤10+5+5. First/last-frame mode cannot mix with multimodal references (BytePlus VOD API); last frame requires first.
- **Real-face upload restriction** for 2.5/2.6: uploaded reference images/videos showing a real face are refused unless preset character, authorised portrait asset, or same-account prior output. Major limit for creator-face consistency — plan the portrait-asset route early.
- Token billing: `(input video s + output s) × width × height × fps ÷ 1024`. Reference images/audio free per-second; reference video is billed. Set `duration` explicitly — API default `-1` lets the model choose length you pay for. `generate_audio` on by default; watermark off by default (reported).
- Speech languages reported (11) exclude French/German/Italian and Hindi is a reported gap — plan separate voice work there. Entry friction: ~$30 balance/plan before first BytePlus call (reported); service not offered in the US (reported).

### MiniMax H3
- Reference caps: ≤9 images, ≤3 videos, ≤3 audio, ≤12 files total; each ref video/audio 2–15s, totals ≤15s; image ≤30MB, video ≤50MB, request ≤64MB (reported from official docs). First/last and reference modes are mutually exclusive.
- Reference **video** bills by input duration at output rate; reference audio free; turning audio off does not reduce price. 2K is a regeneration route ($0.05/s upgrade), not the base render. App credits ≠ API per-second prices.
- Open-weight H3-Base (768p, FL2VA/Ref2VA checkpoints) licence excludes US/EU/UK/South Korea without separate approval (reported) and lacks Context-IR/2K regeneration — check licence territory before self-hosting; hosted API commercial use is separate.

### Wan / HappyWan / PixVerse V7
- Wan 3.0/HappyWan are API-first (Alibaba Cloud Model Studio, Singapore vs Beijing/Global price regions differ ~17%). Billable seconds = input + output. No open weights for Wan 3.0 as of Dec 2026 (reported; newest public Wan checkpoints were 2.2).
- PixVerse V7 60s is **beta**: ≤40 shots, 0.1s timestamp cues, but 60s+2K combination availability is explicitly not guaranteed by PixVerse's own comparison page (reported). Validate consistency at 10–15s before a $16 60s 2K run. Reference-video duration bills on top; reference images/audio free (API, reported).

### Luma Ray3.2
- **Keyframe conflict:** marketing/app says ≤16 keyframes; FAQ/Modify/API docs say ≤64. State the surface. Reframe length also conflicts (12s vs 16s) — test the upload panel.
- 1080p costs 4× 720p credits; 10s costs 3× a 5s clip. Longer is not cheaper per second. Modify 720p ≈ 72 credits/s; HDR 2×, HDR+EXR 3×.
- Modify preserves performance/pose/expression and lip-sync timing (face tracking, ≤8 faces); struggles with shaky/fast action, dark/blurry footage, crowds, hidden faces (vendor FAQ, reported).

### Pika 2.5
- Pikaframes pricing is flat-ish (~20 credits 720p / 45 credits 1080p regardless of length, reported Jan 2027) while base T2V/I2V scales with duration — do not mix the two tables. Pikaformance (still + audio lip-sync, reported 3 credits/s) is separate from base generation.
- Pikascenes was historically a 2.2 feature; verify current routing before writing version-specific steps. Plan entitlements changed during 2026 (free 80 credits → 0); watermark/commercial claims must be checked live. Older tables are stale.

## Camera control: parameter vs prompt

- **Almost everything is prompt language.** Checked against API schemas (reported Dec 2026): Veo has no camera field (aspect ratio only); Runway Gen-4.5 camera lives in the prompt (old slider Camera Control retired with Gen-3 Alpha Turbo, 30 Jul 2026); Kling T2V settings control duration/ratio/audio/multi-shot, not camera; Kling Motion Control moves the character.
- Real exceptions: Seedance `camera_fixed` boolean; Kling app Camera Movement panel (six basic moves + Master Shots, displacement sliders — app surface, verify API parity); Luma named camera moves/Concepts on some surfaces.
- Practical rule: one camera verb + one subject action + one ambient change per shot (Guide 51). Sequenced choreography ("orbit 180°, crane, rack focus") is a vendor claim on Runway/Kling, not a guarantee — identity/geometry usually breaks before the move completes. Split at the break point and cut on motion.

## Choosing a model by job

| Job | First choice | Why |
|---|---|---|
| 8s vertical dialogue, recurring character/product | Veo 3.1 / Omni | Native audio + Ingredients, 9:16 native |
| Cheapest daily iteration with sound | Flow (Lite/Omni) or Muse Video 2 API | 50 free credits/day; $0.08/s to 30s at 720p |
| 15–30s directed multi-shot scene | Kling 4.0 or Seedance 2.6 | Duration + references + native audio |
| 30–45s one-take scene, draft-first | Kling 4.5 Preview / HappyWan | 45s ceiling; accept preview limits |
| 60s multi-shot draft | PixVerse V7 beta | Only 60s single-pass; validate short first |
| Storyboard coverage from designed frames | Runway Gen-4.5 I2V | First-frame control, predictable 2–10s |
| Repair/restyle footage already close | Aleph 2.0 / Luma Modify / Omni edit | V2V preserves motion/performance |
| Cheap dialogue iteration | MiniMax H3-Lite / Veo Lite / Seedance Flash | Lowest reported $/s with audio |
| Hindi / Indian-English dialogue | Kling 4.0 (test first) | Only flagship listing Hindi + Indian accent |
| HDR/EXR finishing handoff | Luma Ray3.2 | Native 16-bit HDR + EXR ACES2065-1 |
| Object gag / meme transformation | Pika 2.5 | Pikaffects are the differentiator |
| Self-hosted / open-weight | MiniMax H3-Base | Check licence territory + GPU cost (Guide 38) |
| Anything planned on Sora | Re-plan | Discontinued |

## Worked cost examples (generated seconds, before retries)

- 10s vertical dialogue @720p: Omni API ~$0.70 · Muse Video 2 $0.80 · MiniMax H3 768p $0.80 · Kling 4.0 API ~$1.57 · Seedance 2.6 $2.53 · Veo 3.1 full $4.00. Same shot, 5.7× spread — surface choice is a budget decision.
- 30s scene @720p: Muse Video 2 $2.40 · Wan 3.0 $3.00 · Kling 4.0 ~$4.71 · Seedance 2.6 $7.59 · PixVerse V7 $2.13 (beta). At 1080p Seedance 2.6 jumps to $18.66 — resolution tier beats model choice.
- Draft ladder for one 45s Kling 4.5 scene: 3 drafts ($0.066/s) + 1 promote ($0.246/s) = $19.98 at list vs 3 direct finals $33.21; 1 draft + promote = $14.04, *more* than one direct final ($11.07). Drafts save money only when they replace finals.
- Flow free day: 5× 8s Lite clips, or 2× 8s Omni 720p (48 credits), or 50s Omni 360p drafts. Plan the day's shots before the first generation starts the reset clock (reported).

## Availability and India notes (reported, Dec 2026)

- Only Google bills AI plans in rupees in India: AI Plus ₹399/mo (200 Flow credits), AI Pro ₹1,950/mo (1,000), Ultra from ₹6,500/mo. Kling/Runway/Pika/Luma charge USD; add bank conversion, forex fee and possible 18% GST to every $ figure above.
- Indicative India entry points (15 Dec 2026 checks): Kling Standard $8.80 ≈ ₹810; Runway Standard $15 ≈ ₹1,380; Pika Starter $10 ≈ ₹930. Exchange-rate conversions in sources used ~₹92–95/$ — recompute at payment date.
- Region gates to verify before committing a workflow: Seedance/BytePlus not offered in US (reported); Muse Video 2 API geo-exclusions; Omni video-upload editing unavailable in EEA/Switzerland/UK/some US states (reported); MiniMax open-weight territory exclusions. India availability for Kling/Seedance/Muse consumer surfaces was **not** primary-verified in this pass — check the signup/checkout page, not a roundup.

## Licence, watermark and disclosure

- Commercial use is plan-gated, not model-gated, on most surfaces: Pika free = no commercial use, Starter+ = yes; PixVerse Basic = non-commercial/watermarked; Kling paid = commercial/no watermark (reported). A reseller's licence does not override the model vendor's terms — check both.
- Provenance signals: Google output carries SynthID (invisible) and may carry C2PA Content Credentials; platforms read C2PA and can auto-label, and on YouTube a C2PA-triggered label reportedly cannot be removed by the creator. Stripping metadata to avoid a label is a policy violation risk, not a workflow.
- Disclosure rule of thumb (platform rules reported Nov–Dec 2026; detail in Guide 38): label realistic AI-generated/altered people, places, events and voices on YouTube/Instagram/TikTok; scripts/captions/obvious animation usually exempt. Meta reportedly began limiting recommendations for unlabelled realistic AI content in Dec 2026.
- India: amended IT Rules on synthetically generated information in force 20 Feb 2026 — platform labelling + traceable metadata where feasible, fast takedown for harmful deepfakes (reported; not legal advice). EU AI Act Art. 50 marking/disclosure from 2 Aug 2026 for EU-facing work.
- Real-person references: Seedance restricts real-face uploads; other vendors rely on your consent/rights. Never generate a real person's likeness/voice without documented consent, whatever the upload panel allows.

## Failure modes and limits (what actually breaks)

- **Identity drift** grows with duration, camera travel and multi-shot cuts; reference count does not linearly fix it (Guide 37 escalation).
- **Physics/contact:** hands, teeth, merging objects, foot sliding, teleporting in fast action/fights — reported across Kling/Seedance/Veo; shorten the shot before re-prompting (Guide 51 reject list).
- **Dialogue:** invented lines when dialogue is unprompted (Veo), voice change between clips (Muse, vendor-warned), accent/language gaps (MiniMax/Seedance Hindi), lip-sync drift on long takes.
- **Text in frame:** Kling claims 9-language on-screen text; treat all in-frame text as unreliable — add typography in edit (Guide 46).
- **Extension seams:** resolution drop (Veo), music tempo/melody drift (Muse), colour/identity shift at join. Overlap-extend and cut on motion where the surface allows.
- **Silent feature loss on cheap tiers:** references, keyframes, audio or aspect ratios disappear on Lite/Flash/Draft. Diff the tier table before designing the shot around a feature.
- **Host parity:** third-party hosts may run older checkpoints, disable audio/Elements, or reprice credits. A host demo is not evidence about the vendor surface.

## Advanced use

- **Shot-list prompting:** Kling multi-shot grammar (per-shot duration summing to total, ~512 chars/shot reported), PixVerse `[0.5s]` timestamp cues, Seedance timed multi-shot — write the edit into the generation only when cuts must share identity/lighting; otherwise generate singles and keep edit freedom.
- **Reference budgeting:** spend references on identity + product + set, not mood. Seedance 50-file briefs suit ad production (wardrobe, packshots, voice); beyond ~7–12 files, conflicting references usually hurt more than help — **unverified** as a threshold, test on your subject.
- **Hybrid pipeline:** stills (Guide 36) → I2V hero shots → V2V repair (Aleph/Modify) → upscale/interpolate last (Guide 38 order) → grade/captions in edit. Generate at delivery aspect; reframe tools are rescue, not plan.
- **Benchmark discipline:** re-read Artificial Analysis/Arena monthly; treat Elo gaps inside confidence intervals as ties, provisional/preview rows as marketing-adjacent, and silent-vs-audio boards as different products.

## Step-by-step: picking and proving a surface

1. Write the shot list first: duration, aspect, dialogue line, identity needs, camera verb per shot (Guides 06/30).
2. Shortlist two surfaces maximum — one native-audio, one control-first (first-frame or V2V) — using the job table.
3. Check the live panel/API docs that day for version, duration cap, reference caps, audio and credit estimate; screenshot the estimate.
4. Run the hardest shot (face + dialogue + camera move) at draft tier on both; never test on the easiest shot.
5. Score takes with the Guide 51 reject list; record generated seconds, accepted seconds and spend per surface.
6. Compute cost per accepted second; pick the winner on that number plus identity stability, not on Elo or headline $/s.
7. Lock the recipe as `model + surface + settings + date` in the project notes; re-verify before the next production block.
8. Generate singles at delivery aspect, repair with V2V, upscale/interpolate last, then grade and caption in the edit.
9. Keep prompts, references, seeds/job IDs and invoices with the project so a retired model can be re-created elsewhere.
10. Label AI content at posting and keep provenance metadata intact (see Licence section).

## Mistakes

- Quoting a third-party host's credits as the vendor price.
- Promising Kling 4.0 4K/HDR, PixVerse 60s+2K, or 4.5 Preview Elements without checking the exact workspace that day.
- Generating Runway T2V wide for a vertical deliverable.
- Uploading a real face to Seedance and assuming it will be accepted.
- Comparing headline $/s while ignoring keep-rate (Guide 38: 1-in-20 to 1-in-1000+ at brand scale).
- Budgeting a preview/beta ceiling (45s/60s) as if it were GA, or a launch promo rate as list price.
- Forgetting input-second billing on edit/extend/reference-video (Muse, Seedance, Wan, MiniMax, PixVerse).

## Confidence

- **Knows:** the matrix and per-model rules above, with official/reported/conflicting flags and Dec 2026–Jan 2027 snapshot dates; leaderboard positions as read 27–29 Dec 2026.
- **Can execute:** model/surface selection, draft ladders, reference budgeting and cost-per-accepted-second planning for a shot list; no paid-tier generation was run for this guide.
- **Tested:** no. Assignment: 5-scene consistent-character project across two surfaces (one native-audio, one silent+V2V), logging keep-rate, Hindi dialogue intelligibility, and cost per accepted second (Guide 37 checklist). Unverified items to close there: Kling HDR, Luma 16-vs-64 keyframes, MiniMax Hindi, India checkout availability per vendor.

## References

- Runway Gen-4.5 help: https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5
- Sora discontinuation: https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
- MiniMax models/pricing: https://platform.minimax.io/docs/guides/models-intro · https://platform.minimax.io/docs/pricing/overview
- Luma Ray3.2: https://lumalabs.ai/news/introducing-ray-3-2 · https://docs.agents.lumalabs.ai/guides/pricing/index.md
- BytePlus Seedance: https://docs.byteplus.com/en/docs/byteplus-vod/ai-media-console-video-generation
- Pika pricing: https://pika.art/pricing
- Veo/Omni pricing synthesis (checked 1 Jan 2027): https://ugcvids.com/blog/veo-3-pricing · Flow credits: https://www.dreamdrive.ai/learn/cross-platform/google-flow-after-veo-3-1-which-model-for-what/
- Kling 4.0 (official pages checked 5 Dec 2026): https://aicompared.cc/kling-4-0/ · Kling 4.5 Preview pricing: https://neuralbrew.ai/en/articles/2026/12/kling-4-5-preview-api-pricing-draft-mode/
- Seedance 2.6 (BytePlus docs checked 20–25 Dec 2026): https://developer.nureta.ai/blog/seedance-2-6-api · https://www.openlux.ai/ai-news/901
- Muse Video 2 (Meta docs checked 23–24 Dec 2026): https://afterpromptapp.com/blog/muse-video-2 · https://astraupdates.com/muse-video-2
- Wan 3.0/HappyWan (Alibaba docs checked 8–9 Dec 2026): https://pixverse.blog/en/blog/happywan-vs-wan-3-0-vs-happyhorse-1-1/ · https://www.aivideoapi.com/models/wan-3-0
- PixVerse V7 (official pricing checked 16–17 Dec 2026): https://developer.nureta.ai/blog/pixverse-api · https://modelbrief.app/pixverse-v7/articles/pricing-guide/
- MiniMax H3 (official docs checked Nov–Dec 2026): https://www.brianpdean.com/minimax-h3-guide · https://framesfield.com/specs/minimax-h3
- Luma Ray3.2 pricing/keyframes: https://recaply.co/tools/ray-3-2 · Pika 2.5 (checked 2 Jan 2027): https://twistavo.com/models/pika-2-5
- Leaderboards (Artificial Analysis read 27–29 Dec 2026): https://talkverdict.com/guides/ai-video-generators/ · https://tryfantasia.com/blog/best-ai-video-generator
- Camera-control schemas: https://prompt-architects.com/blog/477-camera-control-parameters-in-ai-video-tools · https://vooglo.com/ai-video-prompt-camera-movement/
- India pricing (checked 15 Dec 2026): https://aiproducts.in/blog/ai-video-generator-price-in-india/ · https://www.masaischool.com/blog/best-ai-video-generators/
- Disclosure/provenance (platform rules to Dec 2026): https://senaku.app/blog/label-ai-content-social-media · https://ailabelfix.com/ai-label-changes-2026/
