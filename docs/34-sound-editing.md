# Sound Editing

Stage 4 bulk study, expanded 2027-01-02. This guide is the craft layer: dialogue, room tone, Foley, effects, music edits, ducking, loudness and phone QC. It does not repeat the platform cheat sheet in [19-audio-and-platforms.md](19-audio-and-platforms.md), the advanced design theory in [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md), the platform/muted-viewing evidence in [42-colour-sound-platforms.md](42-colour-sound-platforms.md), beat maths in [01-beat-sync-and-pacing.md](01-beat-sync-and-pacing.md), or the full FFmpeg cookbook in [16-ffmpeg-recipes.md](16-ffmpeg-recipes.md); it cross-links them.
Evidence flags: [E] standard, official specification, peer-reviewed or directly measured; [P] professional practice / manufacturer guidance, a starting point to verify by ear; [G] guru claim, rejected or unverified — do not cite as fact. Numbers without a flag are arithmetic from flagged inputs.

## 1. Principles

1. **Intelligibility first, beauty second.** Consonants carry most word identity and can sit up to ~20 dB below vowels, so noise, music or reverb in the consonant bands destroys words long before it sounds "loud" [E]. Classic speech work puts satisfactory communication at a speech-to-noise ratio above about +6 dB; difficult rooms/listeners need far more (classroom design targets +15 dB) [E]. In a mix, translate that as: protect a clear level and frequency gap around speech, then add everything else underneath.
2. **Edit before you process.** Comp, cut, fill and level first; EQ, compression and noise reduction second. Compression raises breaths, room and hiss; noise reduction cannot invent a missing consonant [P].
3. **One foreground at a time.** Dialogue, a key effect or a featured music moment leads; the rest is thinned or ducked. Walter Murch's "2.5 elements" rule is practice, not physics, but dense short-form mixes fail exactly this way [P] (see [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md)).
4. **Silence is a material, not an absence.** Under dialogue, "silence" means room tone. Digital zero reads as a hole, a mute or a bug, especially on a phone [P].
5. **Mix for the worst plausible playback, check on the best.** Phone speaker, mono, low volume and a noisy room expose buried speech, phase cancellation and missing bass that studio monitors hide [P].
6. **Loudness is a delivery measurement, not a quality score.** Normalisation removes loudness advantages; a distorted −11 LUFS master plays at the same level as a clean −14 LUFS one, only flatter [E/P].
7. **Every setting is relative.** Thresholds, duck depths and EQ frequencies only mean something against the actual voice, microphone, room and key signal in front of you. Copy the method and the gain-reduction target, never the raw threshold number [P].

## 2. Terminology

| Term | Meaning | Why it matters |
|---|---|---|
| Comp | Best fragments of several takes assembled into one performance | Fixes performance before processing |
| Handle | Extra audio kept beyond a clip edge | Lets you crossfade and re-trim; ask for seconds, not frames, in handovers [P] |
| Room tone / fill | Recorded "silence" of a location, laid under dialogue | Glues cuts; replaces digital zero |
| Ambience / backgrounds | Continuous place sound: bed, details, events | Sells location without stealing attention |
| Walla | Indistinct crowd voices, deliberately unintelligible | One recognisable word steals focus |
| Foley | Performed sync sound: feet, cloth, props/specifics | Restores physical presence production sound missed |
| J-cut / L-cut | Split edits: next sound starts before its picture (J); previous sound continues over next picture (L) [E, Adobe] | Smooths joins; the overlap is a sound bridge |
| Ducking | Lowering one element while another plays, by hand or sidechain | Creates the speech gap without muting music |
| Sidechain / key | The signal that triggers a compressor on a different signal | Duck depth depends on key level above threshold |
| LUFS / LKFS; LRA | Loudness Units relative to Full Scale (same unit, two names); Loudness Range over time [E] | 1 LU = 1 dB; high LRA = quiet parts may vanish on a phone |
| Integrated / short-term / momentary | Loudness over whole programme / ~3 s / ~400 ms windows [E] | Integrated is the delivery number; short-term finds hot moments |
| dBTP | Decibels true peak, including inter-sample peaks [E] | Sample-peak meters under-read the reconstructed waveform |
| RT60; stem | Reverb decay time for −60 dB [E]; dialogue/music/effects printed separately | Decay ≠ wet level; stems allow re-versioning and muted variants |

## 3. Session setup

