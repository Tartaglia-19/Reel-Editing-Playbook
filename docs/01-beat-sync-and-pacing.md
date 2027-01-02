# Beat Sync & Pacing
Beat sync is the difference between an edit that feels intentional and one that feels random — but it is a servant of meaning, not a metronome to obey
blindly. This guide is the practical reference: detect the grid, decide which events deserve it, pace shots by function, and verify frame by frame.
Deep theory: [31 Editing Theory and Pacing](31-editing-theory-and-pacing.md). Sound craft: [34 Sound Editing](34-sound-editing.md). Why viewers stay
or leave: [44 Attention & Retention Science](44-attention-retention-science.md). Copy-paste commands: [16 FFmpeg Recipes](16-ffmpeg-recipes.md).
Caption timing detail: [05 Captions](05-captions.md).

Evidence labels used throughout: **[study]** peer-reviewed or large-sample research · **[official]** publisher/standards documentation ·
**[consensus]** convergent professional practice · **[heuristic]** a working rule of thumb — useful, not proven. Anything else is flagged
**unverified** where it appears.

## 1. Principles
1. **Sync events, not everything.** Cuts, caption changes, sound effects (SFX) and motion peaks are candidates. Cutting on every beat for 30 seconds
  is visual shouting; the grid should be felt, not counted. [consensus]
2. **Hierarchy of musical time.** Phrase > bar > beat > subdivision. Structural changes (new section, reveal, punchline) belong on phrase or bar
  lines; ordinary cuts on beats; accents and SFX may use half-beats. [consensus]
3. **Pacing is information rate.** A shot lasts as long as its information needs — no longer (dead air), no shorter (unreadable). Beat length is a
  convenient ruler, not the reason. [consensus]
4. **Contrast creates rhythm.** Fast only reads as fast next to slow. Vary shot lengths in packets (see §6) instead of locking one interval. [study]
5. **The first frame and first cut carry the hook.** Whatever the tempo, the opening promise and its first development must land immediately;
  retention science is in guide 44, not repeated here. [consensus]

## 2. Terminology
| Term | Meaning |
|---|---|
| BPM | Beats per minute; the tempo. Beat interval = `60 / BPM` seconds |
| Beat | One pulse of the tempo grid |
| Downbeat | Beat 1 of a bar; usually the strongest |
| Bar / measure | One cycle of the time signature (4 beats in 4/4) |
| Phrase | A musical sentence, commonly 4, 8 or 16 bars in popular music [heuristic] |
| Onset | The start of a sound event (a drum hit, a note, a syllable) |
| Onset strength | A signal that spikes at onsets; input to beat trackers |
| Grid / beat map | The list of beat times for a track |
| Half/double time | Feeling or cutting at BPM/2 or BPM×2 of the notated tempo |
| Swing / shuffle | Subdivisions played unevenly (long–short); the grid is not straight |
| J-cut / L-cut | Next shot's audio starts early / previous audio carries over (§7) |
| ASL / MSL | Average / median shot length of a sequence |

## 3. The maths
```text
beat seconds   = 60 / BPM
bar seconds    = beats-per-bar × 60 / BPM      (4/4: 240 / BPM)
half-beat      = 30 / BPM
frames per beat = fps × 60 / BPM
```

Worked numbers (4/4, 30 fps):

| BPM | Beat | Bar | 2 beats | 8 bars | Frames/beat |
|---|---|---|---|---|---|
| 90 | 0.667s | 2.667s | 1.333s | 21.33s | 20.0 |
| 120 | 0.500s | 2.000s | 1.000s | 16.00s | 15.0 |
| 134 | 0.448s | 1.791s | 0.896s | 14.33s | 13.4 |
| 150 | 0.400s | 1.600s | 0.800s | 12.80s | 12.0 |

Note 134 BPM at 30 fps: a beat is 13.4 frames, so beat-locked cuts cannot all land on whole frames — they alternate 13/14-frame shots. That is normal;
rounding to the nearest frame keeps error under half a frame (≈17 ms at 30 fps), far inside perception limits (§5). [official: frame arithmetic]

## 4. Detecting real beats
### 4.1 With an audio file: librosa
`librosa.beat.beat_track` estimates tempo from an onset-strength envelope, then uses dynamic programming to choose beat times that both sit on strong
onsets and keep a regular spacing near that tempo — the method of the 2007 dynamic-programming beat-tracking paper it implements. [study][official]

```python
import librosa

y, sr = librosa.load("track.wav", sr=22050, mono=True)
tempo, beat_times = librosa.beat.beat_track(y=y, sr=sr, units="time")
print(float(tempo), beat_times[:8])
```

