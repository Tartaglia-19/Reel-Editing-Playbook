# Cheat Sheet — One Reel, Start to Posted

Dense on purpose: scan top to bottom, tick as you go. Every number names its deep guide; where guides disagree, both values are shown and flagged — never silently averaged. Frame counts assume 30 fps unless stated.

## 1. Pre-flight (before touching the timeline)

| Check | Standard | Guide |
|---|---|---|
| Probe source first | Resolution, fps, codec, colour space — before any filter | [02](02-quality-pipeline.md) |
| One-line brief | Viewer + gap + payoff + send recipient; ≤4 chunks at once, format fits idea/cost/share motive | [44](44-attention-retention-science.md), [46](46-social-formats-typography-marketing.md) |
| Beat map | Real beats via `librosa.beat.beat_track`; no audio file → BPM grid, 1 bar = 240/BPM s | [01](01-beat-sync-and-pacing.md) |
| Trend work | Watch the reference frame by frame first; copy mechanics, swap only the instance | [23](23-edits-app-and-trends.md), [46](46-social-formats-typography-marketing.md) |
| Trending audio | Rising arrow + <50k reels = early; >500k = saturated, format must carry it | [23](23-edits-app-and-trends.md) |
| AI work | Character bible + reference sheet + approved stills before any generation | [06](06-ai-video-generation.md), [37](37-ai-consistency-systems.md) |
| AI clips | Animate approved stills only; 2–4 s per clip (5–8 s max) holds identity | [06](06-ai-video-generation.md) |
| Rights/labels | Licensed or in-app audio only; AI-info label on AI people/effects | [19](19-audio-and-platforms.md), [46](46-social-formats-typography-marketing.md) |

## 2. Hook (frame 1 → 3 s)

| Check | Standard | Guide |
|---|---|---|
| Frame 1 | One chunk: face mid-expression, payoff object, or 3–7-word promise; no fade-in, logo, black frame | [44](44-attention-retention-science.md) |
| Legibility | Frame 1 readable in ~2 fixations (first 500 ms); it doubles as grid thumbnail | [44](44-attention-retention-science.md) |
| 0–1 s | Motion or speech already in progress; start mid-action/mid-sentence | [44](44-attention-retention-science.md) |
| By 3 s | Viewer can answer who/what, what is unresolved, why it pays off for them (skip-rate window = first 3 s) | [44](44-attention-retention-science.md) |
| Hook shot length | 0.5–2 s; emotional concepts ≤12 s total for cold audiences | [01](01-beat-sync-and-pacing.md) |
| Open loops | Max 2 at once; close the small loop before opening the next | [44](44-attention-retention-science.md) |
| Hook text vs captions | Sequence them, never stack: hook card first, captions as it fades — or hook = first caption line | [44](44-attention-retention-science.md), [05](05-captions.md) |
| Cover frame | Face/contrast frame, not frame 0 by default | [19](19-audio-and-platforms.md) |

## 3. Edit (cuts, pacing, motion)

| Check | Standard | Guide |
|---|---|---|
| Cut priority | Emotion > story > rhythm > eye-trace > screen grammar > 3D space (Murch) | [31](31-editing-theory-and-pacing.md) |
| Shot lengths | Development 2–3 s; payoff cuts 0.5–1 s; calm/setup 2–3 s | [01](01-beat-sync-and-pacing.md) |
| Beat snapping | Snap cuts/captions/SFX to nearest beat/downbeat, shift ≤0.15 s; biggest moment on the drop | [01](01-beat-sync-and-pacing.md) |
| Cut point | On motion/gesture, ~0.5 s before action completes; enter late, leave early | [01](01-beat-sync-and-pacing.md), [31](31-editing-theory-and-pacing.md) |
| Dead air | Trim aggressively — 200 ms × 20 clips = 4 s back; remove pauses >250 ms | [01](01-beat-sync-and-pacing.md), [31](31-editing-theory-and-pacing.md) |
| Transitions | Hard cuts ~90%; whip 4f, B-roll crossfade 2f, flash 1f, morph 8–12f — only with a reason | [03](03-transitions-and-effects.md), [16](16-ffmpeg-recipes.md) |
| Emphasis zoom | Punch 8–12% over 4f on stressed keyword, hold 15–20f, release in 3f | [03](03-transitions-and-effects.md) |
| Easing | Enter = ease-out, exit = ease-in, on-screen move = ease-in-out; linear only for loops/mechanical | [22](22-motion-easing.md) |
| Exit duration | 60–75% of entrance time; stagger children 2–3f apart, never lockstep | [22](22-motion-easing.md) |
| Zoom quality | Scale to ≥2160×3840 before `zoompan`, or the zoom jitters and softens | [02](02-quality-pipeline.md), [16](16-ffmpeg-recipes.md) |
| Ending | Peak late or looped; last 1–2 s decide memory/sends; CTA ≤1 s after payoff or in caption | [44](44-attention-retention-science.md) |

