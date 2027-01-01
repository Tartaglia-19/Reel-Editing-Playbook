# Captions: The Practical System

The standalone build guide: words → timing → ASS style → burn-in → QA, for 1080×1920 short-form. Deep theory lives elsewhere and is not repeated here: reading-speed science and hook text in [44-attention-retention-science.md](44-attention-retention-science.md) §6, type hierarchy and safe areas in [46-social-formats-typography-marketing.md](46-social-formats-typography-marketing.md) §2, animation principles in [33-motion-graphics-and-animation.md](33-motion-graphics-and-animation.md), accessibility/SDH definitions in [49-production-creative-accessibility.md](49-production-creative-accessibility.md) §7. Evidence labels: **[OFFICIAL]** publisher guide · **[STANDARD]** WCAG · **[PRACTICE]** convergent craft rule · **[UNVERIFIED]** plausible, not confirmed against a primary source — test before trusting.

## 1. The pipeline, end to end

```
final audio (locked edit) → word timing → corrected words → caption cards → .ass → ffmpeg ass= burn-in → QA on final file
                                                              ↘ .srt/.vtt sidecar (same timings, plain text)
```

1. **Lock the edit first.** Caption timing is worthless if the cut moves afterwards. Caption the exported picture's audio, or re-run alignment after any timing change. [PRACTICE]
2. **Extract clean audio** for recognition: mono WAV, 16 kHz is what Whisper-family models expect internally; keep the original mix for the render. Music under speech is the top cause of bad word times — align against the voice stem if you have one. [PRACTICE]
3. **Get word timings** (§2), **fix the words** (§2), **chunk into cards** (§3), **style in ASS** (§4), **burn in** (§4.3), **QA the rendered file, not the project** (§9).

### 2. Timing: transcription vs script words
- **Script exists (voiceover, explainer):** the script is the text; recognition supplies *timing only*. Never ship ASR spelling of names, numbers or negations — a dropped "not" reverses meaning.
- **No script (talking head, interview):** ASR drafts the words; a human pass fixes names/numbers/negatives before styling. Auto-captions are a draft, never the deliverable. [OFFICIAL: Netflix SDH accuracy rules]
- **faster-whisper** (CTranslate2 Whisper): `model.transcribe(audio, word_timestamps=True, vad_filter=True)`. Word times come from cross-attention alignment — good to roughly a frame or two on clean speech, drifty in noise/music. `vad_filter` (Silero VAD) drops non-speech so the model does not hallucinate words into silence.
- **WhisperX**: same transcription, then a wav2vec2 **forced-alignment** pass re-times each word against the waveform; use it when karaoke highlight visibly leads/lags the voice. Needs a per-language alignment model. Published benchmark: ±200 ms word-timestamp precision 70.5% → 84.1% vs plain Whisper on multi-speaker audio (Bain et al., INTERSPEECH 2023, via secondary summary — treat as directional, not a guarantee). [UNVERIFIED in this pass: not re-read from the paper]
- **Other forced aligners** when you already have a trusted transcript: Montreal Forced Aligner (Kaldi GMM-HMM, pronunciation dictionary, phone+word TextGrids; heavyweight, best boundaries), aeneas (TTS + DTW, sentence level, ageing), torchaudio CTC forced alignment (needs a CTC model + tokenised transcript). For reels, WhisperX is the practical default; MFA only if you need phone-level precision. [PRACTICE]
- **Aligner failure mode:** forced alignment trusts the transcript completely. If the spoken words differ from the script (ad-lib, retake), it will still place every scripted word somewhere — producing confident, wrong times. Diff ASR words against script words first; investigate mismatches before aligning. [PRACTICE]