- Work at **48 kHz / 24-bit** for video [E/P]: 48 kHz divides cleanly into 24/25/30 fps (2,000 / 1,920 / 1,600 samples per frame), and 24-bit leaves headroom so quiet recording is not quantisation noise. Convert 44.1 kHz sources once, on ingest; never mix sample rates mid-edit. Dither only once, at the final bit-depth reduction, if a destination still asks for 16-bit [P].
- Record dialogue peaks with headroom (roughly −18 to −12 dBFS peaks is a common working zone [P]); clipping cannot be un-clipped, quiet clean audio can be raised.
- Track layout that scales from a Reel to a short film: guide/reference, dialogue per speaker/microphone, fill/room tone (A/B checkerboard), ambience (A/B), Foley, hard effects, music, reverb returns, master. Checkerboarding A/B pairs lets adjacent scenes overlap with long crossfades and independent levels [P].
- Keep a locked guide track (the picture editor's mix) as sync reference, and export dialogue/music/effects stems, not only a baked stereo file, so a language swap, audio swap or muted version does not mean rebuilding the mix [P] (stems/M&E depth: [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md)).
- Microphone placement beats every plug-in: 15–30 cm, slightly off-axis, pop filter, treated/quiet room [P]. Halving mic distance adds ~6 dB of direct voice against the room (inverse-square), which is free intelligibility no de-noise can match.

## 4. Dialogue editing workflow

Order of operations [P]: choose/comp the take → cut fluffs and false starts with handles → repair plosives, clicks and mouth noise → reduce (not delete) breaths → fill every gap with room tone → clip-gain level sentences → high-pass and corrective EQ → de-ess → gentle compression → noise reduction only if still needed → re-check de-essing and breaths after compression, because compression raises both.

1. **Comp and cut in natural places**: between words, on breaths, at sentence ends. Keep 100–200 ms handles around dialogue cuts where the material allows; crossfade splices 2–10 ms (5–20 ms is also common for tight word joins) so waveform discontinuities do not click [P]. Scene/room-tone transitions take longer fades, 0.5–2 s.
2. **Breaths**: never delete all of them — the result is robotic and phrases lose their preparation. Reduce inside-sentence breaths by about 6–12 dB, keep breaths before a new idea or emotion, leave 100–200 ms if trimming; a working benchmark is breaths roughly 20 dB below dialogue peaks [P]. Judge at final loudness, not soloed loud.
3. **Plosives** (P/B/T thumps): cut the first 20–40 ms of the word plus a crossfade, or dip 4–8 dB over ~30 ms, or clip-level high-pass that syllable at 100–150 Hz [P]. Prevention (off-axis mic, pop filter, distance) is cleaner than any repair.
4. **Mouth clicks** live roughly 4–10 kHz: dip 10–15 dB over 10–20 ms, or use a de-click/spectral repair tool on the click only [P]. Broadband processing for a 15 ms click damages the whole line.
5. **Hum**: mains hum is 50 Hz in India and most of the world (60 Hz in North America). Notch the confirmed fundamental and harmonics with narrow Q only at the measured frequency; a blind stack of notches hollows the voice [P].
6. **Level before compression**: ride clip gain so sentences sit within a few dB of each other. A compressor should handle syllable-to-syllable movement, not rescue a line recorded 10 dB quieter [P].

Worked example — 30 s voiceover, three takes: comp the best sentence from each take (handles kept), remove two fluffs, dip one plosive 6 dB/30 ms, reduce four mid-sentence breaths 8 dB, fill all gaps from a clean pause, clip-gain the quiet final line +4 dB. Only then high-pass at 90 Hz, cut 3 dB at 300 Hz, de-ess 4 dB at 6.5 kHz, compress 3:1 for 3–5 dB gain reduction on loud phrases. If you had compressed first, the breaths, room and hiss would all have risen and the quiet line would still be quiet relative to the loud ones.

## 5. Room tone and ambience

- Record **30–60 s of clean room tone per setup** (crew still, same mic position) [P]. No dedicated recording? Copy a clean pause between sentences. Lay tone under the whole scene from the first frame, not from the first word, loop a clean section with crossfades if it is short, and match its level to the background already inside the dialogue so pauses and speech share one noise floor.
- Fill every dialogue gap, including under J/L overlaps. Patch individual edits with 100–500 ms of tone and short crossfades; dip tone slightly under speech and let it recover in pauses if a constant bed pumps audibly [P].
- Ambience in three strata [P]: **bed** (continuous, stereo, roughly −24 to −18 dBFS peaks as a starting zone, high-passed 40–80 Hz), **details** (2–3 repeating layers: distant traffic, birds, air-conditioning), **events** (single placed sounds between lines: a horn, a cup, a door). Duck ambience about 2–4 dB under dialogue. Mute test: muting ambience should make the scene feel dead, not make dialogue clearer; if dialogue gets clearer, the bed was masking speech.
- **Walla** must stay unintelligible: overlap 3+ voices so phrase boundaries never align, low-pass around 3–5 kHz to remove consonant information, and sit it well under dialogue — practitioner ranges run about 18–28 dB below dialogue level depending on crowd density, closer only for a genuinely busy room [P]. A recurring laugh or recognisable word every loop cycle is the classic amateur tell; vary layers and loop points.
- Perspective: distant sound loses high frequencies and direct-to-reverberant ratio. Match ambience EQ/reverb to shot size or it sounds pasted on, however good the recording [P].

## 6. Foley

Foley is performed in sync with picture, traditionally in three separately recorded passes [P]: **feet** (per character × surface — the most labour), **cloth/movement** (fabric matched to costume), **props/specifics** (everything touched: keys, cups, doors, paper). Separate passes let the mixer balance layers and choose mic placement per material; a shotgun/condenser roughly 0.5–1.5 m away, distance matched to shot size, 48 kHz/24-bit, peaks with headroom [P].

- Build one event from 3–5 layers with different jobs (footfall transient + body thud + surface crunch + tail), each owning a frequency band, rather than stacking full-range recordings that mask each other [P].
- Sit Foley under dialogue, peaks roughly −20 to −12 dBFS as a starting zone, and match room reverb/EQ to production sound or it reads as a sticker [P].
- Perform the emotion, not just the motion: slow cloth for grief, sharp props for alarm. The literal object is optional — celery for bone, coconut halves for hooves — if the ear believes it [P].
- Short-form shortcut with the same logic: record feet/cloth/props on a phone in a quiet, soft room, one pass each, then edit transients to the exact frame. Missing Foley is most audible in close-ups and quiet scenes; wall-to-wall Foley under loud music is wasted effort.

## 7. Sound effects layering and transition effects

Design rule [P]: 2–4 layers, each with one job and one band — transient (attack, >2–3 kHz), body (weight, 100–800 Hz), sub (40–80 Hz, mono, centred), tail/air (reverb or noise decay). Add gentle saturation to body/transient so harmonics survive small speakers; keep sub clean and dry; glue with light bus compression (2:1–4:1, 2–4 dB reduction) rather than crushing. One full-range library file at full level is the amateur signature; so is an effect on every cut.

| Effect | Construction | Timing | Watch out |
|---|---|---|---|
| Whoosh | Filtered noise sweep, high-pass 150–250 Hz, 0.3–1.2 s [P] | Lead the cut 4–10 frames, peak on the cut | Never on every cut; SFX under voice, not over it |
| Riser | Tonal sweep +12 to +24 semitones + noise sweep ~200 Hz→8–10 kHz + rhythmic roll, 1–8 s (2–4 s in Shorts) [P] | End exactly on the event; a one-beat dropout before the hit multiplies impact | A riser that resolves early or late reads as a mistake |
| Impact | Transient on the exact frame + body 200–500 Hz + sub 40–80 Hz sine drop + reverb tail 3–6 s high-passed ~200 Hz [P] | 0-frame lead; sync the transient, not the file start | Pure sub is inaudible on phones — add harmonics (section 13) |
| Pop/click/ding | Short midrange transient, one family per video [P] | On the visual pop/stamp frame | Random families = meme-compilation energy |

Timing conversions: 1 frame = 41.7 ms at 24 fps, 33.3 ms at 30 fps, 16.7 ms at 60 fps. Place the **peak/transient** on the event frame; a whoosh file that merely starts on the cut sounds late. Vary repeated effects (different take, pitch ± a few percent, level) — the identical file three times in a row is heard as a loop [P].

## 8. Voice EQ: starting points with caveats

Cut narrow, boost wide; most moves are ±1–4 dB [P]. Band boundaries are listening zones, not anatomy — manufacturers' own guides disagree on exact edges and warn that voices, mics and rooms differ [P]. Find the actual frequency: narrow bell, boost 6–10 dB, sweep slowly, note where the problem jumps out, then flip to a 2–4 dB cut and widen slightly. A/B at matched loudness; louder always sounds "better" for the first two seconds.

| Band | What lives there | Starting move [P] | Failure if overdone |
|---|---|---|---|
| Below 80–120 Hz | Rumble, handling, plosive thump | High-pass 80–120 Hz, 12 dB/oct (deep male 60–90 Hz, female 120–150 Hz) | Thin, bodiless voice if the fundamental is cut |
| 90–250 Hz | Fundamental/body | Leave, or ±1–2 dB | Boomy/chesty excess; hollow deficit |
| 200–500 Hz | Mud/cloudiness, proximity + small rooms | Wide cut 2–4 dB, Q 1–2, often near 300 Hz — the most common vocal move | Hollow, telephonic voice |
| 400–900 Hz | Boxiness | Narrow cut where it honks | Vowels lose naturalness |
| 800 Hz–1.5 kHz | Nasal/honky character | Small narrow cut | Pinched, distant voice |
| 2–5 kHz | Presence/intelligibility, ear's most sensitive zone | Broad boost 1–3 dB only if words are buried | Harshness/fatigue, worst around 2.5–6 kHz |
| 5–10 kHz | Sibilance (S/SH/CH) | De-esser, not static EQ | Static cut dulls every word to fix a few esses |
| From 10–12 kHz | Air | High shelf +1–3 dB | Raises hiss; audition the noisiest section |

Order matters: corrective cuts before compression (so the compressor does not react to rumble), presence/air boosts after or before with a de-esser re-check, because boosts and compression both raise esses [P]. If the problem appears only on loud notes or close-mic moments, use dynamic EQ (a band that cuts only when that frequency exceeds a threshold) instead of a permanent cut [P].

## 9. Compression, de-essing and noise reduction

**Dialogue compression starting point** [P]: ratio 2:1–4:1 (start 3:1); threshold set relative to the recording — typically −20 to −10 dBFS, only louder syllables crossing; gain reduction 3–6 dB on the loudest phrases (more than ~6 dB in one stage audibly alters the voice); attack 5–30 ms (10–20 ms sweet spot; under ~3 ms dulls consonant onsets); release 40–200 ms (start 100 ms; too short pumps between words, too long holds the next word down); soft knee 6–12 dB. Ratio maths: at 3:1, a signal 9 dB over threshold comes out 3 dB over — 6 dB of gain reduction. Clip-gain rides come first; makeup gain is judged by loudness-matched bypass, never by "louder = better". Serial compression (fast peak-catcher + slow leveller) and parallel compression are advanced options; a hard gate is usually worse than room tone plus rides, because gates chop word tails and breaths [P].

**De-essing** [P]: a compressor that listens only to the sibilance band, roughly 4–10 kHz (often 3–6 kHz lower voices, 5–8 kHz higher voices, centre 5–7 kHz — sweep/audition to find it). Reduce only the loudest esses by 2–6 dB; more produces a lisp. Place it after presence EQ and compression have raised the esses, or use two light stages; re-check after any later brightness move. Never replace it with a static treble cut.

**Noise reduction limits** [E/P]: spectral de-noise learns a profile of steady noise and subtracts it; the manufacturer guidance is to learn from the longest clean noise-only selection available (ideally a few seconds; at least ~1 s for voice de-noise) and apply only as much suppression as needed [E, iZotope RX manual]. Practitioner ceiling for voice is roughly up to 12 dB reduction, with 6–9 dB often enough; two light passes beat one heavy pass [P]. Listen to the removed signal ("difference"): if you can hear speech in it, you are removing speech. Over-reduction artifacts: watery/musical warbling, thin voice, smeared sibilants, vanished word endings. De-reverb of 3–8 dB is a realistic working range [P]. If a recording needs more than ~10 dB of rescue, re-record closer — mic distance is cheaper than artifacts. Working targets before compression: pause noise floor under about −55 dBFS for speech, −60 dBFS for music [P]. Steady noise (hiss, fan, hum) is reducible; intermittent noise (traffic pass, dog, door) is an editing/ADR problem, not a profile problem.

## 10. Music editing: beats, bars, phrases

Beat = 60/BPM seconds; one 4/4 bar = 240/BPM seconds [E, arithmetic]. Cutting hierarchy [P]: phrase (4/8 bars) for scene/section change, bar for shot change, beat for flash/pop, half-beat ("and") for accent. Cutting on every beat for a whole video exhausts the viewer and makes every shot the same length (pacing depth: [01-beat-sync-and-pacing.md](01-beat-sync-and-pacing.md)).

| BPM | 1 beat | 1 bar | 4 bars | 8 bars |
|---:|---:|---:|---:|---:|
| 70 | 0.86 s | 3.43 s | 13.7 s | 27.4 s |
| 96 | 0.63 s | 2.50 s | 10.0 s | 20.0 s |
| 120 | 0.50 s | 2.00 s | 8.0 s | 16.0 s |
| 140 | 0.43 s | 1.71 s | 6.9 s | 13.7 s |

Shortening a track without it sounding cut [P]: keep the real intro and ending, remove whole phrases (4/8/16 bars) from the middle, cut on a downbeat (beat 1) where the chord/melody also restarts, crossfade 10–50 ms (2–3 frames hides the click without smearing the beat). Lengthening is the mirror: duplicate a middle phrase downbeat-to-downbeat. Backtime the ending to the last frame first, then solve the start. Worked example: a 120 BPM track must lose 32 s for a 30 s edit — that is exactly two 8-bar phrases (16 s each) or one 16-bar verse; remove the second verse and one repeated final chorus, not 32 s of random middle. A cut 1–2 frames before the beat often feels on-beat because picture processing lags sound; verify by ear at full speed, not by waveform alone [P]. Check the melody/lyric, not only the drums: a bar-line cut mid-lyric still stumbles. Automatic remix tools (Premiere Remix, Resolve beat markers) rearrange sections for you — audition every join, they optimise length, not meaning [P].

## 11. Ducking numbers

Ducking is total separation, not a single knob: music starting level + duck depth + frequency carving together decide whether words survive [P]. Reference depths by context: film score under dialogue 3–6 dB, podcast/voiceover bed 6–10 dB, loud bed under voiceover 8–15 dB total; short-form practice often lands music 12–18 dB below dialogue while speaking, recovering in gaps [P] (advanced/spectral ducking: [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md); copy-paste sidechain: [19-audio-and-platforms.md](19-audio-and-platforms.md) and [16-ffmpeg-recipes.md](16-ffmpeg-recipes.md)). If music already sits 12 dB under the voice, ducking another 15 dB buries it; if it starts at voice level, a 3 dB duck changes nothing.

Sidechain starting point [P]: attack 5–50 ms (music gone before the first syllable; lookahead 20–50 ms or an early-nudged key if available), release 200–500 ms (50–100 ms rebounds in word gaps = pumping; ~1000 ms leaves a hollow hole after speech), ratio 4:1–8:1 for assertive ducking, threshold set from the actual voice level. Filter the key to the speech band so breaths and rumble do not duck the music. Never duck ambience/effects with the music or the whole world pumps per line. Hand-ridden automation beats pure sidechain at featured moments (drop, reveal, punchline).

Worked example, measured locally 2027-01-02 (FFmpeg 9.1, synthetic tones): key peaking at −24.1 dBFS into `sidechaincompress=threshold=0.02:ratio=8:attack=5:release=300` (threshold 0.02 ≈ −34 dBFS, so the key sits ~10 dB over threshold) ducked the music stem by 8.3 dB while the key was on — matching the maths, 10 × (1 − 1/8) ≈ 8.8 dB, not the "ratio 8" headline. Lesson: quote duck depth in measured dB at the stem, never as a ratio [E, local test].

## 12. J/L cuts, sound bridges and silence

J-cut: next scene's audio starts before its picture (hear the train, then see it). L-cut: previous audio continues over the next picture (line held over the listener's face) [E, Adobe]. Assemble straight cuts first so sync is provable, then split the joins that benefit. Working offsets [P]: dialogue J 0.25–0.75 s (short-form 0.3–0.5 s), dialogue L 0.5–1.5 s, music bridge 1–3 s, ambience bridge 1.5–4 s, effects lead up to ~2 s. Under ~6 frames an offset reads as a sync error; speech leading by more than ~24 frames feels detached. Use split edits on roughly a third to a half of dialogue cuts, not all — constant overlap is mush, and a hard straight cut is punctuation. A sound bridge is the general case (any sound carrying across a picture change: music, ambience, a match sound such as fan→rotor); J/L cuts are how you build most of them.