## 4. Captions & on-screen text

| Check | Standard | Guide |
|---|---|---|
| Safe box (strict, design to this) | Top 269 px, bottom 672 px, sides 65 px free → text inside y ≈ 269–1248; clear right rail x ≳ 850 | [05](05-captions.md), [46](46-social-formats-typography-marketing.md) |
| ASS placement | Alignment 2 + `MarginV 680` → text bottom ≈ y1240 (1080×1920, PlayRes = delivery size) | [05](05-captions.md) |
| Instagram-organic lower option | `MarginV` ≈ 440–520 — **unverified**, UI varies; verify on a real phone in-app | [05](05-captions.md) |
| Reading speed | ≤17 CPS target, 20 CPS hard ceiling; condense text, never shrink font to fit | [05](05-captions.md), [46](46-social-formats-typography-marketing.md) |
| Card size | Karaoke/pop 3–7 words per card; sentence style ≤42 chars/line, ≤2 lines | [05](05-captions.md) |
| Card duration | 0.83 s minimum, 7 s maximum per sentence card; gaps ≥2 frames between cards | [05](05-captions.md) |
| Timing | Card may lead speech 80–120 ms; highlight lands **on** the spoken word, lag >150 ms reads broken | [05](05-captions.md) |
| Type size | Sentence captions 60–72 px; karaoke/pop 64–84 px; titles 72–96 px; below ~48 px dies on phone; max 2 families, 1 accent | [05](05-captions.md), [46](46-social-formats-typography-marketing.md) |
| Stroke/plate | Outline 4–7 px + shadow, or 45–60% black box; contrast ≥4.5:1 normal, ≥3:1 large text | [05](05-captions.md) |
| Words | Script = text, ASR = timing only; human-fix names/numbers/negations before styling | [05](05-captions.md) |
| Deliverable | Burned-in captions + sidecar SRT from same timings; platform auto-captions off if burned text exists | [05](05-captions.md) |

## 5. Sound

| Check | Standard | Guide |
|---|---|---|
| Loudness (single master) | −14 LUFS integrated, ≤−1 dBTP — safest cross-platform master, **not** an official Instagram/TikTok spec | [42](42-colour-sound-platforms.md), [02](02-quality-pipeline.md) |
| Per-platform table | Reels/Shorts −14 LUFS; TikTok effective zone −14 to −16 LUFS (guide 19, measured/vendor — no official spec; guide 42 flags disagreement) | [19](19-audio-and-platforms.md), [16](16-ffmpeg-recipes.md) |
| Method | Two-pass `loudnorm` (measure → apply, `linear=true`); re-measure output, ±0.5 LU = pass; never by ear | [16](16-ffmpeg-recipes.md), [19](19-audio-and-platforms.md) |
| Ducking | Music drops 12–15 dB under dialogue (12 calm / 15 dense); attack 5 ms, release 300 ms; duck **before** loudnorm | [19](19-audio-and-platforms.md), [16](16-ffmpeg-recipes.md) |
| SFX level | −18 to −24 dB relative to voice; one SFX family per video | [19](19-audio-and-platforms.md) |
| SFX timing | Whoosh starts 2f before whip cut; impact exactly on reveal frame; pop on pop frame | [19](19-audio-and-platforms.md) |
| Checks | Phone speaker + earbuds + low volume + mono; speech immediate, no dead air at start | [42](42-colour-sound-platforms.md) |

## 6. Colour

