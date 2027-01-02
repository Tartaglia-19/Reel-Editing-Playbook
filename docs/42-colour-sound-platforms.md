# Colour + Sound for Short-Form, Platforms & Marketing

Rewritten 2027-01-02. Colour science: [39](39-colour-science.md) · grading workflow: [40](40-colour-grading-workflow.md) · practical recipes: [04](04-colour-grading.md) · sound design: [41](41-sound-design-and-scoring.md) · audio cheat sheets: [19](19-audio-and-platforms.md). Evidence labels: **[official]** platform/standard documentation · **[study]** peer-reviewed or measured test · **[consensus]** practitioner agreement, no controlled test · **[unverified]** SEO/guru claim — do not teach as fact. Platform behaviour changes; dates are given where it matters.

## 1. Principles

1. **The platform re-encodes everything.** Your export is an intermediate, not the deliverable. Grade and mix for the transcode: clean source, correct tags, no encoder-expensive noise/grain/oversharpening.
2. **Folklore is not a specification.** Where a platform publishes no number (Instagram/TikTok loudness, served bitrates), say so and use a labelled working target — never present a copied blog figure as a spec.
3. **Luminance separation survives; saturation and near-black detail do not.** Small-screen pop comes from a readable face, midtone contrast, controlled highlights and caption contrast.
4. **Design sound-on, legible muted.** Audio hook for hearers, premise readable in first frame + captions for everyone else. Neither-only design loses half the audience.
5. **Colour meaning is contextual** (category, culture, saturation, neighbours) — test in the actual feed, do not apply universal psychology charts.

## 2. Terminology

| Term | Meaning |
|---|---|
| Transcode / rendition ladder | Platform re-encode into multiple versions (device/resolution/network) |
| 4:2:0 chroma subsampling | Colour stored at quarter resolution of luma; delivery standard everywhere |
| Banding | Visible steps in a gradient after bit-depth/encoder starvation |
| SDR / HDR (PQ, HLG) | Standard / high dynamic range; PQ and HLG are the Rec. 2100 transfer functions |
| Tone mapping | Converting HDR luminance range to an SDR display's range (platform-chosen curve) |
| Gamut (Rec. 709 / P3 / Rec. 2020) | The set of colours a space can represent; tagging must match content |
| LUFS / dBTP / LRA | K-weighted loudness / true peak / Loudness Range — see [41 §3](41-sound-design-and-scoring.md) |
| Normalisation | Playback gain adjustment toward a reference loudness (often downward-only) |
| CVD | Colour-vision deficiency (mostly red-green: deuteran/protan) |
| Distinctive asset | A recognisable brand cue (shape, colour, type, sound) built by repetition |

## 3. Platform compression rewrites your grade

All platforms transcode to multiple renditions; a weak mobile connection can be served a far lower bitrate than you uploaded [official/consensus]. Meta's pipeline (Nov 2025) [official]: the client flattens the composition, the server makes consumer versions — an SDR version for non-HDR devices, VP9 for most players, and AV1 (with Dolby Vision metadata for iPhone HDR, §4) for the most popular videos. The goal is not maximum upload bitrate; it is a clean, correctly tagged source that does not make the encoder spend bits on noise, grain, oversharpening, unstable gradients, or unneeded resolution/frame-rate conversion.

- **4:2:0 delivery** is invisible on natural images and breaks small saturated red/magenta/blue/green text, thin coloured lines/logos, neon/LED, key edges and fine coloured patterns. Never put essential information on a thin saturated stroke: thicker strokes, luminance contrast, dark outline/plate, white/black text with colour as accent only [consensus].
- **Banding**: an 8-bit gradient (sky, fog, backdrop, vignette, blurred background, dark wall) stretched by grading and starved by the encoder (flat areas get few bits) shows steps after transcode — worst in skies/ sunsets, dark interiors, synthetic gradients, heavy vignettes, lifted Log, slow fades. Mitigate: 10-bit capture/grade, gentler stretches on 8-bit, very fine dither, subtle texture instead of a perfect synthetic gradient, do not crush-then-lift shadows, test the actual uploaded/private version. Honest conflict: fine grain hides banding but heavy grain is encoder-expensive and may be removed or turn to mosquito noise — the amount is content-dependent; test [consensus].

### What each platform actually publishes

