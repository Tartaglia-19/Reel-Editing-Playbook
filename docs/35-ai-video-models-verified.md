# AI Video Models — Verified Matrix (Stage 5 bulk, 2027-01-01)

> Prices are USD list snapshots checked late Dec 2026. Models change monthly: re-verify version, duration and price on the exact surface (app / API / third-party host) before budgeting. Confidence: **official** = vendor docs/pricing; **reported** = secondary summary of official pages; **conflicting** = sources disagree, flagged inline.
> Companion: [Guide 06](06-ai-video-generation.md) (workflow/identity basics), [36 Image Models](36-ai-image-models-verified.md), [37 Consistency Systems](37-ai-consistency-systems.md), [38 Prompting & Production](38-ai-prompting-and-production.md).

## The headline changes

1. **Sora is discontinued** (web/app 26 Apr 2026, API 24 Sep 2026, official). Do not plan production on it; old Cameo/remix tutorials are obsolete.
2. **Veo split into surfaces.** Gemini API Veo 3.1 previews shut down 22 Oct 2026; Flow retired Veo 3.1 Fast/Quality 5 Dec 2026 and keeps Veo 3.1 Lite + Gemini Omni Flash 1.2; full Veo 3.1 is mainly a Google Cloud route.
3. **30 seconds is the new flagship ceiling** (Kling 4.0, Seedance 2.6/2.5). The old 5–10s rule now applies to Runway Gen-4.5, Luma, Pika and Veo.
4. **Reference counts exploded:** Veo Ingredients ≤3 images; MiniMax H3 ≤12 files; Kling Omni ≤15 assets; Seedance flagship up to ~50 files. Distinguish an *identity reference* from a *multimodal production brief*.
5. **Native audio is expected** in Veo/Omni, Kling, Seedance, MiniMax H3. Runway Gen-4.5, Luma Ray3.2 and Pika 2.5 generate silent; audio/lip-sync is a separate step and cost.
6. **Video editing is its own model class** (Runway Aleph 2.0, Luma Modify, Seedance edit/extend). Do not describe it as text-to-video.
7. **Budget by cost per accepted second**, not per generated second (formula in Guide 38).

## Matrix