| Check | Standard | Guide |
|---|---|---|
| Order | Normalise (log/HDR → Rec.709 SDR) → balance exposure/WB → tone → look → protect skin → finish | [04](04-colour-grading.md), [40](40-colour-grading-workflow.md) |
| Pipeline order | Crop → denoise → stabilise → upscale → grade → sharpen → grain → encode; denoise/stabilise before upscale | [02](02-quality-pipeline.md) |
| Creative LUT | 40–70% strength (blend — `lut3d` has no strength knob); technical LUTs 100%; balanced Rec.709 in only — log in = washed, reverse = crushed | [04](04-colour-grading.md), [40](40-colour-grading-workflow.md), [39](39-colour-science.md) |
| Saturation | After contrast, never before; total saturation change <~15% as a starting guardrail | [04](04-colour-grading.md), [42](42-colour-sound-platforms.md) |
| Skin | On the vectorscope skin-tone line; no single IRE target for all faces; orange skin → cut orange saturation 5–15% first | [40](40-colour-grading-workflow.md), [04](04-colour-grading.md) |
| Grain | `noise=alls=5–9:allf=t+u`, last, after glow/vignette; above ~12 reads as noise and hurts compression | [04](04-colour-grading.md), [40](40-colour-grading-workflow.md) |
| Halation/glow | Highlights only (luma >180), screen-blend 0.35–0.6; raise threshold toward 200–210 if skies flood pink | [04](04-colour-grading.md) |
| Tags | End chain `format=yuv420p` + bt709 colour tags, or phones/browsers may refuse or shift colour | [04](04-colour-grading.md), [39](39-colour-science.md) |
| Phone proof | 100% / ~50% / low brightness; True Tone + Night Shift on for audience, off while judging balance; second phone if possible | [04](04-colour-grading.md), [42](42-colour-sound-platforms.md) |

## 7. Export

| Check | Standard | Guide |
|---|---|---|
| Master | 1080×1920, 30 fps, H.264 `libx264`, CRF 17 (range 16–18), preset slow, `yuv420p`, `+faststart`; AAC 192k/48 kHz | [16](16-ffmpeg-recipes.md), [02](02-quality-pipeline.md) |
| Expected bitrate | CRF 17 bitrate is content-dependent, not a fixed Mbps (guide 02) — measure your export; bitrate-capped editors: ~10–20 Mbps VBR practitioner start for Instagram (not a Meta spec) | [02](02-quality-pipeline.md), [42](42-colour-sound-platforms.md) |
| Mobile export | 1080×1920, 30 fps, highest bitrate, HDR off for SDR platforms; disable AI enhancement if it oversharpens | [21](21-mobile-before-after-pipeline.md) |
| Edits app export | 2K 30 fps SDR enough for most reels; 4K only if source is 4K and detailed; no watermark | [23](23-edits-app-and-trends.md) |
| HDR | Only if captured/graded HDR + documented platform path + SDR version checked; default = deliberate SDR Rec.709 | [42](42-colour-sound-platforms.md) |

## 8. QC (on the exported file, not the project)

- [ ] Contact sheet: first frame, payoff frame, last frame — last flows into first if looping [16](16-ffmpeg-recipes.md), [44](44-attention-retention-science.md)
- [ ] Loop seam: composition, motion direction/speed, audio beat, caption state, exposure/WB all match [44](44-attention-retention-science.md)
- [ ] Muted at phone size, full speed: premise readable, every caption card in one glance, nothing behind UI/face [05](05-captions.md)
- [ ] With sound: highlight/pop on each spoken word; check first/middle/last card — constant offset = shift cues, growing drift = re-align [05](05-captions.md)
- [ ] No card >20 CPS, <0.83 s (sentence style), >2 lines, or overlapping the next card [05](05-captions.md)
- [ ] Names, numbers, negations, brand spellings correct; intended font actually rendered (substitution is silent) [05](05-captions.md)
- [ ] Grade bypass test: look off → exposure/WB still coherent; every cut played at speed, skin checked on all faces [40](40-colour-grading-workflow.md)
- [ ] Loudness re-measured on final file (±0.5 LU), true peak ≤−1 dBTP, after AAC encode [16](16-ffmpeg-recipes.md)
- [ ] Final file probed (duration/fps/resolution); no frozen/black tail; brightest-frame + greyscale caption check passes [16](16-ffmpeg-recipes.md), [05](05-captions.md)