| Platform | Published [official] | Not published |
|---|---|---|
| YouTube | Upload encoding recommendations + HDR requirements (below) | Loudness target (measured ≈ −14 LUFS, §8); served bitrates |
| Instagram | Reels ≥30 fps, ≥720 px, ratio 1.91:1–9:16; creator guidance: export 2K/HDR/60 fps from Edits, playback prioritised up to that; API publishing: 1080×1920 recommended (540×960 min), 24–60 fps, H.264/H.265, AAC ≥128 kbps 48 kHz stereo | Served bitrate ladder; loudness target number |
| TikTok | 9:16 recommended; Studio web ≥720×1280, MP4/WebM; developer API: MP4/WebM/MOV, H.264 recommended (H.265/VP8/VP9 accepted), 23–60 fps, 360–4096 px/side, ≤4 GB; ads: ≥540×960, ≥516 kbps (a minimum, not quality guidance) | Organic served bitrates; loudness target |

- **YouTube upload recommendations** [official] (not served bitrates; no limit is *required*): SDR 720p 5/7.5 Mbps, 1080p 8/12, 1440p 16/24, 4K 35–45/53–68 (standard/high frame rate); HDR 1080p 10/15, 1440p 20/30, 4K 44–56/66–85. MP4 faststart, H.264 High, closed GOP at half frame rate, 2 B-frames, CABAC, VBR 4:2:0, SDR tagged BT.709, AAC-LC/Opus 48 kHz (128 kbps mono / 384 kbps stereo). Uploading above the table cleans the transcoding source; it does not force a served bitrate. "Upload 4K to unlock better compression" is an empirical workaround (higher-resolution uploads historically received VP9/AV1 renditions), not a guarantee [consensus].
- **Instagram** [official + consensus]: no published served-bitrate table. **Correction to the earlier draft of this guide:** Meta's creator guidance (reported Dec 2026) now recommends exporting **2K, HDR, 60 fps from the Edits app**, with playback prioritised up to those settings and priority processing for direct Edits shares — so "1080×1920 SDR is the Instagram spec" is stale as *Meta's advice*, though it remains a safe cross-platform master. Practitioner start for a cross-posted file: 1080×1920, native frame rate (30 or 60), H.264 High, Rec. 709, 8-bit 4:2:0, ~10–20 Mbps VBR (not a Meta spec) [consensus]. Exact-cap SEO claims (3.5/6 Mbps caps, ΔE skin-shift figures, "zero transcoding" command lines) are **[unverified]**. "Upload at highest quality" prevents client/data-saver reduction, not server transcoding. Correct limited-range tagging matters, or blacks wash/crush regardless of grade.
- **TikTok** [official + consensus]: no universal organic spec; the 516 kbps figure is a non-Spark ad minimum. Practitioner export: 1080×1920 H.264, 30 fps, 8–12 Mbps (60 fps/heavy motion 12–16, some use 15–25), AAC 48 kHz 128–320 kbps [consensus]. Served copies are often a few Mbps and vary by device/network/account/region/ content; a single 2.1 Mbps test does not define the ladder. Note TikTok's own pages disagree with each other (web-upload length/file-size differ between Help and Creator Academy, checked Nov–Dec 2026) — cite the route, not just the number.
- **Compression-aware colour** [consensus]: midtone contrast survives better than near-black/near-white detail; skin is the believability reference — protect it before saturating backgrounds; pull extreme reds/blues back (they clip/bleed after 4:2:0) instead of raising global saturation. Avoid pure-black backgrounds with subtle dark-grey detail, unplated white text on bright sky, neon-on-neon, sharpening halos, noisy low-light + strong LUT, smooth gradient + vignette, and colour-only distinctions (§6).

## 4. HDR per platform (a decision, not a default)