| Family | Current version | One generation | Resolution/fps | Aspect | Modes | Native audio | Price anchor (snapshot) | Best use |
|---|---|---|---|---|---|---|---|---|
| Google Veo / Omni | Veo 3.1 (Cloud), Lite (Flow), Gemini Omni 1.2 Flash | Veo 4/6/8s, extend +7s ×20 (max 148s @720p); Omni 3–15s | 720p/1080p/4K, 24fps; 1080p/4K + references need 8s | 16:9, 9:16 | T2V, I2V, first+last, Ingredients ≤3, extend | Yes: dialogue/SFX/ambience/lip-sync | Reported Cloud: Lite $0.05/s 720p, Fast $0.10–0.30, full $0.40–0.60; Flow Lite 10 credits/clip, 50 free credits/day | 8s dialogue/product shots, 9:16, ingredient-locked recurring subject |
| Runway | Gen-4.5 generation; Aleph 2.0 editing | Gen-4.5 2–10s; Aleph edits 2–30s clips | Gen-4.5 720p 24/25fps; Aleph to 1080p | T2V 16:9 only; I2V adds 9:16, 1:1, 4:3, 3:4, 21:9 | T2V, I2V; Aleph V2V instruction/keyframe edit | No (separate TTS/voices/lip-sync) | Official: Gen-4.5 12 credits/s = $0.12/s API; Aleph 28 credits/s, 56 min | Director-controlled first-frame shots; repairing/restyling near-final footage |
| Kling | 4.0 flagship, 4.5 Preview, 3.0/3.0 Omni listed | 4.0 3–30s; 3.0 3–15s; 4.5 Preview to ~45s reported | 4.0 720p/1080p current surfaces; 4K/HDR **conflicting**; 3.0 native 4K/60 reported | 21:9, 16:9, 1:1, 9:16, Auto | T2V, I2V, ≤10 keyframes, Omni Reference, Elements, Motion Control, edit | Claimed always-on stereo dialogue; third-party host parity **conflicting** | Membership 660–57,000 credits; API reported ~$0.157/s 720p, $0.235/s 1080p — verify live | Long directed scenes, multi-shot dialogue, keyframed action, Elements consistency |
| Seedance (ByteDance) | 2.6 / 2.6 Flash; 2.5, 2.0 listed | 2.6/2.5 4–30s; 2.0 4–15s | 24fps; 2.6 720p–4K; Flash 480p–1080p | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9, Smart | T2V, I2V, first+last, multimodal reference, edit, extend | Yes; sound does not change BytePlus price; 11 speech languages reported | BytePlus reported 720p: 2.6 $0.253/s, Flash $0.102/s, 2.5 $0.231/s, 2.0 $0.15/s; token billing, reference-video seconds billed | Reference-heavy ads, timed multi-shot, edit/extend |
| OpenAI Sora | **Discontinued** | Historical 10–25s | Historical 720p–1080p | — | Historical only | Historical native | No purchase route | History only |
| MiniMax Hailuo | H3 flagship; 2.3/02 legacy | H3 4–15s integer; legacy 6s @1080p, 6/10s @768p | H3 768p/2K 24fps; Highspeed/Lite 480p/768p | 21:9…9:16, adaptive | T2V, I2V, first+last, reference image/video/audio, edit | H3 native 32kHz stereo dialogue; 11 stable languages (Hindi not listed — test) | Official API: H3 $0.08/s 768p, $0.13/s 2K; Highspeed $0.06/$0.04; Lite $0.04; first 5 ref images free, then $0.04 | Cheap reference-driven dialogue, motion/voice borrowing, vertical iteration |
| Luma | Ray3.2 (Ray3.14 listed) | T2V/I2V 5 or 10s; Modify ≤20s @24fps | 360p–1080p; HDR/EXR options | 9:16, 3:4, 1:1, 4:3, 16:9, 21:9 | T2V, I2V, multi-keyframe, Modify V2V, Reframe, extend | No; Modify/Reframe preserve source audio | Official API credits 5s SDR: 20/50/100/400 by res; 10s costs 3× 5s; HDR 2×, HDR+EXR 3× | Grading/compositing handoff (HDR/EXR), keyframe direction, restyling real performance |
| Pika | 2.5 (also hosts third-party models) | Base 5/10s; Pikaframes chained ~25s reported | 480p/720p/1080p; fps unverified (~24 reported) | Reported 16:9, 9:16, 1:1, 4:5… verify in app | T2V, I2V, Pikaframes 2–5 keyframes, Pikascenes, Pikaffects/swaps/additions, Pikaformance lip-sync | No native dialogue; separate SFX + lip-sync | Pricing page 17 Dec 2026 reported: Starter $10/mo 600 credits; 2.5 720p/5s = 20 credits; free = 0 monthly credits | Meme/object gags (melt/inflate/crush), inserts/swaps, cheap social drafts |

## Per-model rules that change workflow

### Veo / Omni
- Reference images, 1080p and 4K force an 8s Veo clip; extension drops to 720p. Lite has no reference/extension mode in the API table.
- Prompt dialogue explicitly or the model invents a soundtrack. Lip-sync is a consequence of native audio, not a dubbing tool.
- Omni Flash: 3–15s in 1s steps, first+last limited to 3–10s, ≤6 reference images + 1–3 short reference videos, conversational edits, reported ~$0.07/s @720p API.
- Only two aspect ratios on Veo. Consumer and Cloud surfaces no longer expose identical models — name the surface in every recipe.

### Runway Gen-4.5 + Aleph 2.0
- **Vertical rule:** T2V is 16:9 only. For Reels/Shorts build a 9:16 first frame and use I2V; never generate wide and crop.
- No documented Gen-4.5 reference/ingredients, first+last, extension or native audio. Identity control = approved first frame (Guide 06/37).
- Aleph 2.0: 2–30s input, to 1080p, swap/remove/add, relight, restyle, propagate an edited keyframe while preserving motion/audio. ProRes/PNG export on Max+ adds 5 credits/s.
- Standard plan 625 credits ≈ 52s of Gen-4.5 or 22s of Aleph **before retries**.

### Kling 4.0
- Modes: ≤10 keyframes anywhere; Omni Reference ≤15 assets (reported ≤10 images, ≤5 videos totalling 30s, ≤7 Elements, ≤3 voice profiles); multi-shot on by default in Omni workflows.
- **Conflicts to verify live:** 4K/10-bit HDR availability; native-audio parity on third-party hosts; reports that Elements + spoken dialogue disable while multi-keyframes are active.
- No fixed in-app credits/second in the guide; the Generate-panel estimate is authoritative. Third-party host credits are not comparable.
- Long 30s generations multiply retry cost; complex fight/fast motion still slides/teleports in reports.