Silence as an event [P]: thin the mix rather than zeroing it — pull score out 0.5–1.5 s before a reveal line, fade ambience 1–3 s into near-silence for 0.5–2 s before a hit, hold a comic pause 0.4–1 s beyond the natural speech pause with a visual reaction to carry it. Keep one micro-sound (room tone, breath, tick) so the ear knows playback continues. In short-form, more than ~4 s of near-silence without visual escalation reads as a freeze and invites a swipe (full silence/tension system: [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md)).

## 13. Muted-first and sound-on design

Design for both states at once; the evidence and the "85% watch muted" myth are audited in [42-colour-sound-platforms.md](42-colour-sound-platforms.md) and are not repeated here. The editing consequences [P]: first frame and on-screen text carry the premise silently; captions are accurate and readable (see [05-captions.md](05-captions.md)); no essential information exists only in audio, and none only in tiny text. For sound-on viewers, reward the unmute in the first second: spoken promise, recognisable lyric/effect, drop on the visual reveal, or silence→sharp sound — with no dead air before speech starts and music never competing in the speech band. Loop check: the last beat/word should flow into the first without a level jump or a chopped reverb tail, muted and unmuted.

## 14. Stereo, mono and the phone speaker

Keep vocal, kick, bass and snare centred (mid); widen only mids/highs, e.g. side boost +1.5 to +3 dB around 2–12 kHz, and keep lows mono below ~100–120 Hz [P]. Correlation averaging roughly +0.3 to +0.9 is healthy; sustained readings under 0 cancel in mono. Haas-style widening (one side delayed 10–25 ms) comb-filters when summed to mono — notches at f = (2n+1)/(2Δt) — so any widened element must pass a mono check [E/P].