- **YouTube** [official]: Rec. 2020 primaries/matrix, PQ or HLG (Rec. 2100), 10/12-bit, HDR metadata required; VP9 Profile 2 / AV1 / HEVC recommended (ProRes, DNxHR HQX, 10-bit H.264 also carry it at high bitrate). YouTube transcodes HDR and auto-converts to SDR; HDR cannot be edited in the web editor. The SDR auto version is part of your deliverable — check faces, captions and highlights in SDR, not only HDR.
- **Instagram** [official]: HDR playback on iOS since 2022. Meta (17 Nov 2025) made Instagram iOS the first Meta app with end-to-end Dolby Vision: iPhone HDR arrives as HEVC Main 10 with Dolby Vision Profile 8.4 (HLG-compatible) + ambient-viewing (amve) metadata; Meta transcodes to AV1 Profile 10.4 carrying compressed metadata (~100 → ~25 kbps average) because VP9 cannot carry it and Meta does not deliver HEVC. Dolby's FAQ (circa Oct 2026) listed iOS upload/share/playback as supported and Android as not yet — **recheck before teaching current Android status** [unverified as of this rewrite]. In-app capture is not the iPhone Camera Dolby Vision path; Edits/CapCut/LumaFusion/Resolve/FCP routes vary. SDR viewers get a tone-mapped version that can go bright, dark or desaturated. Meta's creator guidance to export HDR from Edits (§3) is advice for its own pipeline, not proof HDR wins for every clip.
- **TikTok**: HDR playback exists; no complete creator upload spec was found in late 2026 [unverified]. HLG/Dolby Vision may tone-map inconsistently (washed/blown). Safe default: deliberate SDR Rec. 709 conversion, approved by eye.
- **Use HDR only if** genuinely captured/graded HDR + metadata preserved + platform documents the path + SDR version checked + captions legible in both + benefit outweighs inconsistency. Ordinary talking/office/travel/ meme content: controlled SDR 709 is more predictable [consensus]. HDR ≠ more saturation; it is larger luminance/ colour volume with display-dependent mapping. See [39](39-colour-science.md) for PQ/HLG science.

## 5. Phone displays and grading for small screens

You do not control the viewer's screen [consensus, device specs official]:
- Display P3 panels show more saturated reds/greens than Rec. 709; correctly managed 709 should not oversaturate on P3. Failures come from mistagging (P3 tagged 709 or vice versa), preview transform ≠ export transform, platforms stripping/misreading metadata, and vivid Android modes. Android variation is much larger than iPhone (panel, calibration, vivid modes, blue-light filters).
- Brightness: iPhone 14 ≈ 800 nits typical / 1200 HDR peak; 15/16 ≈ 1000 / 1600 / 2000 outdoor [official specs]. Peak ≠ sustained full-screen; auto-brightness, heat, battery, ambient light and average picture level all change output. Outdoor reflections kill shadows even at 2000 nits; low bedtime brightness kills dark detail; OLED true black makes lifted grades look grey, cheap LCD raises blacks.
- True Tone (default on) shifts white point with ambient light; Night Shift warms/oranges on schedule, mutes blues, alters skin/white balance. Precise blue-vs-teal or exact-neutral distinctions are fragile. Grade with both off; simulate the audience with both on.

**Grading order** (detail in [40](40-colour-grading-workflow.md), recipes in [04](04-colour-grading.md)): exposure (face readable, highlights unclipped) → white balance → contrast/black/white → shot-match skin-first → look/LUT → platform-proof (captions, gradients, saturated colours, shadows). A look on uncorrected footage amplifies errors. Practitioner starting points [consensus; editor sliders, not transferable literally]: neutral daylight exposure +0.1 stop, contrast +8, highlights −12, shadows +10, temperature +4, saturation +6, subtle S-curve, total saturation change under ~15%; preset/filter intensity 40–70%, not 100%; lift absolute black ~2–3% where near-black blocking bites. Skin at ~60–70% luma is one talking-head workflow's anchor — never a rule for lightening darker skin to a single target. There is no scientific "+X% saturation for phones" rule [unverified where claimed]: OLED/P3 + vivid modes are already aggressive, compression bleeds saturated edges, skin goes orange/red, and clothing/background start fighting the face and captions. **Display-proof checklist:** 100% brightness indoors · ~50% · low in a dark room · bright/outdoor if likely · True Tone on · Night Shift on · a second phone, preferably Android · thumbnail/grid size · muted, captions only · after the platform upload, not only the export.

## 6. Captions, WCAG and colour-vision deficiency