- `units="time"` returns seconds directly; default is frame indices, which must be converted with `librosa.frames_to_time`. [official]
- `start_bpm` (default 120) is a prior guess, not a measurement. If you know the track is fast, set `start_bpm=140` to bias the estimate. [official]
- `tightness` controls how strictly beats must keep the tempo; raise it for rigid electronic music, lower it for live/human timing. [official]
- Percussive emphasis helps on dense mixes: run the tracker on `librosa.effects.percussive(y)` when vocals or pads confuse it. [official]

### 4.2 Verify — trackers fail in known ways
A beat tracker output is a hypothesis. Check all four before cutting: [study]

1. **Octave error:** reported tempo is half or double the felt tempo (e.g. 67 instead of 134). Fix by halving/doubling; the beat *times* may still be
  usable every other beat.
2. **Phase error:** beats are regular but shifted — landing between drum hits, or on beat 2 instead of the downbeat. Shift the grid by the offset to
  the nearest strong onset; identify downbeats by ear (kick + chord change + phrase start usually coincide). [consensus]
3. **Drift:** live recordings and tempo ramps break a fixed grid. Use the detected beat times themselves, not `start + n × interval`, or use a
  variable-tempo method (`librosa.beat.plp`, predominant local pulse). [official]
4. **Intro/outro and breakdowns:** sparse sections give the tracker little to lock to; beats there are interpolated. Mark them low-confidence and cut
  those sections by ear. [study]

Sanity check by numbers: median inter-beat interval should equal `60/BPM` within ~2%, and intervals should not alternate long/short unless the track
genuinely swings. [heuristic]

### 4.3 Without the audio file (track added later in-app)
Cut on a BPM grid: pick the tempo, choose a grid origin (the first downbeat of the section you will use), and place cuts at origin + multiples of the
beat/bar interval. State the assumption in your edit notes — tempo, origin, time signature — because if the in-app track starts at a different offset,
every cut shifts together and one global nudge fixes it. [consensus] Risk: an unverified BPM from a lookup site can be an octave off or simply wrong;
verify against any audible reference before committing. **Unverified** until checked by ear.

## 5. How tight must sync be?
- Video is frame-quantised: at 30 fps the smallest placement step is 33 ms, so "on the beat" means within ±17 ms after rounding. [official]
- For audio–visual synchrony generally, broadcast research summarised in ITU-R BT.1359 puts detectability at roughly **+45 ms (sound early) to −125 ms
  (sound late)** for speech; sound arriving early is noticed far sooner than sound arriving late. [official] Music cuts are more forgiving than
  lip-sync, but the asymmetry is a useful bias: if you must miss, miss late, not early. [heuristic]
- Practical snapping rule: move a planned cut to the nearest beat only if it shifts by ≤0.15 s; beyond that you are changing the shot's meaning to
  serve the grid — instead move to the next bar line or leave the cut where the action wants it. [heuristic]
- SFX and caption pops should land **on** the onset frame, not after it; a caption that appears a frame or two before its word reads as anticipation,
  several frames after reads as lag. Caption system: guide 05. [consensus]

## 6. Pacing: shot length by function
Film evidence for scale: across 150 popular films (1935–2005), average shot length fell to roughly 4 s in modern releases, and shot lengths
increasingly cluster in packets of similar length (a 1/f pattern) rather than varying randomly. [study] Short-form vertical video runs far faster than
cinema, but the packet principle transfers: group similar lengths, then change gear.

Working ranges for vertical short-form — starting points to test, not laws:

| Section | Shot length | Grid choice | Label |
|---|---|---|---|
| Hook (first shot) | 0.5–2 s, one clear promise | Starts on a downbeat or before the music | [heuristic] |
| Setup / calm | 2–3 s | Every bar or 2 bars | [heuristic] |
| Development | 1.5–3 s | Every 2 beats to 1 bar | [heuristic] |
| Payoff montage | 0.4–1 s | Every beat or half-beat | [heuristic] |
| Emotional hold | 2–4 s, minimal cutting | Let a phrase breathe | [consensus] |
| Loop point | Final shot rhymes with first | End exactly on a bar/phrase line | [consensus] |

Rules that matter more than the table:

- **Save the biggest visual moment for a musical event** — the drop, the chorus entry, the last bar of a phrase. Spending it mid-bar wastes both.
  [consensus]
- **Cut on motion or gesture**, ideally mid-action so movement carries across the join (§7). Cutting after action fully stops creates a visible full
  stop. [consensus]