## 9. Caption & hashtags (the post text)

| Check | Standard | Guide |
|---|---|---|
| Hashtag cap | Hard cap 5 per post/reel (official, Dec 2025); five is a ceiling, not a target | [46](46-social-formats-typography-marketing.md), [29](29-hashtags-and-caption-seo.md) |
| Default count | 0–5, default 3–4 niche-specific (named entities → niche identity → place → occasion); zero is valid for pure-send memes | [29](29-hashtags-and-caption-seo.md) |
| Banned by default | Generic piles (#fyp/#viral/#explorepage type tags) label nothing and burn a slot | [29](29-hashtags-and-caption-seo.md), [01](01-beat-sync-and-pacing.md) |
| Caption length | 1–40 characters outperformed long captions (~1.31×, large samples as reported); first line = joke/mood **and** topic keywords | [01](01-beat-sync-and-pacing.md), [15](15-data-benchmarks.md), [29](29-hashtags-and-caption-seo.md) |
| Placement | Tags in the caption after the line, not first comment; one copyable block; ~90% of effort belongs on hook/watch time, not tags | [29](29-hashtags-and-caption-seo.md) |

## 10. Post-publish check

| When | Check | Guide |
|---|---|---|
| Immediately | Play the posted version in-app: safe zones, caption legibility, audio tagging, AI label, cover frame | [46](46-social-formats-typography-marketing.md), [42](42-colour-sound-platforms.md) |
| First read | Skip rate (first 3 s) is the hook verdict; no official benchmark — compare to own format median | [23](23-edits-app-and-trends.md), [44](44-attention-retention-science.md) |
| Judge at | 24 h and 7 d, not hour 1 (recency decay); retention data can lag 1–2 days | [46](46-social-formats-typography-marketing.md), [44](44-attention-retention-science.md) |
| Metrics | Average watch time, likes/reach, sends/reach — sends weigh most for non-follower reach | [46](46-social-formats-typography-marketing.md) |
| Benchmarks (directional) | Sends/reach 1–2% strong, 3%+ viral territory; ~54% held at 3 s = strong, ~28% = failed (as reported) | [15](15-data-benchmarks.md), [01](01-beat-sync-and-pacing.md) |
| Curve diagnosis | Cliff 0–3 s = hook problem; steady slope = pacing/payoff; end cliff = outro signalled early | [44](44-attention-retention-science.md) |
| Baseline | Own median over 10+ comparable posts (20 for stable curve); one outlier proves nothing | [15](15-data-benchmarks.md), [44](44-attention-retention-science.md) |
| Sequel rule | Change one variable (hook, length, payoff position, send design); log prediction before posting | [44](44-attention-retention-science.md), [46](46-social-formats-typography-marketing.md) |

## 11. Decision shortcuts (if X → then Y)

| If | Then | Guide |
|---|---|---|
| Source is noisy | Denoise before upscale, mild first, A/B a 5–10 s sample — upscaling noise makes HD noise | [02](02-quality-pipeline.md) |
| Source is log/HDR | Normalise to Rec.709 SDR first (or commit to a documented HDR path + check SDR version) | [04](04-colour-grading.md), [42](42-colour-sound-platforms.md) |
| Skin breaks after the look | Halve look strength / cut orange saturation 5–15% before touching global saturation | [04](04-colour-grading.md) |
| Captions exceed 20 CPS | Condense or split the card — never shrink font, never stack 3 lines | [05](05-captions.md), [44](44-attention-retention-science.md) |
| Highlight leads/lags voice | Re-run forced alignment (WhisperX); constant offset = shift, drift = fps/sample-rate mismatch | [05](05-captions.md) |
| Music buries words | Duck 12–15 dB via sidechain before loudnorm; check `amix normalize=0` | [19](19-audio-and-platforms.md), [16](16-ffmpeg-recipes.md) |
| Loudnorm output off target | Check dynamic fallback (`normalization_type`); re-measure pass 1, never loudnorm twice | [16](16-ffmpeg-recipes.md) |
| Zoom looks soft/jittery | Pre-scale to 2160×3840 and ease the move; linear zoompan is the tell | [02](02-quality-pipeline.md), [22](22-motion-easing.md) |
| Text sits low in frame | Move into strict box (bottom 672 px free) unless Instagram-only and phone-verified | [05](05-captions.md), [46](46-social-formats-typography-marketing.md) |
| Trend audio >500k reels | Saturated — format must carry it, or pick a rising <50k track | [23](23-edits-app-and-trends.md) |
| Retention cliff in 0–3 s | Re-cut the opening only; do not reshoot the body | [44](44-attention-retention-science.md) |
| AI face drifts between clips | Shorten clips to 2–4 s, re-approve stills, paste identity block word for word | [06](06-ai-video-generation.md) |

## 12. The 60-minute edit budget (house allocation — protect QC)

| Minutes | Job | Guide |
|---:|---|---|
| 0–5 | Brief, format, beat map, selects | [44](44-attention-retention-science.md), [01](01-beat-sync-and-pacing.md) |
| 5–15 | Assembly: hook first, payoff placed, dead air out | [44](44-attention-retention-science.md), [31](31-editing-theory-and-pacing.md) |
| 15–25 | Fine cut: beat snaps, transitions, easing, zooms | [01](01-beat-sync-and-pacing.md), [22](22-motion-easing.md) |
| 25–35 | Captions/text: timing, cards, safe box, spelling pass | [05](05-captions.md) |
| 35–43 | Sound: ducking, SFX, two-pass loudnorm | [19](19-audio-and-platforms.md), [16](16-ffmpeg-recipes.md) |
| 43–50 | Colour: balance, look at 40–70%, skin check, grain | [04](04-colour-grading.md) |
| 50–55 | Export master + probe final file | [16](16-ffmpeg-recipes.md) |
| 55–60 | QC checklist (§8) + caption/hashtag block (§9) | [05](05-captions.md), [29](29-hashtags-and-caption-seo.md) |
| Overrun rule | Steal from fine cut/colour, never from hook or QC; structure before polish | [31](31-editing-theory-and-pacing.md) |

## 13. Red-flag stop list (fix the file, not the caption)

- [ ] Watermark/logo from another platform, or reused content with no transformation [19](19-audio-and-platforms.md), [46](46-social-formats-typography-marketing.md)
- [ ] Unlabelled photorealistic AI people, or AI effect watermark left in frame [19](19-audio-and-platforms.md), [23](23-edits-app-and-trends.md)
- [ ] Copyrighted audio baked into the export instead of in-app/library audio [46](46-social-formats-typography-marketing.md), [19](19-audio-and-platforms.md)
- [ ] Engagement-bait text ("comment YES", "tag 3 friends") on screen or in caption [19](19-audio-and-platforms.md)
- [ ] Text over faces/mouths, or below the strict safe box without in-app phone verification [05](05-captions.md), [19](19-audio-and-platforms.md)
- [ ] Hook needs >3 s to state the gap, or frame 1 is a fade/logo/establishing wide [44](44-attention-retention-science.md)
- [ ] Captions >20 CPS, unchecked ASR names/negations, or auto-captions doubling burned text [05](05-captions.md)
- [ ] Loudness far off −14 LUFS / peaks at 0 dBFS with no true-peak headroom [42](42-colour-sound-platforms.md), [19](19-audio-and-platforms.md)
- [ ] Look applied before balance, creative LUT at 100% on mixed lighting, or wrong LUT input space [04](04-colour-grading.md), [40](40-colour-grading-workflow.md)
- [ ] Identical file posted everywhere with one platform's UI/safe zones baked in [19](19-audio-and-platforms.md)
- [ ] More than 5 hashtags, generic tag pile, or tags dumped in the first comment [29](29-hashtags-and-caption-seo.md), [46](46-social-formats-typography-marketing.md)

> Cross-guide disagreements resolved 2027-01-02: the old 270/340 px safe zone in guides 15/19/21 and the README was replaced everywhere by the strict 269/672/65 box from [05](05-captions.md)/[46](46-social-formats-typography-marketing.md). TikTok loudness remains genuinely unsettled (−16 LUFS in [19](19-audio-and-platforms.md) vs "measurements disagree, no published spec" in [42](42-colour-sound-platforms.md)); −14 LUFS is the safe single master either way.