WCAG 2.2 (W3C Recommendation, Oct 2023) [official] — written for the web, still the best numerical floor for burned-in captions. Contrast ratio = (L1 + 0.05)/(L2 + 0.05) from relative luminance; ratios are **not rounded** (4.499:1 fails 4.5:1).
| Criterion | Requirement |
|---|---|
| 1.4.3 Contrast (Minimum), AA | Normal text ≥4.5:1; large text (≥18 pt, or 14 pt bold ≈ 24 px / 18.5 px) ≥3:1 |
| 1.4.6 Contrast (Enhanced), AAA | Normal ≥7:1; large ≥4.5:1 |
| 1.4.11 Non-text Contrast, AA | UI components and meaningful graphics ≥3:1 against adjacent colours |
| 1.4.1 Use of Colour, A | Colour is never the only means of conveying information |

A moving background invalidates single-frame checks. Robust caption design [consensus]: white on an opaque black/dark plate (~21:1 for pure white on pure black), black on a light plate, or a strong outline + shadow; the active-word highlight must still pass (white → low-contrast yellow/grey fails); keep captions away from platform UI and from mouth/eyes; test at phone size. Example: Okabe–Ito yellow #F0E442 is 15.88:1 on black but 1.32:1 on white — a highlight on a black plate works, yellow over bright sky does not. CVD [study]: ~8% of men and ~0.5% of women of Northern European ancestry have congenital CVD, mostly red-green (deuteran/protan); roughly 1/12 Caucasian, 1/20 Asian, 1/25 African men (Okabe–Ito). Red/orange/green/brown converge; blue-yellow deficiency is rare. Okabe–Ito palette (hex; contrast on white/black): orange #E69F00
2.25/9.32, sky blue #56B4E9 2.31/9.10, bluish green #009E73 3.42/6.14, yellow #F0E442 1.32/15.88, blue #0072B2
5.19/4.05, vermilion #D55E00 3.87/5.43, reddish purple #CC79A7 3.06/~6.9, black #000000 21/1. Blue-vs-orange is the most robust pair. Never red-vs-green as the sole distinction (wrong/right, before/after, teams, chart lines, speakers) — add labels, icons, position, shape, underline, pattern or luminance difference. CVD-safe ≠ WCAG-readable: orange/sky/yellow fail normal-text contrast on white. Speakers: name labels/positions/icons, or white text with blue/orange underline + label — not red/green text.

## 7. Colour psychology and brand colour: evidence vs guru

**Supported** [study]:
- Hue systematically associates with brand personality in controlled logo/brand ratings (Labrecque & Milne, 2012: red–excitement, blue–competence; saturation and value matter too), and *fit* matters (functional products suit functional colours, sensory-social products suit sensory-social colours; Bottomley & Doyle). These are ratings, not proof that a blue background lifts watch time or sales by a fixed %.
- Colour–emotion associations are broadly shared: Jonauskaite et al. (2020), 4,598 participants, 30 nations, 22 languages, 20 emotions × 12 colour terms, average pattern similarity r = .88 — and nation still predicts differences beyond the universal pattern. It is an association task, not evidence that exposure causes the emotion or a purchase.
- Colour-in-context (Elliot & Maier): red signals danger in achievement settings and attraction in romance; blue is a first-place ribbon and spoiled meat. Category, culture, saturation, lightness, neighbours and history change the meaning.
- Effects shrink under scrutiny: a meta-analysis of red-before-test performance (Gnambs, 2020; 67 effects, 38 samples) found no significant anagram/knowledge effect and no evidential value after bias correction. Red-attraction meta-analytic effects are small (d ≈ 0.26 men rating women, 0.13 women rating men, possibly declining) — no basis for promising a red outfit/background transforms performance.

**Rejected / quarantined** [unverified]: "62–90% of snap judgements are colour alone" (Singh 2006 abstract, no body citation), "85% choose primarily by colour" (no primary study), "colour increases brand recognition by 80%" (unattributable), "red buttons +21% urgency" (one specific A/B test, contrast confound), universal emotion charts, exact conversion hex codes. No peer-reviewed universal conversion hex exists. Attention is usually **contrast, not hue magic**: local deviation in luminance/saturation, size, motion, faces, text, position. Red pops on blue/grey because it differs; on an all-red page red stops deviating. Thumbnail/opening question: what is the highest-contrast recognisable element at small size? **Brand colour** [study]: colour alone is a weak distinctive asset — Phua et al. (2026), 1,162 assets / 21 categories / 4 countries / 9 years: shape/logo ≈ 40% Fame / 71% Uniqueness, colour ≈ 12% / 39%, average asset 26% / 54%. Colour supports recognition; shape, typography, layout, character, phrase and sound must reinforce it. Repetition builds familiarity with inverted-U diminishing returns (meta-analysis: 81 papers, 268 curves): consistent cues, varied executions; a palette change resets learning, identical composition wears out. Creator system [consensus]: one signature accent + caption plate/highlight treatment + type style + opening-frame layout habit + sound/voice habit + profile/cover treatment. Do not force every scene into the brand colour; use it in captions/props/clothing/background accent/cover/end frame where the footage is unharmed. Mistakes: a competitor-owned colour, five colours with no hierarchy, shade drift across templates, caption-contrast failure, colour-only consistency while font/layout/thumbnail change every post, copying a famous brand's colour and expecting its associations.