- **Kill dead air at the head and tail of clips.** Trimming 200 ms from 20 clips returns 4 s of runtime — often the difference between a loop that
  replays and one that drags. [heuristic, arithmetic exact]
- **One new thing per shot.** If a shot needs two reads (face + text + prop), it needs more time or a split. Reading-time maths: guide 44 §6 / guide
  05.
- **Silence and stillness are pacing tools.** A held shot or a beat of near-silence before a payoff increases its impact; constant maximum speed
  flattens everything. [consensus]

## 7. Cut types that serve rhythm
- **Cut on action:** movement starts in shot A, finishes in shot B; the eye follows the motion and barely registers the join. Overlap the action by a
  few frames rather than repeating or skipping part of it. [consensus]
- **J-cut:** next shot's audio begins before its picture — hear the door, then see it. Pulls the viewer forward; also lets a musical accent land
  before the visual change. [consensus]
- **L-cut:** picture changes while previous audio continues — reaction shots under a line, or a visual cut on the beat while a vocal phrase completes.
  [consensus]
- **Match cut:** shape, movement or sound rhymes across the join; strongest on a downbeat or phrase boundary where the music also turns. [consensus]
- **Jump cut:** same framing, time removed. In short-form it is a deliberate energy device; keep the subject's position consistent so only time jumps.
  [consensus]

## 8. Zoom pulse (use sparingly)
A subtle scale pulse on the beat can glue a static shot to the track. Feed `zoompan` an upscaled source so the zoom has resolution headroom (guide
02), and drive the phase from the frame counter `in` — **`t` is not a valid zoompan variable** (verified: FFmpeg 9.1 rejects it; earlier versions of
this guide printed a broken expression).

```bash
# 134 BPM pulse at 30 fps: one pulse per beat, ±5% scale
ffmpeg -i in.mp4 -vf "scale=2160:3840:flags=lanczos,\
zoompan=z='1+0.05*abs(sin(PI*in*134/(60*30)))':\
x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30" \
-c:v libx264 -crf 18 -pix_fmt yuv420p out.mp4
```

General form: `abs(sin(PI*in*BPM/(60*fps)))` peaks once per beat. Keep amplitude ≤0.05, apply to a section (not the whole video), and ease it in/out
by ramping the amplitude across the section boundary. [heuristic] Smoke-tested on synthetic media (FFmpeg 9.1): output 1080×1920, 30 fps, correct
frame count. The librosa recipe above was **not** executed in this environment (library not installed); syntax follows the official docs.

## 9. Worked example: 14.3 s loop at 134 BPM
Beat 0.448 s, bar 1.791 s, 8 bars = 14.33 s. [arithmetic]

| Time | Bar | Event | Why there |
|---|---|---|---|
| 0.00 | 1.1 | Hook shot, promise visible in frame 1 | Downbeat + instant read |
| 1.79 | 2.1 | Second angle, same subject | Bar line, development |
| 3.58 | 3.1 | Wider/context shot, hold 2 bars | Breathing packet |
| 7.16 | 5.1 | Payoff begins: cuts every 2 beats (0.90 s) | Phrase boundary, gear change |
| 10.75 | 7.1 | Fastest cuts: every beat (0.45 s), SFX on accents | Peak density near the end |
| 12.54 | 8.1 | Final shot rhymes with hook framing | Sets up the loop |
| 14.33 | 9.1 = 1.1 | Loop restarts on the bar line | No musical seam |

Check: shot lengths form packets (1.79, 1.79, 3.58, then 0.90×4, 0.45×4,
1.79) — variation with structure, not a metronome. [study principle, §6]

## 10. Step-by-step workflow
1. Get the audio if you legally can; otherwise note BPM + grid origin (§4.3).
2. Detect beats (librosa) and run the four verification checks (§4.2).
3. Mark phrase boundaries and the drop/payoff event by listening once, waveform visible. Structure first, cuts second.
4. Assign each section a pacing packet from §6; write the shot list against bar numbers before touching the timeline.
5. Place cuts on the grid, frame-rounded; apply the ≤0.15 s snapping rule.
6. Layer SFX/caption pops on onsets; J/L-cut where meaning needs it.
7. Watch muted (does the visual rhythm read?) and with sound, phone-size. Fix any cut that feels early before any that feels late (§5).
8. Check the loop seam and the first 2 seconds last, at full attention.