Phone reality [P/M]: small drivers reproduce very little below roughly 150–300 Hz (exact corner varies by model), many phones emphasise 2–4 kHz, and stereo collapses to mono or near-mono. Consequences: a clean 50 Hz sine sub is effectively absent; give bass harmonics (saturation, a mid-bass layer 150–300 Hz, notes written higher) so the missing fundamental is reconstructed by the ear — harmonics at 110/165/220 Hz imply a 55 Hz fundamental the speaker never plays [E]. Presence harshness that was "energy" on monitors becomes the loudest thing on a phone; set vocal level on the phone at low volume, then confirm on monitors/earbuds. Never boost sub to fix a phone mix: it eats headroom, pumps limiters and is heard by nobody.

## 15. Loudness and true peak

BS.1770 measurement in one paragraph [E]: each channel is K-weighted (a ~+4 dB high shelf above ~1.5 kHz modelling head acoustics, plus a ~38 Hz high-pass), mean-squared in 400 ms blocks, channel-weighted (surrounds +1.5 dB, LFE excluded), then gated — blocks under −70 LUFS discarded, then blocks more than 10 LU below the ungated result discarded — so silence does not drag the integrated number down. LUFS and LKFS are the same unit. True peak oversamples (4× at 48 kHz) to estimate inter-sample peaks; it is always at least the sample peak and can sit well above it. Normalisation gain = target − measured; being louder than target gains nothing where normalisation applies.