## 3. Timing maths
- **CPS (characters per second)** = characters incl. spaces/punctuation ÷ seconds on screen. Netflix English: ≤20 CPS adult, ≤17 CPS children, ≤42 chars/line, ≤2 lines. [OFFICIAL] BBC: 160–180 wpm ≈ 0.33–0.375 s/word, ~0.3 s/word minimum. [OFFICIAL, via BBC guidelines summaries] Working target for reels: **≤17 CPS, 20 = hard ceiling** — cold, muted, second-language viewers included.
- **Worked example:** "nobody watches a boring opening twice" = 37 characters. At 17 CPS it needs 37 ÷ 17 = **2.18 s**; shown for 2.2 s it runs at 16.8 CPS ✓; shown for 1.4 s it is 26.4 CPS ✗ — condense the text or split the card, never shrink the font to fit.
- **Duration floor/ceiling:** 5/6 s (0.833 s) minimum, 7 s maximum per card. [OFFICIAL: Netflix] A one-word card ("yes") still gets ~0.83 s unless it is a word-pop beat (§4.3), where the *phrase* is the card.
- **Lead-in:** sentence cards appear on the speech onset (Netflix timing tolerance is 1–2 frames). Karaoke/word-pop cards may appear **80–120 ms before** the first word so the eye lands before the voice — but the *highlight* must land on the spoken word, never early; highlight lag >150 ms reads as broken. [PRACTICE; 100 ms house standard in guide 44]
- **Gaps between cards:** minimum 2 frames (83 ms @24 fps, 67 ms @30 fps) so the change registers. Gaps of 3–11 frames @24 fps look like flicker — close them to 2 frames ("chaining") or extend to ≥0.5 s. [OFFICIAL: Netflix timing] A deliberate pause gap (BBC) should be ≥1 s, preferably 1.5 s, or none.
- **Chunk size:** sentence style ≤42 chars/line, ≤2 lines (vertical: BBC allows ~25 chars/line at 90% width, up to 3 lines — but platform UI makes 2 short lines the reel default). Karaoke/pop style: 3–7 words per card, 3–4 words per line, one idea per card. [OFFICIAL + PRACTICE]
- **Line breaks:** break after punctuation, before conjunctions/prepositions; never split article|noun, adjective|noun, first|last name, pronoun|verb. Prefer a bottom-heavy pyramid (shorter top line, but not 1–2 words alone). Use a hard break `\N` in ASS; do not trust auto-wrap. [OFFICIAL: Netflix]

## 4. ASS styling (the part SRT cannot do)
ASS (Advanced SubStation Alpha, `ScriptType: v4.00+`) is rendered by **libass**; it carries fonts, colours, outline, position and karaoke timing in one text file. Set the script resolution to the delivery size so pixels mean pixels:

```
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Caption,Montserrat ExtraBold,68,&H00FFFFFF,&H0000D4FF,&H00000000,&H66000000,-1,0,0,0,100,100,0,0,1,5,2,2,90,90,680,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:01.20,0:00:03.40,Caption,,0,0,0,,{\k35}nobody {\k40}watches {\k25}a {\k45}boring\N{\k40}opening {\k35}twice
```

- **Colours are `&HAABBGGRR`** — alpha, then blue-green-red (reverse of HTML). Alpha `00` = opaque, `FF` = transparent. Yellow `#FFD400` = `&H0000D4FF`. Getting this backwards is the classic red-text bug.
- **PrimaryColour** = fill after highlight / normal fill. **SecondaryColour** = fill *before* the karaoke highlight reaches the word. Set both explicitly; the ASS default secondary is red. In the example above the line starts yellow (secondary) and turns white word by word (primary) — swap the two values for white→yellow. Dim-unspoken variant: secondary = white at 60% opacity `&H66FFFFFF`.
- **BorderStyle 1** = outline + shadow (`Outline` = stroke px, `Shadow` = offset px, `BackColour` = shadow colour). **BorderStyle 3** = opaque box behind text (uses OutlineColour as box colour) — the scrim option.
- **Alignment** is numpad layout: 2 = bottom-centre, 5 = centre, 8 = top-centre. **MarginV** is distance from the anchored edge; MarginL/R inset the wrap box. Event-level margins override the style (0 = use style).
- **Bold** is `-1` on / `0` off in styles (not `1`). Fontsize is in script pixels at PlayRes — if PlayRes ≠ delivery size, everything scales and your numbers lie.

### 4.1 Karaoke `\k`
- `{\k<centiseconds>}` before each word/syllable: duration of *that* segment; segments accumulate from the event start. `\k40` = 0.40 s. The sum of `\k` values should ≈ event duration; tags never extend the event.
- `\k` = instant colour flip at segment start. `\kf`/`\K` = fill sweeps across the segment (sing-along feel). `\ko` = like `\k` but outline hidden until the segment starts. `\kt<cs>` = absolute segment start from event start (use to resync after a pause instead of padding with a huge `\k`).
- Compute `\k` from word times: `k_i = round((start_{i+1} − start_i) × 100)`, last word to card end. Rounding drift over a long card: recompute from absolute starts, do not chain rounded durations blindly.

### 4.2 Word-pop alternative (no karaoke fill)
One `Dialogue` event per word-step; the whole phrase stays visible, the active word is overridden: `{\1c&H0000D4FF&\fscx115\fscy115}watches{\r}` (`\r` resets to style). Animate the pop with a transform — times in **milliseconds**, unlike `\k`: `{\fscx80\fscy80\t(0,120,\fscx115\fscy115)}word`. Each event runs from its word's onset to the next word's onset. More events, but full control of scale/colour per word and no secondary-colour bookkeeping. Entrance 8–15 frames ease-out, exit 6–10 frames ease-in (guide 33); the text must be still while it is read.

