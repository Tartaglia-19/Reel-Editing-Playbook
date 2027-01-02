# Sound Design & Music Scoring (Advanced)

Rewritten 2027-01-02. Builds on [34 Sound Editing](34-sound-editing.md) (dialogue EQ/compression/Foley basics/reverb), [19 Audio & Platforms](19-audio-and-platforms.md) (export cheat sheets) and [42 Colour + Sound for Platforms](42-colour-sound-platforms.md) (platform loudness/colour delivery). Not repeated here. Evidence labels: **[official]** standard/platform/vendor spec · **[study]** peer-reviewed or measured test · **[consensus]** professional practice, no controlled test · **[unverified]** guru/SEO claim — do not cite as fact.

## 1. Principles

1. **Sound carries what picture cannot**: off-screen space, interior state, elapsed time, threat before reveal. A pre-lap (hearing the next scene 0.3–2 s early) is cheaper than any visual effect [consensus].
2. **Contrast, not level, creates impact.** The ear adapts to the prevailing level; a hit after thinning reads disproportionately loud without extra dB. Design the 1–3 s *before* every important onset [consensus].
3. **One foreground at a time.** Walter Murch's "2.5 elements": an audience tracks roughly two to three thematic sound elements at once; a uniform premix becomes mud. Rotate foreground — dialogue *or* key effect *or* music moment — and duck/thin the rest [consensus].
4. **Design for the worst playback first.** Most short-form listening is a phone speaker, often mono-summed, in noise. If it works there, headphones are a bonus; the reverse fails [consensus].
5. **Absence is a decision.** Spotting includes where music/effects are *absent*; wall-to-wall anything kills the contrast that makes its entry mean something [consensus].
6. **Numbers are starting points, ears at three levels are the test** (loud ~85, medium ~70, quiet ~55 dB SPL, plus phone at arm's length) [consensus].

## 2. Terminology

| Term | Meaning |
|---|---|
| Diegetic / non-diegetic | Sound the characters can / cannot hear (score is usually non-diegetic) |
| Trans-diegetic | A sound crossing the boundary: a watch tick becomes the score pulse — a meaning event |
| Leitmotif / sound motif | Recurring musical / non-musical sound tied to a person, place, idea or threat |
| Ostinato | Short repeating pattern (the *Jaws* two-note figure) |
| Stinger / hit point | Short musical accent / the picture moment it must land on |
| Spotting | Deciding cue in/out, function, and deliberate absences before composing or cutting |
| Ducking / sidechain | Lowering one element triggered by another (music under dialogue) |
| Spectral ducking | Dynamic EQ that dips only the frequency pocket the voice needs (1–4 kHz) |
| Worldizing | Playing a recording through a speaker in a real space and re-recording it (Murch) |
| ADR / dubbing / VO | Same-language dialogue replacement / new-language version / voiceover with no lip obligation |
| DME / M&E stems | Dialogue-Music-Effects split / Music+Effects with dialogue removed (for dubbing) |
| Bed / object (Atmos) | Fixed channel bus (max 7.1.2) / positioned sound with XYZ metadata |
| Binaural | Two-channel headphone render using head-related transfer functions (HRTF) |
| LUFS / LKFS, dBTP | K-weighted loudness units (identical scales) / true-peak level, oversampled |
| LRA, PLR | Loudness Range (dynamics spread) / Peak-to-Loudness Ratio = dBTP − integrated LUFS |

## 3. Loudness measurement you must understand before scoring

Full platform targets live in [42](42-colour-sound-platforms.md); the measurement itself is here because every ducking/scoring decision depends on it.

- **ITU-R BS.1770** defines the meter [official]: K-weighting (a ~+4 dB high shelf near 1.7 kHz modelling the head, plus a ~38 Hz high-pass discounting deep bass), mean-square per channel, channel weights (front 1.0, surrounds ~1.41, LFE excluded), then gating over 400 ms blocks overlapping 75%: an absolute gate at −70 LUFS and a relative gate 10 LU below the absolute-gated level. Silence and very quiet passages therefore barely move integrated loudness — a long quiet intro does not "buy" loudness headroom.
- **Momentary** = 400 ms window, **short-term** = 3 s window (EBU Tech 3341) [official]. Short-term is what a hook feels like; integrated is what platforms normalise. Measure the first 3–5 s separately on short-form.
- **LRA** (EBU Tech 3342) [official]: 10th–95th percentile spread of gated short-term values (relative gate −20 LU, different from integrated). Not recommended under 1 minute — treat short-form LRA as descriptive only.
- **True peak** (BS.1770 Annex 2) [official]: 4× oversampling at 48 kHz (to ≥192 kHz) estimates inter-sample peaks a sample-peak meter misses; a −0.1 dBFS sample peak can exceed 0 dBTP and clip after AAC/Opus encoding.
- **EBU R 128** (v5.0, Nov 2023) [official]: broadcast programme loudness −23.0 LUFS, tolerance ±0.5 LU (±1.0 LU live, ±0.2 LU QC measurement allowance), max true peak −1 dBTP in production (±0.3 dB meter tolerance; lower ceilings may apply for lossy distribution). This is a *broadcast* target, not a social one — see [42](42-colour-sound-platforms.md) for why −14 LUFS / −1 dBTP is the practical social master.
- **Correction to earlier draft:** this guide previously implied "−18 LUFS" as an Atmos *target*. It is a **ceiling** (see §9). Likewise, a previously cited "PLOS One 2026 tempo×mode" paper could not be verified in this rewrite and is replaced by the studies in §8 [unverified → removed].

## 4. Psychoacoustics that change mix decisions

- **Equal loudness** (Fletcher–Munson 1933; ISO 226 contours) [study]: the ear is most sensitive ~2–5 kHz and far less to lows/highs, especially quietly; contours flatten toward 90+ dB SPL. A mix balanced loud sounds thin quiet; a mix boosted to feel full quiet booms loud. Check at three levels (§1.6). Calibrated reference ~83 dB SPL/channel (Katz K-System), small rooms 73–79 [consensus].
- **+10 dB ≈ perceived doubling** (1 sone = 40 phon) [study]: a 3 dB duck is subtle, 10 dB is half as loud. Use this to sanity-check ducking depths in §8.
- **Masking** [study]: a louder sound masks quieter ones in the same critical band (~24 bands); upward spread is stronger (low frequencies mask mids). Fix arrangement/register first, complementary EQ second, level last. Temporal masking: post-masking tens of ms up to 100–200 ms after a transient, pre-masking ~5–20 ms — hide edit clicks beside transients; do not waste layers in a post-mask shadow. Lossy codecs exploit masking, so dense noisy mixes degrade worst on re-encode.
- **Missing fundamental** [study]: harmonics at 110/165/220 Hz imply a 55 Hz fundamental the brain reconstructs. Small-speaker bass comes from harmonics/saturation, not sub energy the phone cannot reproduce.
- **Haas / precedence effect** [study]: the same sound from two directions delayed ~1–30/40 ms fuses into one sound localised to the first arrival; the delayed copy can be up to ~10 dB louder (10–30 ms) before the image shifts. Under ~1 ms is summing localisation; beyond ~40 ms it is an echo (speech). Widening delay on one side: 10–25 ms. Dialogue stays centred/dry; ambience can be delayed wide. Mono collapse creates comb-filter notches at f = (2n+1)/(2Δt) — mono-check always; high-passing the delayed copy above ~400 Hz reduces LF cancellation.

## 5. Motifs, silence and tension devices

### Motifs
Identity = interval + rhythm + timbre; vary instrumentation/register/tempo/harmony to show change [consensus]. Short-form motifs must be learnable in one exposure: 2–5 notes, distinctive rhythm/timbre, first stated clean and solo, then varied. *Jaws*: E–F minor-2nd ostinato accelerating = approach. *Psycho*: strings-only stabs. A sound motif (keys, breathing, phone buzz, train horn) is cheaper than a leitmotif and survives a phone speaker if it lives in the midrange. Plant it 2–3 times neutrally before the payoff; a first appearance *as* the payoff teaches nothing. Wall-to-wall motif = annoyance; variation that loses interval/rhythm = a new motif, association lost. Advanced: the withheld motif (first two notes, cut to silence, audience completes it); the trans-diegetic motif (diegetic ticking becomes score tempo).

### Silence (relative thinning, never digital zero — zero reads as a bug/mute on a phone)
| Use | Duration | Construction |
|---|---|---|
| Pre-hit / scare | fade 1–3 s, near-silence 0.5–2 s, total 1–4 s | Thin ambience, leave one micro-sound, hit with 0.2–1 s fast attack |
| Subjective dropout | fade + low-pass 1–3 s (20 kHz → a few hundred Hz) | Faint tinnitus 4–8 kHz / breath / heartbeat as minimum bed |
| Emotional beat | score pull-out 0.5–1.5 s before the line/reveal | Room tone continues; the absence is the event |
| Sustained dread | tens of seconds to a whole film | *No Country for Old Men*: no score, structured hum/hiss; *A Quiet Place*: silence is the rule |
| Comic pause | 0.4–1 s beyond the natural speech pause | Longer needs a visual reaction to carry it |

Mistakes: silence before every scare (the pattern gets learned), >4 s of short-form silence without visual escalation (reads as a freeze; viewers skip), removing room tone along with the score. Record 30–60 s of room tone per location — it is the raw material [consensus].

### Tension devices — and rejected guru claims
- **Shepard tone** [study]: octave-spaced sines under a raised-cosine envelope, top fading out as bottom fades in = endless rise/fall with no net pitch change (Shepard, 1964; under *Dunkirk*). Short-form: 3–6 s rising under a reveal, cut before resolution or resolve on the hit; >10 s audible = fatigue. Keep it low, add a rhythmic pulse for phone speakers. **[unverified]** Viral "12-octave, 0.3 Hz, EEG +42%" figures have no primary source — fabricated, do not cite.
- **Dissonance** [study/consensus]: minor 2nd (100 cents), tritone (600 cents), diminished 7th (stacked minor 3rds, no tonal centre), clusters. Critical-band beating/roughness is real; unresolved harmony denies the expected resolution. Recipe: low drone + minor-2nd/tritone above, slow attack, no cadence; or an accelerating ostinato (tempo up = distance down). **[unverified]** "Tritone banned as *diabolus in musica*" is legend, and invented skin-conductance percentages circulate without sources. Interval→emotion is learned + acoustic, not a universal law.
- **Low rumble 20–40 Hz**: felt in a cinema, largely absent on phone/laptop. Pair any sub with audible 60–120 Hz harmonics and a visual cue, or it does not exist for most viewers. **[unverified]** The "18.9 Hz fear frequency" traces to Vic Tandy's single-room anecdote (1998); the controlled "Haunt" project (French et al., 2009) found expectation/personality, not infrasound on/off, predicted anomalous sensations. One small recent lab study (~18 Hz, n≈36) found raised cortisol/irritability but no raised anxiety and chance-level detection — preliminary, and no sharp effect at exactly 18.9 Hz vs neighbouring frequencies. There is no reproducible universal fear frequency. Boosting 25 Hz eats headroom, pumps the compressor, and is perceived by nobody on a phone.
- Also: sonic pace ≠ visual pace (accelerando against picture), withheld downbeat / irregular pulse (prediction error), rising contour = approach/question, falling = finality/grief.

## 6. Bridges, diegetic crossing and worldizing

- **J-cut**: next scene's sound arrives early. **L-cut**: previous sound lingers. **Match sound**: fan → rotor (*Apocalypse Now*). Working numbers [consensus]: dialogue J 0.25–0.75 s (short-form 0.3–0.5 s), dialogue L 0.5–1.5 s, music bridge 1–3 s, ambience bridge 1.5–4 s, SFX lead ≤2 s. Under ~6 frames reads as a sync error; a speech lead beyond ~24 frames feels detached. Use on ~30–50% of dialogue cuts, not all — constant split edits become mush and remove hard-cut punctuation.
- **Worldizing** (Murch) [consensus]: play a recording through a speaker in a real space, re-record at distance or with a moving mic, blend with the clean original (*American Graffiti* radio, *The Godfather* wedding band). Blend ratio = sonic depth of field: more worldized = farther/softer, so dialogue clears without a crude volume cut. Modern equivalent: convolution impulse response of the location + dry blend; a phone-in-room re-recording gives authentic small-speaker colour for diegetic playback.

## 7. Voice: ADR, lip-sync, voiceover and TTS consistency

### Lip-sync tolerance
ITU-R BT.1359-1 [official] (+ = audio leads picture, − = audio lags): detectability +45 ms / −125 ms; acceptability +90 ms / −185 ms; the recommended transmission-path budget is tighter (+22.5 / −30 ms), and film practice is ~±22 ms (half a frame at 24 fps). The asymmetry is physical — sound is slower than light, so late is forgiven and early is punished. **Err lagging.** Frame durations: 24 fps = 41.7 ms, 30 fps = 33.3 ms, 60 fps = 16.7 ms. Short-form target: within ±1 frame, ideally audio 0 to −20 ms, never leading on plosives (p/b/m closure). Sync is three separate problems: **offset** (constant shift), **articulation** (mouth shape vs phoneme), **drift** (growing offset = sample-rate/clock mishandling, e.g. 44.1 vs 48 kHz — fix the rate, do not nudge the start).

### ADR workflow (step by step)
1. Lock picture; build a cue list with timecodes.
2. Three beeps, speak on the fourth (or use a streamer/wipes) so the actor anticipates rather than reacts.
3. Record loop playlists; comp at syllable level.
4. Subtle time-fit only — heavy stretching artefacts read as "dubbed".
5. Match production acoustics: same mic type/distance where possible, room tone and worldizing to sit the voice in the location. Clean booth ADR over noisy location sound with no ambience fill = floating voice, dead scene.
6. Lay against room tone + Foley; check plosive closures frame by frame.

### Voiceover / TTS
Narration ~140–165 wpm (2.5–3 words/s); energetic promo ~3.5 words/s; a 30 s piece ≈ 75–95 words leaving music beats [consensus]. Write for the ear: one breath per sentence, concrete nouns, key word last (stress) or first (hook), read aloud before generating. Generate in chunks of 1–3 sentences so prosody drift and errors stay local. Prosody levers, one at a time: pace, pitch/register, pauses (a 400 ms beat beats any effect), emphasis. Human tells: breath/pause placement, micro-pauses, falling terminal intonation; absent breath is the biggest synthetic tell, excess breath is parody. TTS tiers: stock voice → zero-shot clone (10–30 s clean dry reference) → few-shot/fine-tune (minutes+, recurring character). Lock voice + style + rate across a series; a narrator change registers as a brand change. Consistency system: log voice ID/model version, stability/similarity/speed settings, a pronunciation dictionary, reference loudness/processing; render 2–3 takes per line, comp, re-render only the failed line. Known failure modes: shouting, laughter, overlapping speech, singing, mid-sentence code-switching (test Hinglish explicitly), numbers and abbreviations. Clone only your own or a consented voice; disclose AI voice where the platform requires it. Performance-transfer dubbing preserves emotional arc better than text-only dubbing [consensus].

## 8. Music scoring

- **Mode → valence, tempo → arousal** is the robust summary [study]: major brighter, minor darker (Western listeners); faster = more arousal (Labbé, Trost & Grandjean, 2021, N=20 chord sequences; van der Zwaag et al., 2011, tempo raised arousal/tension in pop/rock excerpts). Interactions matter: fast minor = urgent/aggressive, not sad; slow major = tender/nostalgic, not happy. Note density drives perceived tempo (70 BPM in 16ths feels faster than 120 BPM in half-notes). Happy/sad is discriminable from ~0.5 s in several studies, so the hook's first beat sets the emotion — no neutral 2 s intro in short-form [study/consensus].
- **[unverified]** Absolute key emotion ("D minor is the saddest key") has no evidence independent of register, timbre and culture. Choose key for vocal/instrument range and cue transitions. Modes — Dorian (minor + hope), Phrygian ♭2 (menace), Lydian ♯4 (wonder) — are Western film conventions [consensus], not laws.
- **Tempo bands** [consensus, not law]: 60–80 calm/grief, 90–110 groove, 120–140 urgency/dance, 150+ frantic.
- **Hit points**: perceived sync within ~2 frames / ±41 ms; the working rule is within 0.1 s. Beat length = 60/BPM seconds (120 BPM = 0.5 s = 12 frames at 24 fps). Choose BPM so hits land on beats (a hit at 7.8 s over 15 beats → 115.4 BPM), else use a tempo map or fermata. Hard hits on every action = Mickey Mousing (a comedy/ animation tool, a drama flaw); budget 3–4 structural hits per cue and let the rest float. A stinger on every cut means none of them land.
- **Ducking beyond basics.** Hierarchy: dialogue > key impacts > featured song > effects > score > Foley > ambience; score under dialogue should be felt, not heard. Depths [consensus]: film score 3–6 dB, podcast/VO bed 6–10 dB, loud bed under VO 8–15 dB total. Attack 1–10 ms (film) or 10–50 ms (VO bed); release 200–500 ms typical (measured behaviour: 50–100 ms rebounds in word gaps = pumping; ~500 ms holds ~2.6 dB into the gap; 1000 ms leaves a hollow mid-pause). Ratio 2:1–4:1 subtle, 4:1–8:1 assertive; depth is controlled more by threshold than ratio. Sidechain-filter the trigger to the speech band so breaths/rumble do not duck the music. Lookahead 20–50 ms (or an early-nudged duplicate key) so music is gone before the first syllable. Hand-ridden automation beats pure sidechain at featured moments. Spectral ducking (−2–3 dB in the 1–4 kHz voice pocket, only while speaking) preserves bass and energy. Never duck effects/ambience with the music — the world would pump on every line.
- **Stems.** Archive DME at mix stage; for M&E, rebuild Foley/room tone that was masked under dialogue or the dubbed world dies. Stems must sum to the mix — bus compression/ducking/limiting breaks the sum, so print through the same chain or document the difference. Short-form analogue: export VO/music/SFX stems separately for re-versioning (language, muted cut, audio swap); never keep only a baked stereo file. Keep a cue sheet: every piece, timing, rights.

### Scoring workflow (step by step)
1. Spot: list cue in/out, function (drive / comment / counterpoint), and deliberate absences.
2. Choose tempo from hit points (formula above), mode/register from valence + voice range.
3. Write the motif first, state it clean once, then vary.
4. Arrange around the dialogue pocket (1–4 kHz) before reaching for EQ or ducking.
5. Set ducking by context table above; add lookahead; hand-ride featured moments.
6. Check short-term loudness of the first 3–5 s and integrated of the whole piece (§3).
7. Export stems + cue sheet; mono/phone/quiet/muted-caption pass (§11).

## 9. Spatial: Atmos beds vs objects, binaural, "8D"

- **Bed** = fixed channel bus, max 7.1.2; it cannot address wide or extra overhead speakers. **Objects** = mono/stereo audio + XYZ/size metadata rendered to whatever speakers exist (7.1.4 reference, soundbar, headphones). Up to 128 inputs total (7.1.2 bed = 10, leaving 118 objects). Objects cannot feed the LFE. Objects for moving/precisely placed elements; bed for static anchors (kick, bass, lead vocal) [official/ consensus].
- **Binaural render per object**: Off (bass/kick), Near (~20 cm, intimate vocal), Mid (~2 m, default), Far (~6 m, diffuse ambience) [consensus]. Traps: Apple's Spatial renderer is not Dolby's binaural renderer — check on an Apple device; a generic HRTF is not the listener's ears; most Atmos listening is headphones.
- **Music delivery** [official]: ADM BWF, 24-bit/48 kHz, integrated loudness **no higher than −18 LKFS** (a ceiling, not a target — some specs also flag below ~−31 LKFS), true peak ≤ −1.0 dBTP, same start/length as the stereo master, binaural metadata required and not all "Off"/all "Mid".
- **Short-form reality**: Instagram/TikTok deliver stereo, often mono-summed. Atmos transfers as *thinking* (foreground/background, movement, externalisation), not as a deliverable. Never bake spatial movement into dialogue.
- **Binaural** = two channels with HRTF cues (interaural time difference max ~0.6–0.7 ms, level difference/head shadow, pinna filtering) [study]. **"8D" is marketing** [unverified as a format]: stereo auto-pan in a circle + reverb, no height, no format; "16D/32D" are meaningless. Headphones only — on speakers/mono it is wobbling volume and intelligibility drops. Working numbers [consensus]: rotation ~8 s/rev (2–20 s range), reverb 10–20%, bass + lead vocal stable and centred, move ear-candy only. Reel use: whisper/ASMR, a circling off-screen voice, POV horror as a hook ("headphones" on screen) — never the sole story carrier; the mono phone version must still make sense. ASMR ≠ binaural ≠ 8D.

## 10. Creature and vehicle layering

- **Creature** = character layer (recognisable vocal gesture) + body/weight layer (low gurgle/breath) + texture/aggression layer (rasp/hiss/clicks), performed to picture (breath before the roar, decay after). References [consensus]: T. rex = baby-elephant squeal + alligator gurgle + tiger/lion snarl, breath from a whale blowhole; Chewbacca = walrus + camel + tiger; TIE fighter = elephant bellow + car on wet pavement; lightsaber = projector hum + TV interference, pitch from moving-mic re-recording. Slowing = bigger (pitch/ formants down); speeding = smaller/younger. Put layers in different registers (no masking), one dominant identity layer; six animals at equal level = mush (the 2.5 rule), and a literally recognisable animal breaks the illusion.
- **Vehicle** = an orchestra: engine block (weight/orders), intake (effort), exhaust (voice/bark/pops), transmission/turbo whine (HF tracking RPM), road-tyre noise (200 Hz–4 kHz, speed/surface), aero/wind (>1 kHz, steep with speed), cabin resonance, Foley (shifts/suspension/gravel). Firing frequency for a 4-stroke: f = (RPM/60) × (cylinders/2); harmonics are "orders". Pitch tracks RPM/load while wind/road track road speed — decoupling them is what makes a fake car sound fake. Record perspectives separately at 24-bit/96 kHz for pitch headroom, crossfade RPM layers, add subtle Doppler. Band-limit duplicate layers (road <600 Hz vs >1.5 kHz) against comb filtering. EV: motor whine + tyre + aero + UI sounds; low-speed near-silence is itself a cue.

## 11. Decision tables and QC

| Situation | Choose | Avoid |
|---|---|---|
| Threat off-screen | Pre-lap sound + thinning, motif fragment | Full reveal + stinger immediately |
| Dialogue over loud bed | Spectral duck 1–4 kHz + 6–10 dB broadband, lookahead 20–50 ms | Broadband-only duck, fast release |
| Bass moment, phone audience | 60–120 Hz harmonics + saturation (missing fundamental) | 25 Hz boost eating headroom |
| Wide ambience, mono risk | Haas 10–25 ms, HP delayed copy >400 Hz, mono-check | 8D rotation on dialogue |
| Series narration | Locked TTS voice/settings log, 1–3 sentence chunks | Whole-script generation, mid-series voice change |
| Re-versioning later | VO/music/SFX stems + cue sheet archived | Only a baked stereo master |

**QC pass (every piece):** phone speaker at arm's length in a noisy room · mono sum · quiet (~55 dB SPL) · headphones · muted with captions · integrated + short-term (first 3–5 s) + true peak measured, not eyeballed · lip-sync spot-check on plosives · loop point if the format loops.

## 12. Common mistakes

Designing for cinema sub/Atmos when the audience is phone mono; Haas/8D on dialogue; audio leading lip closures; nudging drift instead of fixing sample rate; broadband-only ducking with fast-release pumping and no lookahead; Mickey Mousing, stinger/silence/motif overuse; citing guru numbers (18.9 Hz, D-minor, Shepard EEG percentages, the tritone ban); whole-script TTS, voice/settings changed mid-series, code-switching untested; no stems/M&E archive; single-layer library creature/vehicle, equal-level stacks masking in the same band; score without spotting its absences; music sitting in the 1–4 kHz dialogue pocket; treating −18 LKFS Atmos ceiling or −23 LUFS broadcast target as a social-media target.

## 13. Advanced techniques

Withheld motif and trans-diegetic crossings (§5–6); spectral ducking and hand-ridden automation over pure sidechain (§8); tempo derived from hit points rather than chosen then forced (§8); worldized blends as depth of field instead of volume rides (§6); object-based thinking (foreground/background/externalisation) inside a stereo mix (§9); order-tracked vehicle layers with RPM/speed decoupling (§10); subjective dropout via low-pass + minimum bed rather than mute (§5).

## 13b. Applications: three worked recipes

### Recipe A — 30 s horror/comedy hook (phone-first)
1. 0.0–0.5 s: one recognisable midrange motif sound, clean and solo (keys, buzz, breath) — no music yet.
2. 0.5–2.0 s: thin the ambience; leave one micro-sound; dialogue/VO enters dry and centred.
3. 2.0–2.8 s: near-silence (room tone only), visual escalation carries the pause.
4. 2.8 s: hit with fast attack (0.2–1 s), motif returns varied (register or timbre change = meaning change).
5. Rest: score under dialogue with spectral ducking 1–4 kHz; short-term loudness of 0–5 s checked separately.
6. End: loop point on the motif's first note so a replay re-teaches the association.
Failure check: if the hit needs sub-bass to work, it fails on a phone — add 60–120 Hz harmonics.

### Recipe B — talking-head explainer with music bed
1. Voice first: comp takes, fix plosive sync, log TTS/VO settings for series consistency (§7).
2. Choose bed tempo from hit points (60/BPM), mode from valence; keep melody out of 1–4 kHz.
3. Duck 6–10 dB under speech, ~3 LU below dialogue in gaps; attack 10–50 ms, release 200–500 ms, lookahead 20–50 ms.
4. Hand-ride the two featured moments (hook line, payoff) instead of trusting the sidechain.
5. Measure integrated + true peak; export VO/music/SFX stems before baking the master.

### Recipe C — creature/vehicle one-shot
1. Identity layer first, solo, performed to picture (breath before, decay after).
2. Add weight layer one register below, texture layer one register above; no two layers share a band.
3. Pitch/speed for size: slow = bigger, fast = smaller; keep one dominant layer (2.5 rule).
4. Vehicles: lock pitch to RPM/load, wind/road to road speed; never move both together unrealistically.
5. Mono + phone pass: if identity vanishes in mono, re-balance registers, do not just turn it up.

### Decision shortcuts
- Scare not landing? Fix the 1–3 s before the hit (thinning), not the hit's level.
- Dialogue buried? Fix arrangement/register, then spectral duck, then level — in that order.
- Mix dull quiet, boomy loud? Equal-loudness effect (§4) — rebalance at medium level, recheck all three.
- Wide mix collapses in mono? Haas delay too long or LF in the delayed copy — shorten, high-pass >400 Hz.

## 14. Confidence

- **Knows**: BS.1770 gating/K-weighting/true-peak method, EBU R 128 numbers and tolerances, BT.1359-1 sync windows, Atmos bed/object/binaural structure and the −18 LKFS ceiling, which tension/colour-of-key claims are unverified and why.
- **Can execute**: motif/silence/bridge design, ducking recipes incl. spectral and lookahead, scoring workflow, ADR/TTS consistency system, stem archiving, mono/phone QC.
- **Not yet tested**: Foley/ambience/bridge design on a finished 30 s piece with phone/headphone/mono A/B; binaural render checked on an Apple device vs Dolby renderer; infrasound claims (rejected on literature, not on local measurement).

## References

- ITU-R BS.1770 (loudness + true peak): https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1770-3-201208-S!!PDF-E.pdf [official]
- EBU R 128 (v4 PDF; v5.0 Nov 2023 current): https://tech.ebu.ch/docs/r/r128v4_0.pdf [official]
- ITU-R BT.1359-1 lip-sync windows, summarised: https://www.forasoft.com/learn/audio-for-video/articles-audio/lip-sync-itu-r-bt-1359-tolerance-windows [official thresholds]
- Dolby Atmos music delivery via UMG spec (ADM BWF, −18 LKFS ceiling, −1 dBTP): https://contentguide.universalmusic.com/dolby-atmos-audio-servicing-asset-specifications/ [official]
- Labbé, Trost & Grandjean (2021), mode/tempo/entrainment: https://psycnet.apa.org/record/2021-65473-016 [study]
- French et al. (2009), "Haunt" project infrasound test: https://www.sciencedirect.com/science/article/abs/pii/S0010945208001299 [study]
- Loudness measurement walkthrough (BS.1770/EBU/ATSC): https://www.dvbcontrol.com/guides/loudness-measurement/ [consensus explainer]
- Cross-links: [34 Sound Editing](34-sound-editing.md) · [19 Audio & Platforms](19-audio-and-platforms.md) · [42 Colour + Sound for Platforms](42-colour-sound-platforms.md)