| Destination | Loudness | True peak | Status |
|---|---:|---:|---|
| EBU R128 broadcast | −23.0 LUFS integrated | ≤ −1 dBTP | [E] Official recommendation; ±1 LU only where target impractical (live), delivery specs often ±0.5 |
| ATSC A/85 US TV | −24 LKFS (dialogue anchor long-form, full mix short-form) | ≤ −2 dBTP | [E] Recommended practice; binding for commercials via CALM Act/FCC |
| Netflix branded near-field | −27 LKFS ±2, dialogue-gated (BS.1770-1) | ≤ −2 dBTP (limiters at −2.3 advised) | [E] Official delivery spec; <15% dialogue falls back to −24 programme (best-practice note) |
| Spotify | −14 LUFS (Premium Loud −11 / Quiet −19) | < −1 dBTP, < −2 if master louder than −14 | [E] Official; quiet tracks lifted only as far as 1 dB headroom allows |
| Apple Podcasts | ~−16 LKFS ±1 (BS.1770-5) | ≤ −1 dBFS true peak | [E] Official recommendation, precondition before encoding |
| Dolby Atmos music | ≤ −18 LKFS integrated (ceiling, not target) | ≤ −1 dBTP | [E] Delivery specification (ADM BWF, 48 kHz/24-bit) |
| YouTube | ~−14 LUFS reference, louder turned down, quieter not turned up | −1 dBTP advised | [E/M] Measured consistently since 2019; YouTube publishes no figure |
| Instagram / TikTok | No published target | −1 dBTP advised | [P] −14 LUFS practical master; any exact "platform spec" quoted is folklore |