### 4.3 Burn-in
`ffmpeg -i in.mp4 -vf "ass=captions.ass:fontsdir=./fonts" -c:v libx264 -crf 17 -preset medium -c:a copy out.mp4`
- Requires an ffmpeg build with `--enable-libass` (check `ffmpeg -buildconf | grep libass`).
- ASS names fonts, it does not embed them: install the font or pass `fontsdir`, else libass silently substitutes and line breaks move. Escape `:` and `\` in filter paths, or run from the file's folder.
- Use `ass=` for styled ASS. `subtitles=` converts other formats (SRT/VTT) to ASS and accepts `force_style='FontName=…,FontSize=…'` — fine for plain SRT, wrong tool for karaoke files. [PRACTICE]

## 5. Typography numbers (1080×1920)
- **Size:** BBC line height for 9:16 = 3.9–4.5% of frame height = **75–86 px line height** [OFFICIAL via summaries]. Working Fontsize: **60–72** sentence captions, **64–84** karaoke/pop (fewer words, bigger type). Below ~48 px (≈2.5% of height) captions die at phone size in motion. [PRACTICE]
- **Stroke/shadow:** Outline **4–7 px** at these sizes (≈6–9% of Fontsize), Shadow 2–3 px at 40–60% black, or BorderStyle 3 box at 45–60% black. Thin elegant strokes vanish over bright footage after compression.
- **Weight/case:** 700–800 weight, open-aperture sans; sentence case for sentences, ALL CAPS only for ≤4-word pop hooks. Letter-spacing `Spacing` 0–1; more slows word-shape recognition. [PRACTICE]
- **Safe zone:** design to the strict cross-platform box — top 269 px, bottom 672 px, sides 65 px free, i.e. caption block inside **y ≈ 269–1248**, clear of the right button rail (x ≳ 850 low in frame) and off faces/mouths (guide 46 §2.4). Hence `MarginV 680` with Alignment 2 above: text bottom ≈ y1240. Instagram-organic-only cuts can sit lower (MarginV ≈ 440–520) [UNVERIFIED: UI varies by app version — verify on a real phone in-app before posting]. Never place captions over the payoff object.

## 6. Colour and contrast
- WCAG 2.2 AA: **4.5:1** normal text, **3:1** large text (≥24 px, or ≥18.5 px bold); AAA 7:1 / 4.5:1. Ratios are not rounded up (4.499:1 fails). [STANDARD: SC 1.4.3/1.4.6]
- Computed pairs (relative-luminance formula, checked numerically): white on black **21:1**; `#FFD400` yellow on black **14.7:1**, on white **1.4:1** (invisible — yellow needs the dark stroke/box); white on 50% grey `#808080` **4.0:1** (fails AA normal, passes large); red `#FF3B30` on black **5.9:1**.
- Video background moves: judge contrast against the **brightest frame** under the caption, not the average. The stroke/box is what guarantees the ratio; fill colour alone never does. [PRACTICE]
- Colour-coding emotion (yellow curiosity / red shock / green win) is a house style, not evidence — and colour must never be the only carrier of meaning (WCAG 1.4.1): speaker identity, emphasis and state need position/label/weight backup for colour-blind viewers. Avoid red-vs-green as the sole distinction.
- One accent colour per video; highlight colour = the accent. Two colours + white maximum. [PRACTICE]

## 7. Burned vs sidecar vs platform auto-captions
| Route | Wins | Costs | Use when |
|---|---|---|---|
| Burned-in (open) | Exact style/timing everywhere; works muted in feed; survives reposts | Permanent; not toggleable/translatable/searchable; re-encode | Reels/Shorts/TikTok default |
| Sidecar SRT/VTT (closed) | Toggleable, translatable, searchable, accessible, restylable by viewer | Platform may ignore/restyle; no karaoke/pop styling | YouTube/long-form; always export alongside |
| Platform auto-captions | Zero effort; auto-translation | ASR errors, wrong names/negatives, platform timing/style, may double up with burned text | Fallback only; turn off if burned text exists |
Default deliverable: **burned ASS captions + sidecar SRT from the same timings + transcript** where the platform accepts it (guide 49 §7). Generate the SRT from the card list before styling, so both stay in sync.