## 8. Audio hooks, trending audio, loudness and the muted myth

### Loudness: what is official, measured, or unknown
Measurement method: [41 §3](41-sound-design-and-scoring.md). Broadcast reference: EBU R 128 −23.0 LUFS ±0.5 LU, ≤ −1 dBTP [official] — not a social target.
| Platform | Status | Evidence |
|---|---|---|
| YouTube | No published target; playback reference measured ≈ −14 LUFS, louder turned down, quieter **not** turned up | Measured since 2019 (Shepherd/MeterPlugs); "Stats for nerds" shows content loudness vs −14.0 target. Stable volume is a separate viewer feature [official] that balances quiet/loud parts dynamically — do not confuse the two |
| Instagram | No published number; normalisation exists and is adaptive | Meta Engineering (11 Apr 2023) [official]: Reels/Stories use xHE-AAC loudness metadata, bringing average loudness to a common target and managing dynamic range per playback environment (headphones/speaker/noise) on the client. Target value not stated |
| TikTok | No published spec; third-party claims disagree | 2026 mastering blogs assert "−14 LUFS, −1 dBTP" as fact; others (2026) say the effective zone is −14 to −16 and varies by device/app version; careful reviews state no spec exists. **Treat "TikTok normalises to −14" as [unverified]**, not a platform fact |

**Working master** [consensus]: −14 LUFS integrated, ≤ −1 dBTP is the safest single social master — it sits at YouTube's measured reference, inside every claimed TikTok/Reels zone, and leaves codec headroom. It is a convention, not an official Instagram/TikTok specification. Louder than −14 gains nothing where normalisation applies and sacrifices dynamics; quieter risks being buried where nothing turns it up. Short-form integrated loudness is sensitive to a loud intro, long silence, or a music-only ending vs perceived speech level — check short-term loudness of the hook too. A clean −15 LUFS voice beats a distorted −13. Deliver 48 kHz; check phone, earbuds, low volume, mono, and the actual upload. Mistakes: 0 dBFS sample peaks with no true-peak headroom; voice and music normalised separately then clipping when combined; watery/lispy over-noise-reduction; bass that disappears or distorts on a phone; stereo that cancels in mono; clip-to-clip volume jumps; trending audio at full volume under speech. Music under speech [consensus]: ~6 LU below dialogue integrated loudness while speaking (~3 LU in gaps) — note guides 11/19 quote 12–18 dB peak/momentary separation, a different measurement; both aim at dialogue clearly on top, judge by ear and meter, genre-dependent; mobile-editor percentages (voice 100, music 20–30 with ducking, FX ~40) are not standardised — judge by ear and meter. Ducking recipes: [41 §8](41-sound-design-and-scoring.md).