## 11. Common mistakes
- **Cutting on every beat** until the edit is exhausting and the drop has nowhere to go. Fix: packets and contrast (§6).
- **Trusting the tracker blindly** — octave/phase errors put every cut confidently in the wrong place. Fix: §4.2 checks, always by ear.
- **Downbeat confusion:** cuts are on beats but sections start mid-bar, so the music turns and the picture doesn't. Fix: mark phrases (§10.3).
- **Snapping meaning to the grid:** dragging a reaction shot 0.4 s to hit a beat destroys the reaction. Fix: the 0.15 s rule (§5).
- **Text that needs 2 s shown for 0.45 s** because the beat said so. Fix: reading time outranks grid; split or hold (guide 05).
- **Linear, uneased zooms/pans** fighting the music's accents. Fix: ease motion, peak velocity near the beat (guide 22). [consensus]
- **Ignoring swing:** straight-grid cuts on a shuffled track feel drunk. Fix: cut on detected onsets, not the idealised grid. [consensus]

## 12. Advanced
- **Half-time/double-time sections:** keep the track, change the cutting rate by 2× at a phrase boundary for a gear-change without new footage.
- **Anticipation cuts:** cut 1–2 frames *before* a downbeat so the new shot is already moving when the beat lands; test by ear, it is easy to overdo.
  [heuristic]
- **Beat-matched motion:** align the fastest point of a whip pan or push-in with the beat, not the start of the move. [consensus]
- **Variable tempo:** for rubato/live material, build the grid from detected onsets per section and accept irregular bar lengths; forcing a fixed BPM
  grid is the error. [study]
- **Silence as a downbeat:** dropping music/SFX for one beat before a reveal makes the returning beat function as the accent. Sound design: guide
  34/41.

## 13. Metrics claims — corrected status
Earlier versions of this guide printed retention and caption/hashtag numbers without sources. Their status now:

- "Strong reels hold ~54% at 3 s, failed ~28%" and "sends/reach 1–2% strong, 3%+ viral": reported from large-sample creator studies, primary data not
  independently audited here. Treat as directional benchmarks only; full context and caveats in [15 Data & Benchmarks](15-data-benchmarks.md) and [18
  Retention Math](18-retention-math.md). [study, as reported]
- Caption-length and hashtag multipliers formerly printed here were **removed**: they belong to [29 Hashtags and Caption
  SEO](29-hashtags-and-caption-seo.md), and later evidence there contradicts treating hashtag count as a distribution lever. Do not cite the old
  figures.
- "Emotional concepts ≤12 s for cold audiences" is a **[heuristic]** from practitioner observation, not a measured threshold. Test against your own
  retention curves (guide 18).

## 14. Practical assignment
Take one track you have the audio for (60–150 BPM) and 6–10 clips.

1. Detect beats with librosa; document tempo, and pass all §4.2 checks.
2. Build a 12–16 s edit: hook ≤2 s, one calm packet (≥2 s shots), one payoff packet (≤1 s shots) starting on a phrase boundary, loop on a bar line.
3. Every cut within 1 frame of a beat/bar line or justified in writing; no snap moved a cut more than 0.15 s.
4. Export 1080×1920, 30 fps (guide 02 settings).

**Pass criteria:** beat map verified by ear with no octave/phase error; section changes on phrase boundaries; muted watch still shows a clear
slow→fast arc; loop seam inaudible; shot-length list shows packets, not a single repeated interval.

## 15. Confidence
- **Knows:** beat/bar maths, tracker method and failure modes, sync tolerances, pacing-packet evidence, cut-type definitions — sourced above.
- **Can execute:** grid construction, snapping, zoom-pulse recipe (smoke-tested), worked-example planning.
- **Tested:** zoompan expression and frame arithmetic on synthetic media (FFmpeg 9.1). **Not tested here:** librosa execution (not installed in this
  environment) and any retention outcome — pacing ranges in §6 remain heuristics until measured against real retention data (guides 15/18/44).

## References
- librosa documentation — beat tracking: https://librosa.org/doc/0.10.2/changelog.html
- librosa paper (SciPy proceedings): https://proceedings.scipy.org/articles/Majora-7b98e3ed-003.pdf
- Beat Tracking by Dynamic Programming (2007): https://hajim.rochester.edu/ece/sites/zduan/teaching/ece472/reading/Ellis_2007.pdf
- Attention and the Evolution of Hollywood Film — 150 films, 1/f shot lengths:
  https://news.cornell.edu/stories/2010/03/study-pattern-movies-mimics-found-our-brain
- Quicker, faster, darker: Hollywood film over 75 years: https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803/
- Audio–visual synchrony thresholds (ITU-R BT.1359 summary):
  https://www.forasoft.com/learn/audio-for-video/articles-audio/lip-sync-itu-r-bt-1359-tolerance-windows
- FFmpeg filters documentation (zoompan): https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/