## 8. Hinglish / multilingual notes
- **Pick the script before editing:** Roman Hinglish (Latin letters, Hindi words + English code-switching) is the short-form convention and keeps English words native; Devanagari suits formal/educational audiences and has settled spelling; mixed script unsettles reading at caption speed. Switching mid-file is the worst option.
- **Roman Hindi has no standard spelling — so lock a glossary.** Same word, same spelling, whole series: `main` (I) vs `mein` (in) · `hai`/`hain` · `nahi` · `kyunki` · `kaise`/`kya` · `bahut` · `zyada` · `lekin` · `aur` (not `or`). Find-and-replace variants (`kese`, `kyuki`, `nhi`) before styling. [PRACTICE]
- **Do not respell English words** phonetically, and do not translate: transliteration keeps the spoken words; translation changes them and breaks voice/text match. Brand names stay in their Latin spelling.
- **Recount CPS after transliteration:** Roman Hindi usually runs more characters than Devanagari for the same speech, so a converted file is a new file for timing QA. Code-switched ASR is its own failure mode — models anchored on Hindi mangle English words and vice versa; the script-words rule (§2) matters more, not less.
- **Devanagari rendering test:** complex-script shaping (matras, ligatures) depends on font + libass build. Render one test card with your exact font and inspect glyphs before committing a series. [UNVERIFIED for any specific build — test, do not assume]

## 9. QA checklist (on the final rendered file)
- [ ] Watch muted at phone size, full speed: every card readable in one glance, nothing behind UI/face?
- [ ] Watch with sound: highlight/pop lands on each spoken word; check first, middle and last card — constant offset = shift all cues; growing drift = fps/sample-rate mismatch, re-align, do not nudge.
- [ ] Names, numbers, negations, brand spellings correct; glossary spellings consistent (§8).
- [ ] No card >20 CPS, <0.83 s (sentence style), >2 lines, or overlapping the next card; gaps ≥2 frames.
- [ ] Brightest-frame contrast check; stroke/box present over sky/white scenes; greyscale pass still reads.
- [ ] Font actually rendered (compare letterforms vs the intended font — substitution is silent).
- [ ] Sidecar SRT timings match burned cards; auto-captions off where burned text exists.
- [ ] Extract 3–5 stills (`ffmpeg -ss <t> -frames:v 1`) at card midpoints and eyeball safe zones/line breaks.

## 10. Common mistakes
- Shipping ASR words unchecked (names/negatives wrong) · aligning a script the speaker did not follow.
- `\k` in milliseconds (10× too slow) or chained rounding drift · SecondaryColour left at default red.
- PlayRes ≠ delivery size, so Fontsize/Margins scale unpredictably · missing font silently substituted.
- Captions in the bottom UI band or over the mouth · white/yellow text on bright sky with no stroke.
- 25+ CPS verbatim walls · 200 ms flashing cards · hook text and captions competing simultaneously (guide 44).
- Style changing mid-video · emphasis on every word · three fonts / four reveal styles (guide 46).
- QA on the editor preview instead of the exported file; platform recompression then eats thin strokes.

## 11. Advanced
- **Speaker colour:** BBC prefers a colour per speaker; Netflix uses `-` hyphen, one speaker per line, with `-[Name]` identifiers when needed. [OFFICIAL] Combine: colour + label on first appearance, colour alone never carries identity (§6). In ASS: one style per speaker (`CaptionA`, `CaptionB`), same size/position.
- **SDH sound captions:** bracket meaningful non-speech — `[door slams]`, `[phone buzzing]`, `[music stops]` — only when it changes meaning or explains a reaction; lyrics italic with ♪ at both ends, no end-of-line period. [OFFICIAL: Netflix SDH] Keep SDH cues inside the same CPS budget; they compete with dialogue.
- **Emphasis without colour:** scale pop 110–120%, weight jump, or `\fsp` tightening on the payoff word only.
- **Two-track delivery:** burned pop captions for feed + clean sentence-style sidecar for accessibility/search; same word timings, different chunking. Do not burn both styles into one picture.

## References (opened 2027-01-02)
- Netflix Timed Text Style Guide: General Requirements — https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements
- Netflix English (USA) Timed Text Style Guide — https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide
- BBC Subtitle Guidelines v1.2.5 figures via CaptionCraft comparison (BBC primary PDF not opened) — https://www.captioncraft.studio/guides/subtitle-guidelines
- Aegisub ASS override tags — https://aegisub.org/docs/3.5/ass_tags/
- W3C Understanding SC 1.4.3 Contrast (Minimum) — https://w3c.github.io/wcag/understanding/contrast-minimum.html

## Confidence
- **Knows:** Netflix/BBC timing numbers, ASS style fields and `\k` semantics, WCAG ratios — verified against the sources above this pass; contrast pairs computed, not quoted.
- **Can execute:** faster-whisper → ASS karaoke → `ass=` burn-in pipeline (the stub this replaces was built from it); word-pop variant and sidecar export are standard extensions of the same code path.
- **Tested:** karaoke burn-in previously; this consolidated draft was **not** re-rendered end-to-end, and WhisperX/MFA accuracy figures, Instagram-organic MarginV range and Devanagari shaping are labelled [UNVERIFIED] above until a render test confirms them.