### Hooks and trending vs original audio
Instagram ranking predictions include reshare, watch-through, like and going to the audio page [official-ish, platform statements], so audio is ranking-relevant behaviour and reuse creates a discovery surface; watch time, likes/reach and sends/reach are the signals its head names. Audio influences all of them: stop the swipe, recognition/curiosity, completion/loop, sendability, audio-page tap. Audio-page mechanics: recognition before the picture is understood, a reuse inventory, cohort matching, format signalling (the expected joke/transition/lyric template), original-audio ownership/attribution if reused. **Not established** [unverified]: trending-audio boosts of +68% views / +48% reach / +120% completion / 2.5–4× or 8×, an ideal 3,000–15,000 creations window, and layering a trend at 1–3% under voiceover "for categorisation" — no platform controlled studies traced. Audio stacking also risks an unrecognised tag, a muddy mix, a manipulation appearance, and licensing still applies; an inaudible trend gives no creative benefit. Hook jobs in the first seconds: spoken promise/question, recognisable lyric/SFX, a drop on the visual reveal, unusual voice/texture, silence → sharp sound, loop ending → beginning, familiar trend with a new payoff. Checks: phone speaker in a noisy room; speech immediate, no dead air; first beat/lyric on the first meaningful visual change; music not competing in speech frequencies; clean loop; sense when muted. Trending/library audio: recognition, audio-page discovery, format expectations, early momentum vs saturation and comparison, fit, business-use licensing, regional muting/unavailability, borrowed identity. Original audio: ownable voice/phrase, reuse attribution, no trend dependence, comedy timing fit — against no recognition, full dependence on hook/share/completion, and exposed recording quality.

### The muted myth
"85% watch without sound" [unverified as a general claim] traces to Digiday, 17 May 2016: LittleThings/Mic reported ~85% for *their own* Facebook content, PopSugar 50–80%, MEC client branded content 85–90% — not Facebook-wide, not TikTok/Reels/Shorts in 2027, and partly an artefact of muted-autoplay defaults. Context: Verizon/Publicis (2019, n = 5,616 US 18–54) found 69% sound-off in public, 25% in private; Facebook's 2016 internal captioned-ads figure (+12% view time) has unpublished methodology; Meta reported (Nov 2024) >75% of Reels views sound-on [official, platform-reported, directional] — directly contradicting the 2016 figure for modern Reels. Design sound-on and muted-legible (§1.4): accurate captions, visual action not lyric-dependent, no essential information audio-only or tiny-text-only.

## 9. Meta Edits app: colour/audio (verify in the installed app)

Launched 22 Apr 2025, iPhone/Android, free [official/consensus]; rollout of individual features is uneven by platform, region and version — verify before writing step-by-step instructions. Colour: filter presets (30+ reported), Adjust, white balance, HSL, colour wheels, curves, auto brightness/colour in later versions, effects/ transitions, green screen/cutout/overlay, Apply All in some versions, Kits saving colours/text/caption styles/ audio, capture resolution/frame-rate/dynamic-range controls, export up to 4K60 + HDR reported, no watermark. Meta's creator guidance recommends 2K/HDR/60 fps export and direct sharing for priority processing (§3). Mac version reported Nov 2026: multi-track, keyframes, waveforms, wheels/curves, log conversions, imported LUTs/ fonts, shortcuts, direct publish including Trial Reels, 4K no watermark, Apple silicon. Mobile LUT import, adjustment layers and speed curves are uneven across builds [unverified per-build]. Captions/text: auto captions (multi-language), 30+ styles, 250+ fonts / 50+ animations reported Dec 2026, presets, bilingual captions, bulk typo/timing edit, punctuation/title-case/profanity controls, colour/style/ animation/highlight, safe-zone guides, teleprompter. Audio: Instagram library (trending/royalty-free), import audio, SFX, voiceover + teleprompter, beat markers, Voice Enhance/noise reduction including on voiceover, Auto Adjust Audio in newer versions (balance + noise), saved audio Ideas, waveforms on Mac. Unofficial guides claim loudness matching and ducking at music 20–30% / voice 100% / FX 40% — not clearly Meta-documented [unverified]; mark verify-in-app. Voice Enhance around 65–70% suits a typical room in tutorials; start lower. Over-processing sounds thin/hollow/watery, lisps S/T/F, and makes the noise floor jump at cuts; it cannot repair clipping, echo, wind or a covered mic. **Workflow:** match exposure/white balance before any filter → filter at reduced intensity → HSL/wheels/curves to protect skin and restrain problem colours → save as a Kit → clean voice before music → library audio inside Edits/Instagram where tagging matters (imported audio is not auto-tagged) → duck/ride music under speech → captions corrected for names/numbers in a contrast-passing style (§6) → safe zones → preview muted, sound-on, low-brightness, phone-speaker → export at the highest *appropriate* quality (4K/HDR is not automatically better Reels delivery for a cross-posted file; §3–4).

## 10. Decision tables