Note the conflict this creates with [19-audio-and-platforms.md](19-audio-and-platforms.md), which now lists TikTok only as a measured −14 to −16 LUFS zone: no official TikTok or Instagram loudness specification was found in this study, and [42-colour-sound-platforms.md](42-colour-sound-platforms.md) reaches the same conclusion. Treat −16 for TikTok as unverified until a primary source appears; one −14 LUFS / −1 dBTP / 48 kHz stereo master remains the safest single social deliverable [P]. Apple Music stereo Sound Check around −16 LUFS is likewise measured, not an official published target [M].

Worked examples: a Reel measuring −19.5 LUFS / −3.0 dBTP needs +5.5 dB to reach −14, which would put true peak at +2.5 dBTP — impossible linearly, so either limit/compress ~4.5 dB of peaks first or accept a quieter, cleaner master. Spotify's own example: a −20 LUFS track with −5 dBTP peaks is lifted only to −16 LUFS, because 1 dB of headroom is reserved for lossy encoding [E]. Short-form caveat: integrated loudness over 15–30 s is dominated by the loudest section, so a loud intro can make quiet dialogue measure "correct" while sounding buried — check short-term loudness and dialogue level separately, not only the integrated number [P]. Lossy encoding (AAC/Opus/MP3) can raise peaks roughly 0.5–1.5 dB depending on codec, bitrate and content [P/M]: true-peak limiter last in the chain, ceiling −1 dBTP standard, −2 dBTP for loud/bass-heavy masters and Netflix-style delivery, then re-measure the encoded file, not the session.

## 16. Reverb

RT60 is decay time, not wet level: a long quiet tail and a short loud one are different tools [E/P]. Pre-delay 10–40 ms keeps the dry voice in front of the space (tempo-synced option: a 1/64 note = 60,000/BPM/16 ms, ≈31 ms at 120 BPM). Always EQ the return: high-pass 150–300 Hz (up to 400–500 Hz for dense vocal plates), low-pass 6–10 kHz, so the tail sits behind the source instead of muddying it [P]. Starting decays [P]: room 0.3–1.5 s, plate 0.5–4 s (vocal 1.0–2.5 s), spring 0.5–3 s, hall 1.5–3.5 s, cathedral 4–10 s as effect only, convolution for matching a real location. Fast arrangements need hall under ~2 s or a ducked tail, or phrases smear into each other. Working template: short room ~0.8 s as glue, plate 1.5–2 s for voice, long hall 2.5 s+ reserved for moments — sends at 100% wet, level set by the return fader, de-esser on the return if esses bloom in the tail.

## 17. FFmpeg recipes (verified locally)

Full cookbook and gotchas: [16-ffmpeg-recipes.md](16-ffmpeg-recipes.md) sections 10–12. The two recipes a sound editor reaches for daily, re-verified 2027-01-02 on FFmpeg 9.1 with synthetic audio [E, local test]:

```bash
# 1) Two-pass loudnorm: measure, then apply with measured values (linear = one constant gain)
ffmpeg -i in.mp4 -vn -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
ffmpeg -i in.mp4 -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true" -ar 48000 -c:v copy -c:a aac -b:a 192k out.mp4
# Verify the output, never trust the command: integrated, LRA and true peak summary
ffmpeg -i out.mp4 -af ebur128=peak=true -f null -
```