### Seedance 2.6
- Reference limits reported: flagship ≤30 images + 10 videos + 10 audio (reference video/audio each ≤30s total); Flash ≤10+5+5. First/last-frame mode cannot mix with multimodal references (BytePlus VOD API); last frame requires first.
- **Real-face upload restriction** reported for the 2.0/2.5/2.6 series — a major limit for creator-face consistency; use approved portrait-asset routes.
- Token billing: `(input video s + output s) × width × height × fps ÷ 1024`. Reference images free per-second; reference video is billed. 4K cost rises sharply ($1.011/s reported for 2.6).
- Speech languages reported exclude French/German/Italian — plan separate voice work there.

### MiniMax H3
- Reference caps: ≤9 images, ≤3 videos, ≤3 audio, ≤12 files total; each ref video/audio 2–15s, totals ≤15s. First/last and reference modes are mutually exclusive.
- 2K is a regeneration/upscale-style route in some workflows, not the base render. App credits ≠ API per-second prices.
- Open-weight H3-Base licence excludes US/EU/UK/South Korea without separate approval (reported) and lacks full platform workflow — check licence before self-hosting.

### Luma Ray3.2
- **Keyframe conflict:** marketing says ≤16 keyframes in the standard interface; FAQ/Modify docs say ≤64 for Modify/API. State the surface. Reframe length also conflicts (12s vs 16s) — test the upload panel.
- 1080p costs 4× 720p credits; 10s costs 3× a 5s clip. Longer is not cheaper per second.
- Modify preserves performance/pose/expression and lip-sync timing (face tracking, ≤8 faces); struggles with shaky/fast action, dark/blurry footage, crowds, hidden faces.

### Pika 2.5
- Pikascenes was historically a 2.2 feature; verify current routing before writing version-specific steps. Pikaformance (still + audio lip-sync, reported 3 credits/s) is separate from base generation.
- Plan entitlements changed during 2026; watermark/commercial claims must be checked live. Older tables (80 free credits etc.) are stale.

## Choosing a model by job

| Job | First choice | Why |
|---|---|---|
| 8s vertical dialogue, recurring character/product | Veo 3.1 / Omni | Native audio + Ingredients, 9:16 native |
| 15–30s directed multi-shot scene | Kling 4.0 or Seedance 2.6 | Duration + references + native audio |
| Storyboard coverage from designed frames | Runway Gen-4.5 I2V | First-frame control, predictable 2–10s |
| Repair/restyle footage that is already close | Aleph 2.0 / Luma Modify | V2V preserves motion/performance |
| Cheap dialogue iteration | MiniMax H3 / Veo Lite / Seedance Flash | Lowest reported $/s with audio |
| HDR/EXR finishing handoff | Luma Ray3.2 | Native HDR + 16-bit EXR ACES2065-1 |
| Object gag / meme transformation | Pika 2.5 | Pikaffects are the differentiator |
| Anything planned on Sora | Re-plan | Discontinued |

## Mistakes

- Quoting a third-party host's credits as the vendor price.
- Promising Kling 4.0 4K/HDR or audio without checking the exact workspace that day.
- Generating Runway T2V wide for a vertical deliverable.
- Uploading a real face to Seedance and assuming it will be accepted.
- Comparing headline $/s while ignoring keep-rate (Guide 38: 1-in-20 to 1-in-1000+ at brand scale).

## Confidence

Knows: matrix above with official/reported/conflicting flags. Can execute: model selection + shot design per surface; no paid-tier generation was run for this guide. Tested: no — assignment is a 5-scene consistent-character project with cost-per-accepted-second logged (Guide 37 checklist).

## References

- Runway Gen-4.5 help: https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5
- Sora discontinuation: https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
- MiniMax models/pricing: https://platform.minimax.io/docs/guides/models-intro · https://platform.minimax.io/docs/pricing/overview
- Luma Ray3.2: https://lumalabs.ai/news/introducing-ray-3-2 · https://docs.agents.lumalabs.ai/guides/pricing/index.md
- BytePlus Seedance: https://docs.byteplus.com/en/docs/byteplus-vod/ai-media-console-video-generation
- Pika pricing: https://pika.art/pricing