| Decision | Choose | When |
|---|---|---|
| Cross-posted master | 1080×1920, native fps, H.264 High, Rec. 709 SDR, 8–16 Mbps, AAC 48 kHz, −14 LUFS / ≤−1 dBTP | One file for Reels + TikTok + Shorts [consensus] |
| Instagram-only via Edits | 2K, HDR, 60 fps export, share direct | Meta's own guidance; check SDR viewers' tone-mapped version [official advice] |
| HDR upload | Only with real HDR capture/grade + metadata + SDR checked | Otherwise deliberate SDR 709 (§4) |
| Caption highlight | Yellow/white on black plate | Never unplated over bright/moving background (§6) |
| Two-category graphic | Blue vs orange + labels | Never red vs green alone (§6) |
| Brand colour | One accent + type/layout/sound system | Colour alone is a weak asset (§7) |

## 11. Common mistakes and advanced practice

High-cost mistakes: folklore taught as specification (exact Instagram/TikTok bitrate caps, loudness targets, trend multipliers — invented or copied); accidental HDR from a phone default; grading only on the editor preview; psychology charts used as conversion laws; unplated caption colour; red/green meaning; brand colour without a system; loudness chasing past the normalisation reference; music competing with speech; mute-only or sound-only design; 100% cinematic LUT in mixed light; temperature jumps between clips; crushed "cinema" blacks for outdoor viewing; lifted fog on OLED; global saturation instead of fixing the problem colour; sky protected while skin goes orange/green; grading with Night Shift on (you add excess blue); heavy grain + sharpening + saturation before a low-bitrate transcode. Advanced [consensus]: a personal test chart (face, sky gradient, dark room, saturated red/blue clothing, white text, yellow highlight, fine pattern, moving background) uploaded per platform and compared as served; separate presets for Instagram SDR / TikTok SDR / YouTube SDR / intentional YouTube HDR / archive; a repeatable stack or Kit recording filter intensity, white balance and caption style; CVD + greyscale simulation before charts, comparisons or colour-coded captions; LUFS/true-peak measurement instead of waveform height; a log of audio source, trend age, reuse count, hook, completion, sends/reach and audio-page taps (local data beats generic multipliers); A/B one variable at a time, knowing small samples cannot prove causality under distribution noise.

## 10b. Applications: three worked workflows

### Workflow A — one master, three platforms (cross-post)
1. Grade SDR Rec. 709 from a 10-bit source; protect skin, restrain extreme reds/blues, plate captions (§5–6).
2. Export 1080×1920, native frame rate, H.264 High, 4:2:0, ~10–16 Mbps VBR, faststart, correct limited-range tags.
3. Audio AAC 48 kHz stereo; mix to −14 LUFS integrated, ≤ −1 dBTP; check hook short-term loudness (§8).
4. Display-proof: 100% / 50% / low brightness, True Tone + Night Shift on, second (Android) phone, grid size.
5. Upload privately/unlisted where possible; compare the served version for banding, caption contrast, sibilance.
6. Log served quality notes per platform; adjust the preset, not each clip from scratch.

### Workflow B — Instagram-only via Edits (Meta's guidance path)
1. Record up to 4K60 HDR if the phone supports it; lock focus/exposure for talking shots.
2. Edit in Edits; match exposure/white balance before filters; filter at 40–70% intensity; save a Kit.
3. Library audio inside Edits/Instagram if audio-page tagging matters; imported audio is not auto-tagged.
4. Export 2K / HDR / 60 fps per Meta creator guidance and share directly for priority processing (§3).
5. Verify the SDR/tone-mapped version on a non-HDR or Android device before committing the series to HDR.
6. If the same clip must cross-post, fall back to Workflow A rather than shipping HDR everywhere.

### Workflow C — caption and colour accessibility pass
1. Captions white on opaque dark plate (or black on light); active-word highlight re-checked for ≥4.5:1.
2. Any two-category colour coding switched to blue vs orange plus a label/icon/position cue (§6).
3. Greyscale simulation: if meaning disappears, colour was the only cue — fix before export.
4. CVD simulation (deuteran/protan): check charts, comparisons, speaker colours, before/after pairs.
5. Phone-size muted watch: premise readable from first frame + captions alone.
6. Sound-on watch at low volume on phone speaker: hook, speech intelligibility, loop point.