Gotchas that bite: `loudnorm` defaults are broadcast-shaped (I=−24, TP=−2, LRA=7); dynamic mode upsamples internally to 192 kHz, so set `-ar 48000` explicitly; if the required gain would breach TP, linear mode silently falls back to dynamic (compressing) — check `normalization_type` in the JSON. In the local test a −29.10 LUFS source normalised toward −14 landed at −13.7 LUFS / −8.6 dBTP: within the ±0.5 LU pass band, and exactly why output verification is a step, not a courtesy. Never loudnorm twice in a chain, and duck before loudnorm, never after.

```bash
# 2) Duck music under voice (sidechaincompress: first input is compressed, second is the key)
ffmpeg -i video.mp4 -i music.mp3 -filter_complex \
  "[1:a]volume=0.35[mus];[0:a]asplit=2[voice][key];\
   [mus][key]sidechaincompress=threshold=0.02:ratio=8:attack=5:release=300[ducked];\
   [voice][ducked]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k out.mp4
```

`threshold` is linear (0.02 ≈ −34 dBFS), `attack`/`release` are milliseconds, and `amix` needs `normalize=0` or newer builds quietly halve levels. Measure the ducked stem on its own (map `[ducked]` alone) during voice-on and voice-off seconds; section 11 shows why the ratio alone does not tell you the depth. For dialogue cleanup in FFmpeg, prefer gentle tools (`highpass=f=90`, `afftdn` for steady noise, `acompressor` with the section 9 settings) and audition every pass — command-line de-noise has the same artifact limits as any spectral tool.

## 18. QC: the phone-speaker pass

Run in order, on the exported file, not the session [P]:
1. **Meters**: integrated loudness within ±0.5 LU of target, true peak at or under ceiling, re-measured after AAC/Opus encode.
2. **Phone speaker, arm's length, ~50% volume**: every word intelligible first listen, no harsh presence sting, bass line still followable via harmonics, impacts still land.
3. **Mono sum**: nothing essential drops or turns hollow; vocal level holds within ~2 dB of stereo impression.
4. **Quiet check**: play at low volume / walk into the next room — dialogue should remain the last thing audible, music and ambience should disappear first.
5. **Earbuds/headphones**: clicks at splices, breath and room-tone pumping, de-esser lisp, noise-reduction warble, reverb tail chops at the loop point.
6. **Muted**: premise, captions and payoff legible with no sound (section 13).
7. **Loop and fresh ears**: last 2 s into first 2 s, three repeats, no level jump or chopped tail; then one listener who has not heard it, asked only "what was said?" — transcription errors locate masking better than any meter.

## 19. Common mistakes and rejected myths

- Processing before editing; compressing a comp that still contains fluffs, clicks and level jumps [P].
- Deleting all breaths, gating dialogue hard, or leaving digital-zero gaps — robotic voice, chopped tails, audible holes [P].
- Static EQ cut for sibilance; presence boost without re-checking esses; copying threshold numbers between recordings [P].
- One heavy noise-reduction pass; learning a noise profile from a selection containing speech/breaths [E/P].
- Music faded out mid-phrase, cut off the downbeat, or ducked by ratio headline instead of measured stem depth [P/E].
- Whoosh/riser/impact on every cut; identical effect file repeated; sub-only impacts for a phone audience [P].
- Mastering louder than the normalisation target for "impact", sample-peak limiting at 0 dBFS, or trusting session meters instead of measuring the encoded file [E/P].
- [G] "Instagram/TikTok loudness spec is exactly −14/−16 LUFS" — no published specification found; −14/−1 is a practical master, not a platform rule (section 15).
- [G] "85% watch muted, so sound does not matter" — a 2016 Facebook-content statistic misapplied to modern Reels; evidence audited in [42-colour-sound-platforms.md](42-colour-sound-platforms.md).
- [G] Magic frequencies/settings ("always cut 300 Hz"), "8D audio" as a format, infrasound fear frequencies, absolute key-emotion claims — starting points at best, marketing/legend at worst; see [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md).

## 20. Advanced techniques