### Quick diagnostic table
| Symptom after upload | Likely cause | First fix |
|---|---|---|
| Sky/dark gradient steps | 8-bit stretch + encoder starvation | 10-bit grade, gentler stretch, fine dither |
| Red text/logo bleeds | 4:2:0 chroma resolution | Thicker stroke, luminance contrast, plate |
| Washed or crushed blacks | Range/tag mismatch (709/P3/HDR) | Correct tags; check preview vs export transform |
| Skin orange, background fine | Global saturation | Hue-vs-sat restraint, protect skin (§5) |
| Voice buried under trend | Bed level + speech-band masking | Duck 6–10 dB, spectral pocket 1–4 kHz |
| Quiet vs neighbouring clips | Master below normalisation reference | Re-measure integrated; aim −14 LUFS (§8) |
| HDR clip dull on Android | Tone mapping / metadata path | Approve SDR version or ship SDR master (§4) |

- Re-verify platform claims quarterly: served ladders, HDR paths and app features change without notice.
- Keep one dated note per platform change you observe; local served-version evidence beats copied blog figures.
- When official guidance and your served test disagree, trust the test for your account/device/region and label both.

## 12. Confidence

- **Knows**: 4:2:0 failure modes; bit-depth banding; YouTube's official upload/HDR tables; Instagram's Dolby Vision iOS pipeline (Nov 2025) and 2K/HDR/60 creator guidance; TikTok's published limits vs its unpublished loudness/served bitrates; WCAG 2.2 ratios and the no-rounding rule; CVD/blue-orange; colour-in-context and the r = .88 limits; −14/−1 as a labelled convention with per-platform evidence status; the 85% muted myth vs >75% sound-on platform report.
- **Can execute with testing**: Instagram/TikTok export starts, small-screen intensity/black lift, Edits workflow, ducking levels, brand-colour system, HDR-vs-SDR per clip, caption contrast/CVD checks.
- **Not tested / would be overclaiming**: exact served bitrate ladders; TikTok's true normalisation behaviour; current Android Dolby Vision status on Instagram; Edits ducking/loudness features in every build/region; trend multipliers and creation-count windows; any saturation % guaranteeing retention; any psychology % promising purchases, recognition or watch time.

## References

- YouTube recommended upload encoding settings [official]: https://support.google.com/youtube/answer/1722171?hl=en&ref_topic=6186129&sjid=14864989882238197066-NC#zippy=%2Cbitrate
- YouTube HDR upload requirements [official]: https://support.google.com/youtube/answer/7126552?hl=en
- Meta Engineering, HDR/Dolby Vision on Instagram iOS, 17 Nov 2025 [official]: https://engineering.fb.com/2025/11/17/ios/enhancing-hdr-on-instagram-for-ios-with-dolby-vision/
- Meta Engineering, xHE-AAC loudness management, 11 Apr 2023 [official]: https://engineering.fb.com/2023/04/11/video-engineering/high-quality-audio-xhe-aac-codec-meta/
- EBU R 128 loudness [official]: https://tech.ebu.ch/docs/r/r128v4_0.pdf · ITU-R BS.1770: https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1770-3-201208-S!!PDF-E.pdf
- WCAG 2.2 [official]: https://www.w3.org/TR/2021/WD-WCAG22-20210521/ (contrast criteria unchanged in the 2023 Recommendation)
- Jonauskaite et al. (2020), colour–emotion, 30 nations [study]: https://pubmed.ncbi.nlm.nih.gov/32900287/
- Okabe–Ito palette values/contrast [study-derived]: https://lucky.graphics/learn/color-blind-friendly-palette-hex-codes-guide-2026/
- YouTube loudness measurement history [consensus/measured]: https://perchsight.com/blog/audio-loudness-lufs-for-video
- TikTok loudness claims, shown as disagreement [unverified]: https://jsm-loudness.com/articles/tiktok-loudness · https://mixingandmastering.ai/blog/lufs-for-tiktok-and-reels
- Cross-links: [04 Colour Grading](04-colour-grading.md) · [19 Audio & Platforms](19-audio-and-platforms.md) · [34 Sound Editing](34-sound-editing.md) · [39 Colour Science](39-colour-science.md) · [40 Colour Grading Workflow](40-colour-grading-workflow.md) · [41 Sound Design & Scoring](41-sound-design-and-scoring.md)