- **Serial and parallel compression**: fast peak-catcher (higher ratio, fast attack) into a slow leveller (2:1–3:1, slow attack/release) for dynamic speakers; or blend a heavily compressed copy under the dry voice for density without pumping [P]. Watch total gain reduction, not per-stage numbers.
- **Dynamic EQ / spectral ducking**: cut music only in the 1–4 kHz voice pocket, only while speech is present (−2 to −3 dB), preserving bass and energy that broadband ducking removes [P] (detail: [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md)).
- **Dialogue matching**: when takes/microphones differ, match with clip EQ, level and a shared short room reverb/convolution of the location before reaching for noise reduction; ADR matching and lip-sync tolerances are in [41-sound-design-and-scoring.md](41-sound-design-and-scoring.md).
- **Worldising**: play a recording through a speaker in a real space and re-record it (or convolve with that space's impulse response) to seat radio/phone/off-screen sound in the scene; blend ratio acts as sonic depth of field [P].
- **Stems and re-versioning**: print DME stems through the same master chain (or document the difference), archive at mix stage, and keep cue sheets for every music piece — future language, platform and muted versions depend on it [P].
- **Loudness-range design**: for phone-first work, deliberately narrow LRA (raise quiet dialogue by rides/compression, cap effect peaks) instead of letting integrated loudness hide buried lines; broadcast LRA guidance does not transfer to a noisy street [P].

## 21. Practical assignment

Build a 30 s piece containing: spoken dialogue/voiceover (≥15 s), music edited to length, ambience or room tone, at least three Foley/effect events, one J-cut and one L-cut, and a clean loop. Deliver the stereo master plus dialogue/music/effects stems and a one-page log of settings used.

Pass criteria (all measurable):
- Integrated loudness −14.0 ±0.5 LUFS and true peak ≤ −1.0 dBTP on the final encoded file, verified with `ebur128=peak=true` or equivalent meter, values logged.
- Music edit lands on downbeats/phrase boundaries; the join is inaudible to a fresh listener at full speed, and bar/phrase maths is shown in the log.
- Ducking measured on the music stem: music drops 6–15 dB during speech versus gaps, with no audible pumping in word gaps.
- No digital-silence gap under dialogue longer than 100 ms; room tone/ambience present throughout, walla (if used) contains no recognisable word.
- Phone-speaker QC (section 18) passed and logged: full transcription of dialogue by a fresh listener at arm's length, mono check with no essential element lost, muted pass legible.
- No splice clicks, plosive thumps or de-esser lisp audible on headphones; breaths present but not distracting.
- Loop repeats three times without level jump or chopped tail.

## 22. Confidence

- **Knows** [E/P]: BS.1770 gating/K-weighting/true-peak method; official loudness targets for EBU R128, ATSC A/85, Netflix, Spotify, Apple Podcasts and Dolby Atmos music; measured-not-official status of YouTube ~−14 and the absence of a published Instagram/TikTok target; dialogue-edit order, room-tone/Foley/ambience structure, J/L definitions, music phrase maths, ducking arithmetic.
- **Can execute**: dialogue comp/cleanup chain, EQ/compression/de-esser starting points with loudness-matched A/B, music phrase edits, sidechain and hand-ridden ducking, two-pass loudnorm with output verification, phone/mono/muted QC.
- **Tested**: FFmpeg 9.1 loudnorm two-pass and sidechain ducking on synthetic audio 2027-01-02 (landed −13.7 LUFS vs −14 target; measured 8.3 dB duck vs 8.8 dB predicted); loudness/beat/sync work in earlier guides. Not yet tested: full dialogue-edit + Foley + ambience build on a real 30 s piece against the section 21 criteria, and de-noise/de-reverb limits on genuinely noisy location audio. Those remain documented practice [P], not proven skill, until the assignment is run and scored.

## References

- ITU-R BS.1770, *Algorithms to measure audio programme loudness and true-peak audio level*; EBU R128 (2020), https://tech.ebu.ch/docs/r/r128v4_0.pdf
- ATSC A/85:2026-07 Annex M, loudness and true-peak quick reference, https://www.atsc.org/wp-content/uploads/2026/07/A85-2026-07-Annex-M.pdf
- Netflix, *Sound Mix Specifications and Best Practices — Branded titles*, https://studiopartner.netflix.net/studio/branded-sound-mix-spec-and-best-practices
- Spotify for Artists, *Loudness normalization on Spotify*, https://support.spotify.com/uk/artists/article/loudness-normalization/
- Apple Podcasts for Creators, *Audio requirements*, https://podcasters.apple.com/support/893-audio-requirements
- Universal Music Group, *Dolby Atmos Audio Servicing Asset Specifications* (−18 LKFS max, −1 dBTP), https://contentguide.universalmusic.com/dolby-atmos-audio-servicing-asset-specifications/
- Adobe Premiere Help, *Create J and L cuts in Premiere*, https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-j-cuts-and-l-cuts.html
- iZotope RX 12 User Guide, *Spectral De-noise*, https://docs.izotope.com/rx12/en/spectral-de-noise.html ; iZotope vocal EQ/de-essing guides, https://izotope.com/community/blog/eq-cheat-sheet
- Consonant intensity and intelligibility in noise, *Journal of the Acoustical Society of America* (2011), https://pmc.ncbi.nlm.nih.gov/articles/PMC3248061/
- Dialogue editing, room tone, Foley, ambience/walla, reverb and phone-translation practice: professional references surveyed 2027-01-01/02, treated as [P]; YouTube ~−14 LUFS turn-down: third-party measurements since 2019, measured, not official. FFmpeg filters documentation (`loudnorm`, `sidechaincompress`, `ebur128`, `amix`); local verification on FFmpeg 9.1, 2027-01-02.
