# Human Attention & Short-Form Retention Science

> Researched 2027-01-01. English only. No reels generated.
> Evidence labels on every load-bearing claim: **[study]** peer-reviewed / meta-analysis, **[official]** platform or standards body stating its own system/rules, **[consensus]** replicated textbook/practitioner synthesis without one decisive experiment, **[guru-rejected]** widely repeated claim with no primary source, or contradicted by one.
> Rule: algorithm claims use only official Instagram/TikTok/YouTube statements (2025–2026 where available; older official pages flagged by date). No weights, thresholds, or multipliers are official unless a platform published them — none has.

---

## 0. The one-paragraph model

Attention is not a fixed timer that runs out; it is a competitive allocation system. At any instant the visual system privileges (a) semantically important things — above all faces, especially talking faces and eyes — over (b) low-level salience (contrast, colour, motion onset), while (c) top-down goals and gaze cues steer where the next fixation lands **[study]**. What gets held must fit a working-memory focus of roughly **4 chunks** **[study: Cowan 2001]**; everything else competes as cognitive load. Retention over seconds is then driven less by "attention span" than by a running prediction: each moment either confirms a model (habituation, orienting response decays), violates it informatively (prediction error / information gap → curiosity), or overloads/confuses it (extraneous load → exit). Short-form platforms do not measure "attention" directly; they predict, per viewer, behaviours such as watching, finishing, skipping, liking and sending/sharing **[official]**. The editor's job is therefore threefold: win the first fixation, keep chunk count and load inside capacity, and keep the prediction-error rate in the Goldilocks band — novel enough to re-orient, familiar enough to parse — until a peak/end worth remembering and, ideally, sending.

**[guru-rejected] "8-second attention span, shorter than a goldfish (9s)."** Traced to a 2015 Microsoft Canada marketing report citing Statistic Brain; the named sources (Associated Press, US National Library of Medicine/NCBI) could find no such study when BBC *More or Less* and the *Wall Street Journal* checked in 2017; Microsoft's own survey/EEG work (2,000 Canadians; 112 EEG participants) did not produce the 8s figure. Attention duration is task-dependent; there is no single population "span" to design against. What *is* real and narrower: in workplace logging, people switch screens frequently (e.g. mean ~47s, median ~40s per screen in a 2016 study of 40 information workers) — a switching habit, not a biological limit. Never cite 8s/goldfish in a guide, caption, or client deck.

---

## 1. Visual attention & salience

### 1.1 Terminology
- **Salience / saliency:** how much a location stands out from its surround in feature maps (luminance contrast, colour opponency, orientation, motion). Classic bottom-up models (Itti & Koch) average colour/intensity/orientation channels **[consensus]**.
- **Exogenous (stimulus-driven) attention:** involuntary capture by abrupt onsets, motion, high contrast. **Endogenous (goal-driven):** voluntary, top-down selection **[study]**.
- **Covert vs overt orienting:** attention shifts without eye movement (covert, Posner cueing paradigm) vs with a saccade (overt) **[study]**.
- **Centre bias:** in free viewing of scenes/screens, fixations cluster near centre regardless of content — a confound in every eye-tracking claim and a gift in 9:16 framing **[consensus]**.
- **Gaze cueing:** attention spontaneously shifts in the direction another person is looking; faster responses to gazed-at peripheral targets, enhanced by emotional expression **[study]**.
- **Fixation / saccade:** eyes dwell ~200–300ms per fixation in scene viewing (shorter in reading), then jump; saccade programming takes roughly 180–200ms, covert attention can shift in ~50–100ms **[study/consensus]**. Practical consequence: in the first 500ms a viewer makes only ~2 fixations. Frame 1 must be legible in 2 fixations.

### 1.2 Faces beat salience **[study]**
- In dynamic conversation scenes, faces — particularly **talking faces, attracting roughly twice the gaze of mute faces** — best explained eye positions; low-level static (luminance contrast) and dynamic (motion amplitude) saliency were *not* relevant predictors in social scenes. Original soundtrack made gaze follow speech turn-taking more closely (Võ et al.-lineage work, *Journal of Vision* 2014).
- Adding a face channel to a saliency model: in free viewing, **88.9% probability of fixating a face within the first two fixations**; even when searching for a non-face object, faces were fixated first in ~52% of trials within two fixations. Model AUC jumped e.g. 0.53 → 0.71 (SM → SM+face) on a representative image; face-augmented model won on 154/176 face images (p < 10⁻²²).
- Within a moving face, gaze is functional, not fixed on eyes: fixations to eyes rise with eye contact to camera, to mouth when speaking, to nose as anchor during fast head motion; removing speech audio reduces face/mouth fixations (*Journal of Vision* 2012).
- **Applications:** (1) A face in frame 1 is the strongest legal "hook device" — stronger than a zoom, flash, or saturated graphic. (2) Talking-to-camera beats silent face beats no face for gaze capture; if the format has no face, you must buy attention with motion onset + text chunk (see §3) and accept a higher skip risk. (3) Do not put critical text where a face will pull gaze away from it; put text adjacent to the face/mouth line, or sequence face → text, not face *vs* text. (4) Eye contact to lens at the hook and at the payoff; gaze away = cue to look elsewhere — use deliberately to point at the object/text you want read next (gaze cueing), never accidentally at frame edge/off-screen nothing.

### 1.3 Motion, contrast, abrupt onset **[study]**
- Sudden appearance of an unexpected object reflexively allocates spatial attention **within ~100ms**, without eye movement, transiently improving perception at that location; reward-predictive onsets spread enhancement more broadly (Butler 2020, *Journal of Vision*).
- Peripheral cueing: facilitation at cued location at short cue–target delays (<~100ms), reversing to **inhibition of return** at longer delays — the system discourages re-fixating the same spot. Editing translation: a pop-in/whip/zoom buys one orienting response, not sustained attention; repeating the identical pop at the same location yields diminishing returns (habituation, §4).
- Contrast/colour singletons capture attention mainly when they match the viewer's current attentional set (contingent capture debate); in cluttered social scenes they lose to faces. **[consensus]** Saturated red/yellow text on a busy background is not a hook; it is extraneous load (§2.2).
- **Motion hierarchy for 9:16 [consensus, derived]:** (1) face movement/speech, (2) subject moving toward camera / looming (size increase), (3) camera push-in, (4) object abrupt onset in centre third, (5) peripheral graphic motion. Peripheral motion during a talking segment actively steals fixations from the mouth — the exact place speech comprehension needs them.

### 1.4 Gaze cueing as an editing tool **[study → application]**
- A central face looking left/right speeds responses to targets on the gazed-at side; emotional faces enhance the effect; the effect is largely covert (eye movements infrequent in lab paradigms), so it works even when the viewer does not consciously follow the look.
- **Steps:** hook face looks at lens (capture) → glance/point/head-turn toward payoff object or text (cue) → cut or reveal within ~300–500ms while the cue is active → payoff lands where gaze was sent. A look with no payoff at its target trains the viewer that cues lie; two lying cues and the third is ignored.
- **Mistake:** stock B-roll where the subject looks out of frame at nothing while the caption carries the meaning. Gaze and text fight; both lose.

---

## 2. Working memory & cognitive load

### 2.1 ~4 chunks **[study]**
- Miller (1956) "7 ± 2" was, per Cowan (2001, *Behavioral and Brain Sciences* 24:87–185), a rough/rhetorical estimate. When rehearsal and long-term-memory recoding into larger chunks are blocked, a **single central capacity limit averaging about 4 chunks (range ~3–5)** fits a wide variety of paradigms. A chunk is a meaningful unit (a word, a familiar phrase, a known face+name), not a character or a pixel.
- Later estimates stay 3–5 in young adults; recall of longer verbal chunks (short sentences) is ~3–4. Capacity varies by person (~2–6) and by familiarity: expertise enlarges chunks, so a fan parses "offside trap" as 1 chunk, a novice as 4+.
- **Design rule [consensus application]:** at any moment, the viewer should need to hold **≤4 new chunks**: e.g. (1) who/where, (2) what is at stake/question, (3) the new fact/action, (4) where it is heading. A fifth simultaneous novelty (new location + new character + new text line + new sound + new graphic) does not add richness; it evicts one of the first four — usually the question that was keeping them watching.
- Chunking is the editor's superpower: familiar formats (POV caption, before/after split, countdown, reaction inset) compress many elements into 1 chunk for a habituated audience. This is why trend formats retain: not magic, pre-chunked schema. Conversely, a wholly novel visual grammar spends the entire budget on parsing form, leaving none for content — introduce at most one formal novelty per video, on top of a familiar scaffold.

### 2.2 Cognitive load theory **[study/consensus: Sweller 1988 onward]**
- **Intrinsic load:** element interactivity of the content itself for this viewer. Cannot be deleted, only sequenced/segmented (simple → complex, part → whole).
- **Extraneous load:** load imposed by presentation — clutter, split attention, redundancy, hunting for the relevant element. Pure waste; the editor owns it.
- **Germane load:** in current formulation, not a third additive source but working-memory resources devoted to intrinsic processing/schema building (Sweller 2010 recast). Freeing capacity from extraneous load is what allows germane processing.
- **Split-attention effect** (Chandler & Sweller 1991): mutually referring sources separated in space/time (diagram here, labels there; face here, caption at bottom, action top) force search-and-match work. Fix: physically integrate — label on the object, caption adjacent to speaker, arrow/point instead of "look at the top left".
- **Redundancy effect:** narrating verbatim text already on screen, when either alone suffices, can impair learning vs one stream. **Important boundary for short-form:** captions are not redundant when audio is off, accented, noisy, or the viewer is a non-native listener; redundancy findings come from instructional settings with attentive learners. Treat verbatim captions as accessibility + muted-viewing insurance (§6), but do not stack *three* identical streams (voice + verbatim captions + a separate headline saying the same words) — pick headline-as-hook *or* captions-as-transcript per beat.
- **Modality effect:** splitting across visual + auditory channels (picture + spoken words) can beat picture + written words for the same content, because channels partially separate. Translation: voiceover over B-roll often retains better than dense text over B-roll at equal information rate — if the viewer has sound on. Design for both: audio carries story, text carries the chunk anchors.
- **Expertise reversal:** supports that help novices (labels, recaps, slow walkthrough) become redundant load for experts/fans. A recap that saves a cold viewer bores a follower; put recaps in the first 2s as a hook restatement, not mid-video as a lecture.

### 2.3 Information density, quantified **[consensus]**
- Speech: conversational English ~150–160 wpm; fast creator speech 170–190 wpm is intelligible with captions, exhausting without. Above ~200 wpm, comprehension and recall drop for non-native listeners first — the exact unconnected audience ranking systems test you on **[official: unconnected reach, §8]**.
- New-chunk rate: roughly **1 new chunk per 2–4 seconds** in explanatory content; comedy/mood content can run far lower (1 chunk per video) because emotion, not information, is the payload. If your script introduces a new name/place/rule every sentence, no edit trick saves it — cut chunks, not frames.
- **Mistakes:** (a) Hook text + spoken hook + visual gag + location change in 1.5s (5 chunks). (b) Lower-third name, handle, location, date, and subtitle simultaneously. (c) Assuming the viewer read the caption on the previous video in a series — cold viewers are the majority on recommended feeds; every video must re-chunk its premise inside itself.

---

## 3. Hook timing: what evidence actually exists

### 3.1 The honest state of evidence
- There is **no peer-reviewed constant** for "hook in X seconds" in short-form video. Anyone quoting "1.7 seconds" or "you have 3 seconds before the brain decides" as neuroscience is laundering a platform metric or a guru rule **[guru-rejected as science]**.
- What exists: (1) platform-defined early windows — Instagram **skip rate = % of views skipped during the first 3 seconds** (added Aug 2025, replacing view rate; Meta developer definition: skipped views ÷ initial views, labelled estimated/in development) **[official]**; YouTube Shorts **"stayed to watch" / % who chose to view** vs swiped away, and **engaged views** (watching past the initial seconds) **[official]**; (2) fixation maths — ~2 fixations in 500ms, first saccade ~180–200ms **[study]**; (3) large-sample practitioner datasets (brand/creator analytics) showing steep early drop-off — correlational, niche-dependent, not causal thresholds **[consensus]**.
- Brand-reel benchmark context (Socialinsider, 9,771,822 brand reels, Jan–Jun 2026, as reported): average skip rate ~60.5–65.5% depending on account size. That is a *brand-account average*, not a target, not creator data, and Instagram publishes no benchmark **[official: no benchmark published]**. Use your own median (last 20 reels) as the baseline; a skip rate is only meaningful relative to your format/audience/length.

### 3.2 A defensible hook specification **[consensus, built from §1–2]**
- **Frame 1 (0ms):** one chunk, instantly parseable: face mid-expression/mid-action, or the payoff object, or a 3–7-word text promise in the centre third. No fade-in, no logo, no establishing wide that needs 2s to read, no black frames. The first frame is also the thumbnail in grids/profile — it must work frozen.
- **0–1s:** motion onset or speech already in progress (start mid-sentence/mid-action; delete "hey guys, so today…"). Audio onset matters: talking face captures gaze (§1.2); silence + static image in second 1 is the weakest opening combination.
- **1–3s:** state the information gap (§4.2) in words *or* show the anomaly. By 3s the viewer must be able to answer: who/what, what is unresolved, why it might pay off for *me*. This aligns with, but is not proven by, the 3s skip-rate window **[official metric, consensus inference]**.
- **Promise–payoff contract:** the hook is a prediction the rest of the video must confirm. Clickbait that violates the prediction buys skip-rate survival and pays with mid-video cliff + low satisfaction signals (YouTube explicitly optimises satisfaction, not just watch time **[official]**; Instagram sends require the viewer to stake their name on it, §7).
- **Hook types ranked by mechanism, not fashion:** (1) anomaly/prediction error (something visibly wrong/impossible), (2) information gap with partial knowledge ("the third one is why…"), (3) identity call-out (specific tribe/situation — chunk = "me"), (4) payoff-first (result shown, process withheld), (5) question (weakest alone; needs a visual anomaly or stake attached). **[consensus]**

### 3.3 Pattern interrupts — renamed, not magic
- "Pattern interrupt every 2–3 seconds" is guru packaging of two real effects: orienting response to change (§4.1) and habituation to sameness. There is no validated 2–3s cadence **[guru-rejected as a constant]**.
- What the evidence supports: change re-orients; *meaningful* change (new chunk, angle that reveals, scale change, sound change tied to story) re-orients without adding extraneous load; *arbitrary* change (random zoom punch, flash, emoji pop, caption colour cycling) spends chunk budget on form and habituates within a few repetitions — by the fifth identical punch-in, it is the pattern, and the interrupt is now stopping.
- **Working cadence [consensus]:** a perceptible change of shot/scale/sound/text at least every ~3–5s in talking formats, every beat in montage, and *whenever the retention curve of your last similar video dipped* — your curve, not a guru's, sets the cadence. Stillness is also an interrupt when the feed around you is frantic: a held, quiet, beautiful frame after three cuts re-orients by contrast. Calm scenic mood reels retaining at high share rates are the existence proof that "interrupt = faster" is false.


---

## 4. Prediction error, curiosity, habituation

### 4.1 Orienting response & habituation **[study]**
- Sokolov's stimulus-model comparator: repeated presentation builds an internal model; input matching the model inhibits responding (**habituation** — response decrement to a repeated inconsequential stimulus), mismatch elicits the **orienting response**. Human autonomic habituation typically asymptotes within ~2–20 presentations depending on measure; dishabituation/recovery occurs to a deviant stimulus, and spontaneous recovery after a delay.
- Editing translation: the *same* shot scale, caption style, sound, and sentence rhythm repeated becomes invisible. Variation must be in a dimension the viewer tracks (story, emotion, scale, information), not only in decoration. Series formats exploit the other side: a stable container (same framing/caption/ritual) habituates as *form*, freeing chunks for new *content* — ritual + novelty, not novelty everywhere.
- **Mere exposure** (Zajonc 1968; Bornstein 1989 meta-analysis, r ≈ 0.26; Montoya et al. 2017, 268 curve estimates, inverted-U): repeated brief exposure increases liking, peaking around ~10–20 presentations, then boredom/satiation can reverse it; brief/unnoticed exposures and delayed ratings strengthen it. This is the science under "post consistently in a recognisable format" — and its limit: the 30th identical execution is not familiarity, it is satiation. Rotate one element before the curve turns.

### 4.2 Information gap & curiosity **[study/consensus]**
- Loewenstein (1994): curiosity is a deprivation-like drive triggered by a *perceived gap* between current knowledge and a desired state — crucially, you must know enough to see the gap. Zero knowledge → no curiosity; full knowledge → none; curiosity peaks in between (inverted-U with confidence, shown in trivia paradigms; Kang et al. 2009, Gruber et al. 2014 link curiosity states to reward circuitry and better memory for the answer).
- **Hook corollary:** "You won't believe what happened" gives no partial knowledge → weak gap. "I quit my job with ₹0 saved — day 1" gives who, stake, and a visible missing piece → strong gap. Specificity is not spoiling; specificity *creates* the gap. (Currency/example illustrative.)
- **Open loops:** guru term for a withheld resolution. The mechanism is real (gap + prediction), the claimed Zeigarnik-effect justification is overstated — Zeigarnik (1927) concerned memory for interrupted tasks, with mixed replication as a general "unfinished = unforgettable" law **[guru-rejected as cited; consensus as gap-keeping]**. Practical rules: open at most **2 loops at once** (chunk budget, §2.1); close the small loop before opening the next; never end a standalone video with the main loop open unless the format is an explicit series — unresolved ≠ intriguing when satisfaction is a ranking input **[official: YouTube satisfaction]**.
- Dopamine framing: dopamine signalling tracks **reward prediction error** (Schultz) — response migrates to the predictive cue and vanishes at a fully predicted reward; surprise better-than-expected re-activates it. Creator translation without neurobabble: *anticipation* is the pleasurable, attention-holding state; a payoff exactly as predicted feels flat; a payoff that is recognisably the promised thing *plus* an unexpected twist feels like a reward. Do not write "dopamine hack" in professional work; write "prediction error / information gap".

### 4.3 Goldilocks novelty **[study/consensus]**
- Infants and adults prefer intermediate complexity/novelty — neither fully predictable nor random ("Goldilocks effect" in looking-time research). Flow (Csikszentmihalyi) is the same band described from the challenge side.
- **Per-video calibration:** ~70–90% familiar schema (format, topic, face, sound world) + 10–30% novel element is a usable starting heuristic **[consensus heuristic, not a measured constant — label it as such]**. All-novel = parse cost, skip. All-familiar = habituation, skip. The novel element should be the *point* (new fact, twist, location, outcome), with everything else deliberately boring and legible.

---

## 5. Retention curves & average view duration: the maths

### 5.1 Definitions **[official/consensus]**
- **Retention curve R(t):** % of initial viewers still watching at time t. Always slopes down overall (Instagram's own guidance: "you'll always see a downward slope, but the flatter the line, the more engaged your audience is") **[official, as reported from Instagram insights guidance]**.
- **Average view duration (AVD)** = total watch time ÷ views. **Average percentage viewed (APV)** = AVD ÷ video length × 100. YouTube calculates AVD/APV from *engaged views* (viewers who stayed past the initial seconds) in current analytics **[official]** — so AVD is not "average over everyone who scrolled past"; know your denominator before comparing platforms or eras.
- **Area identity:** AVD = ∫R(t)dt over the video (with R as a fraction), i.e. AVD/length = mean height of the retention curve. APV >100% is possible only with rewatch/looping counted in watch time. A curve that starts at 60% (40% skipped in the opening) can never average above 60% no matter how flat the rest is — **the opening sets the ceiling, the middle sets how close you get to it.**
- **Skip rate** (Instagram) = views skipped within first 3s ÷ initial views **[official definition]**. **Stayed-to-watch / chose-to-view %** (YouTube Shorts) is the complementary early-choice metric; YouTube publishes no "good" value **[official]**.

### 5.2 Worked examples (arithmetic, not benchmarks)
- 30s reel, AVD 18s → APV 60%. Same AVD on a 15s cut → APV 120% only if loops/rewatches supply the extra 3s; a straight 15s video watched once cannot average 18s. **Shortening a video mechanically raises APV and completion while possibly lowering absolute watch time** — platforms that weight absolute watch time (Instagram names *average watch time* **[official]**) and those that weight % viewed will judge the same cut differently. Never optimise APV alone.
- Two 20s videos, both AVD 12s: A loses 50% in 2s then flat; B loses steadily. Same AVD, opposite fixes: A = hook/promise problem, B = pacing/payoff problem. AVD without the curve is undiagnosable.
- Sends per reach: 30 sends / 2,000 reach = 1.5 per 100 reached. Likes per reach and sends per reach are *rates*; 200 likes from 1,000 reach (20%) is a stronger signal than 500 from 50,000 (1%) **[official framing: Mosseri Jan 2025]**.
- Loop arithmetic: a 7s seamless loop watched 2.3 times average → AVD ~16s, APV ~230%. That inflates watch-time metrics without 16s of content — legitimate if the loop is genuinely rewatchable (§5.4), fragile if viewers feel tricked (satisfaction/sends will say so).

### 5.3 Reading a curve: shape → diagnosis **[consensus]**
| Shape | Likely cause | First fix |
|---|---|---|
| Cliff in 0–3s, flat after | Hook/promise/audience mismatch; first frame illegible | Re-cut opening only; do not reshoot the body |
| Healthy start, dip at a timestamp | Confusion, tangent, dead air, caption overload at that beat | Cut/tighten that beat; check chunk count there |
| Steady steep slope throughout | Payoff too distant/weak; intrinsic load too high; wrong audience | Shorten, move payoff earlier, re-chunk |
| Plateau | Beat holding everyone — your format's engine | Protect it; sequel it |
| Spike > neighbours | Rewatch (delight *or* confusion — check comments) | If delight: make it the hook of the next video. If confusion: clarify |
| End cliff before payoff | Outro/"follow for more" signalled ending early | End on the payoff; CTA after value, ≤1s, or in caption |
| Rise at very end / APV >100% | Loop working | Verify loop seam (§5.4) |

- Compare against **your own median curve for the same format/length**, minimum ~20 videos for a stable baseline; single-video curve reading is noise-chasing. Retention data lag (YouTube: 1–2 days to process **[official]**) — do not re-cut a video's strategy on hour-one numbers.
- **[guru-rejected]** Universal targets: "70% retention", "80% completion or it dies", "AVD must exceed X seconds", fixed skip-rate pass marks. No platform publishes these; length, niche, traffic source (followers vs cold), and denominator definitions move the numbers more than quality does. Directional improvement vs own baseline is the only defensible target.

### 5.4 Loop endings & rewatchability **[consensus, mechanism-grounded]**
- A loop works when the end *recontextualises* the beginning: last line completes the first line's grammar, final frame matches first frame composition/motion, or the payoff reveals the hook was a different scene than assumed. Seam requirements: match frame position/scale, motion direction and speed, audio waveform continuity (music beat/bar alignment — cut on the beat the loop restarts on), caption state (no half-word at seam), exposure/white balance.
- **Peak–end rule** (Kahneman et al. 1993 cold-pressor: 22/32 preferred the longer trial with a milder end; 2022 meta-analysis, 174 effect sizes, peak+end r ≈ 0.58 predicting retrospective evaluation, duration effect ≈ nil) **[study]**: remembered quality ≈ average of peak intensity and ending, with duration largely neglected — for short bounded episodes. Editing law: **the last 1–2 seconds disproportionately decide whether the video is remembered, liked, and sent.** End on the strongest frame/line, not on credits, thanks, or a fade. A weak end retroactively cheapens a strong middle; a strong end forgives a sagging middle.
- Rewatchability drivers, in order of evidence strength: (1) dense-but-parseable detail (second viewing reveals new chunks — background action, layered text, fast montage that rewards re-scan); (2) loop recontextualisation; (3) emotional peak worth re-feeling (music + face + timing); (4) utility reference (steps/numbers to re-check — drives saves more than rewatches); (5) ambiguity with a resolvable answer (comments argue, viewers rewatch to adjudicate). **[consensus]**
- **Anti-pattern:** withholding the payoff to force a loop ("wait for it" with nothing at the end, seam hiding a cut mid-word). First loop is curiosity; second is resentment; satisfaction and sends punish it, and the viewer learns to skip your openings (audience-level habituation to a lying cue, §1.4).

---

## 6. Captions & on-screen text: reading-speed science

### 6.1 Numbers **[study/official]**
- Silent reading, adults, English: **238 wpm non-fiction, 260 wpm fiction** (Brysbaert 2019 meta-analysis, 190 studies, 18,573 participants; most adults 175–300 wpm non-fiction); reading aloud ~183 wpm. Second-language reading ~10% slower in cited comparisons. Design for the slow quartile, not the mean: your cold audience includes non-native readers.
- Subtitle speed is measured in **characters per second (CPS)** = characters (incl. spaces/punctuation) ÷ seconds on screen. Netflix Timed Text Style Guide, English: **≤20 CPS adult, ≤17 CPS children's, ≤42 characters/line, ≤2 lines, duration 5/6s–7s per cue, ≥2-frame gap** **[official: Netflix partner guide, as published]**. Most other Latin-script languages: 17/13 CPS; Korean 12, Simplified Chinese 9, Japanese 4 — script density, not viewer ability.
- Eye-tracking (Szarkowska & Gerber-Morón 2018, *PLOS ONE*, n=74, 12/16/20 CPS): comprehension did not significantly differ across speeds; viewers coped at 20 CPS; **slow subtitles triggered more re-reading**, frustration, less enjoyment — text left up after being read steals gaze from picture. Later work up to 28 CPS: comprehension scores held in young adults but word-skipping rose and final words were often missed. **[study]**
- Conversion: at ~6 chars/word incl. space, 17 CPS ≈ 170 wpm, 20 CPS ≈ 200 wpm — i.e. caption ceilings sit *below* mean silent reading speed because gaze must split between text and image. That split is the point: captions are read in glances between fixations on faces/action.

### 6.2 Short-form caption specification **[consensus derived from §6.1]**
- **Rate:** target **12–17 CPS**, hard ceiling 20 CPS for fast dialogue beats. A 34-char line needs ≥2s at 17 CPS; a 51-char line ≥3s. If speech is faster than captions can legally run, edit the *text* (condense) — do not shrink font or stack 3 lines.
- **Chunk size:** 3–7 words per caption card for word-by-word/karaoke styles; ≤42 chars/line, ≤2 lines for sentence captions. One idea per card (chunk budget). Break lines at phrase boundaries (after punctuation, before conjunctions/prepositions), never article|noun or name splits **[official: Netflix line-break rules, generalisable]**.
- **Timing:** caption on ~100ms before the phrase onset is a workable house standard (anticipatory reading); off at phrase end, not lingering into the next shot. Minimum display ~5/6s even for "yes" — flashing 200ms cards are unreadable and read as glitch. Karaoke word-highlight must land on the spoken word; highlight lagging speech by >150ms feels broken and splits attention.
- **Placement:** centre-third vertical band for hook text (centre bias, thumb-safe); captions low-centre but above platform UI (description, buttons, progress bar — keep clear of bottom ~20% and right ~15% in 9:16 as a starting safe area **[consensus; verify per platform UI]**). Adjacent to face/action to avoid split attention (§2.2). Never over the mouth during speech; never over the payoff object.
- **Legibility:** high luminance contrast text/background (outline or scrim, not colour alone), sans-serif with open apertures, sentence case for sentences (ALL CAPS only for ≤4-word hooks — caps slow word-shape recognition **[consensus]**), no more than 2 type styles and 2 colours per video. Animated text (pop/scale per word) is a motion onset every word — powerful for 3-word hooks, exhausting for 30s of dialogue; reserve kinetic treatment for hook/payoff words.
- **Hook text ≠ captions:** hook text is a promise (3–7 words, readable in the first fixation, held ≥1.5–2s); captions are a transcript. Running both simultaneously doubles text chunks — sequence them: hook card first, captions start as hook fades, or hook *is* the first caption line.
- **Mistakes:** verbatim 25+ CPS auto-captions; captions covering faces; text at frame edges; white text on bright sky without scrim; caption style changing mid-video; spelling errors in hook text (a chunk spent on "is that a typo?" is a chunk stolen from the gap).

---

## 7. Share psychology: evidence and limits

### 7.1 What is actually supported **[study]**
- Berger & Milkman (2012, *Journal of Marketing Research* 49:192–205): all *New York Times* articles over 3 months, most-emailed list as virality proxy. Positive > negative overall, but **arousal beat valence**: high-arousal awe, anger, anxiety → more sharing; low-arousal sadness → less; surprising/interesting/practically useful also positive, controlling for prominence. Follow-up experiments manipulated emotion and changed sharing willingness — causal for the arousal mechanism in that context.
- Self-presentation/social currency: sharing signals identity; people devote 30–40% of speech to self-disclosure (Tamir & Mitchell 2012) and will forgo money to self-disclose; image motives can outweigh enjoyment in posting (Toubia & Stephen 2013, field experiment); broad-audience sharing is more image-guarded than one-to-one (Barasch & Berger 2014, six studies). **DM sends are the low-image-risk, high-intimacy channel** — "this is so you" beats "look at me" — which is consistent with sends mattering for unconnected reach **[official signal; mechanism consensus]**.
- Practical value/utility and triggers (top-of-mind cues) have supporting word-of-mouth literature, weaker and more context-bound than arousal.

### 7.2 STEPPS and its limits **[consensus/guru-rejected in strong form]**
- STEPPS (Berger, *Contagious*, 2013): Social currency, Triggers, Emotion, Public, Practical value, Stories. It is a **book framework synthesising research**, not a validated six-factor model with coefficients; no study shows ticking 6/6 boxes multiplies sharing by any stated factor. Use it as a checklist of candidate motives, never as a score.
- Limits: (1) NYT most-emailed ≠ DM sends of a 12s reel; emailing an article to colleagues is a different act from sending a meme to a friend. (2) Arousal findings are about *which* articles, within a pre-filtered quality pool — arousal does not rescue illegible/overloaded execution. (3) Anger/anxiety share well and damage trust/brand/satisfaction; a creator optimising only for sends will drift outrage-ward — decide the boundary before the metric decides it for you. (4) Low-arousal content (calm, sad, tender) shares less *on average in that dataset* yet mood/relatable reels demonstrably earn high sends in practice when identity-recognition ("this is exactly my life") supplies the motive — arousal is one route to a send, recognition is another. Do not let Berger veto a format your own sends-per-reach validates.
- **[guru-rejected]** "Shares are worth 5× likes / saves beat shares / comments are dead" as universal weights. Instagram's stated position is *slightly* more important, by audience type (§8.1). Any exact multiplier without a platform source is invented.

### 7.3 Designing for the send **[consensus]**
1. Name the recipient in the concept stage: "sent by ___ to ___ because ___" (specific person, specific reason). If the blank is "everyone", expect likes at best.
2. Give the sender a line: content that arrives with an obvious caption ("us", "you at 2am", "show this to your manager") lowers the sender's composition cost.
3. Identity-safe: the sender must look good/caring/funny for sending it, never needy or cruel (unless the friendship's register is roast — know your tribe).
4. Peak/end first (§5.4): people send the remembered peak, not the average. Put the most sendable beat where it will be remembered — near the end, or looped to the start.
5. Measure **sends per reach** (and share rate where shown), by format, vs own median. Raw sends scale with views and teach nothing.


---

## 8. Platform algorithm signals — official statements only

> Scope rule applied: only what Instagram/TikTok/YouTube themselves published. Dates given. Where the latest official explainer is older, that is stated rather than filled with guru updates. No platform publishes signal weights or pass thresholds **[official absence]**.

### 8.1 Instagram **[official]**
- No single algorithm: Feed, Stories, Explore, Reels, Search each rank separately (Mosseri, "Instagram Ranking Explained", 31 May 2023, about.instagram.com).
- Jan 2025 (Mosseri video series, reported 22 Jan 2025): **"The top three signals that matter most for ranking are watch time, likes and sends"**; watch **average watch time, likes per reach, sends per reach**; **likes slightly more important for connected** (followers), **sends slightly more important for unconnected** (non-followers) content. Note the word *slightly* — it is the entire official weighting statement. Oct 2026 refinement (guide 46): sends per reach emphasised first for new creators; Instagram focuses less on watch time than competitors. Re-verified 2027-01-02, no newer official ranking change found.
- Aug 2025: Reels insights gained **skip rate** (% skipped in first 3s, replacing view rate) and a **retention chart**; flatter retention slope = more engaged. Meta developer definition: skipped views ÷ initial views, estimated/in development. Instagram publishes **no benchmark** for skip rate or retention.
- Implications that follow legitimately: (a) cold-audience growth is a sends-per-reach game with watch time as entry ticket; (b) follower-pleasing content (likes) and stranger-converting content (sends) are different briefs — know which video is which; (c) comments/saves/reposts exist in insights but were *not* named top-three — treat "comment bait" as unproven for reach.
- **[guru-rejected]** Shadowban-by-hashtag-count, posting-time magic windows, "the algorithm pushes at 500 views then tests at 5,000" stage ladders, send = 3–5× like. None appears in official material found.

### 8.2 TikTok **[official]**
- Base explainer "How TikTok recommends videos #ForYou" (19 Jun 2020, newsroom.tiktok.com) + Transparency Center recommendation-system pages (undated, live through 2025–2026): three input groups — **user interactions** (watch/like/share/comment/follow/create), **video information** (captions, sounds, hashtags), **device/account settings** (language, country, device; weaker). Weighted by value to the user: **finishing a longer video is the named example of a strong signal** vs same-country as weak. **Follower count and past hits are not direct factors** (2020 statement; not repeated/contradicted in newer pages found).
- Transparency Center pipeline: candidate selection → **predict** probabilities (like, share, comment, favourite, finish, skip, time spent, follow, profile interaction, sound tap…) → rank by combined score → similarity/diversity check (e.g. not two in a row same creator/sound; limits on repetitive themes) → recommendation rules/eligibility. Creator guidance (2020 tips): watch time factors into recommendation; capture attention early and maintain it; **no single metric is necessarily more important than another**; For You historically pulled mainly from last ~90 days (2020 figure, not restated recently — treat as stale).
- Implications: (a) completion of *longer* videos is explicitly valued — length is not penalised per se, unfinished length is; (b) diversity rules mean your own previous video can suppress a near-identical next one in a viewer's feed — vary sound/format between consecutive posts; (c) metadata (caption/sound/hashtags) is a real input group here, unlike pure-behaviour accounts of ranking.
- **[guru-rejected]** "70% completion threshold", point systems (like=1, share=5…), fixed test-pool sizes. TikTok publishes none of these; guides claiming them cite each other.

### 8.3 YouTube / Shorts **[official]**
- Recommendations predict satisfaction, not just clicks/watch time: primary signals named in Help include watch/search history, subscriptions, likes, dislikes, "not interested", and **satisfaction surveys** ("understand satisfaction, not just watch time"); system learns from "over 80 billion signals" (Help, "How YouTube recommendations work").
- Shorts search & discovery (Help): ranked on **performance + personalisation**; system looks at whether viewers **choose to watch vs ignore/"not interested"**, then **% who chose to view, average view duration, average % viewed**, then enjoyment via **likes and post-watch survey results**. No format is favoured; topic interest, competition, seasonality also drive audience size. Shorts personalisation uses enjoyed Shorts/channels, topics, trending audio engaged with.
- View counting changed **31 Mar 2025**: a Shorts view counts when it starts/replays, no minimum watch time; the stricter metric survives as **engaged views** in Analytics. Pre/post Mar-2025 view counts are not comparable; loops count as views. Optimise engaged views + AVD/APV + stayed-to-watch, not raw views.
- Implications: (a) promise–payoff honesty is a ranking input via satisfaction, not just ethics; (b) Shorts success is a swipe-test (chose to view) *then* a hold-test (AVD/APV) *then* an enjoyment test — diagnose which stage failed before re-editing; (c) topic demand/competition are named external factors — a perfect video on a dead topic underperforms a good video on a live one, and that is not an editing failure.
- **[guru-rejected]** Exact CTR/retention pass marks for Shorts, "the algorithm hates vertical/long/short", subscriber-count requirements for Shorts reach. None is official; Help states the opposite on format favouritism.

### 8.4 Cross-platform synthesis **[consensus from §8.1–8.3]**
- All three predict per-viewer behaviour; none grades your video in the abstract. "The algorithm" = other viewers' predicted behaviour, personalised. Make it for a specific viewer and the prediction has something to learn from.
- Convergent signals: watch/hold, finish/skip choice, like, send/share, satisfaction proxies. Divergent: Instagram foregrounds sends for strangers; TikTok explicitly weights completion and uses metadata; YouTube explicitly adds satisfaction surveys and topic demand.
- Eligibility precedes ranking everywhere: recommendation-guideline violations, unoriginal/reposted content, and account-level ineligibility can zero unconnected reach regardless of retention. Check eligibility before diagnosing creative.

---

## 9. Execution protocol (steps)

**Before shooting/editing**
1. One-line brief: viewer, gap, payoff, recipient-of-send. If any blank is vague, the hook will be too.
2. Chunk audit: list new chunks in order; >4 simultaneous or >1 new chunk/2s in explanation → cut/sequence now, on paper.
3. Familiar/novel split: name the familiar scaffold and the single novel element (§4.3).

**Edit**
4. Frame 1 frozen test: legible in 2 fixations? Face/anomaly/promise present? Works as thumbnail?
5. 0–3s: motion + speech/action in progress; gap stated by 3s; hook text 3–7 words or none.
6. Captions: 12–17 CPS, ≤42 chars/line, phrase breaks, safe placement, highlight on onset.
7. Change cadence set by meaning (§3.3); every cut either adds a chunk, removes load, or lands a beat — delete decorative cuts.
8. Peak placed late or looped; end on strongest frame/line; CTA ≤1s after payoff or in caption only.
9. Loop seam check (if looping): composition, motion, audio beat, caption state, exposure.
10. Muted pass + sound-only pass: story must survive each alone at chunk level.

**After posting**
11. Log at fixed ages (e.g. 24h/7d): skip rate or stayed-to-watch, AVD, APV, likes/reach, sends/reach, curve shape code (§5.3). Compare to own format median (n≥20), never to guru targets.
12. One variable per sequel: hook, length, payoff position, or send-design — not all four. Prediction logged *before* posting (shadow-mode discipline), verdict after.

## 10. Mistakes catalogue
- Citing 8s/goldfish, dopamine hacks, Zeigarnik, or STEPPS scores as science.
- Hook as logo/fade/establishing shot; speech starting after 1s of silence.
- Five chunks in the first 2s; caption + hook + voice saying three different things.
- Arbitrary pattern interrupts on a metronome; identical punch-ins habituating by repetition five.
- Optimising APV by amputating content; comparing AVD across lengths/platforms/denominators.
- Reading one video's curve as truth; re-cutting strategy on hour-one data.
- Endings that trail off (thanks/credits/fade) — peak–end says the end *is* the memory.
- Designing for likes when the goal is unconnected reach (sends), or for sends with content the sender would be embarrassed to send.
- Treating official "slightly more important" as a multiplier; treating absence of a published threshold as a secret threshold.
- Copying a trend's surface without its chunk scaffold — the audience's familiarity was the mechanism.

## 11. Advanced notes
- **Attentional set & contingent capture:** viewers hunting a category (recipes, cricket, office humour) capture matching cues faster. Consistent niche signalling (first-frame iconography, recurring set/wardrobe/sound) builds an attentional set in your audience — recognisability in 200ms is a retention feature, not vanity branding. The cost is format lock-in; evolve one element at a time (§4.1).
- **Prediction-error budgeting across a series:** alternate high-gap episodes (twist/reveal) with high-fluency episodes (ritual/comfort). All-twist habituates twist; all-ritual satiates. Mere-exposure inverted-U is the series-level curve to surf.
- **Satisfaction vs watch time divergence:** outrage/curiosity-bait can raise watch time while lowering satisfaction/sends quality. Track a satisfaction proxy (likes/reach among non-followers, positive comment ratio, follower conversion per reach) alongside watch time; divergence is an early warning, especially on YouTube where surveys are explicit.
- **Cold vs warm curve separation:** the same video has two retention curves (followers, cold). Where analytics allow, diagnose cold separately — warm viewers forgive slow hooks that kill cold reach, and averaging hides the murder weapon.
- **Sound as chunk anchor:** a recurring audio motif (sting, phrase, beat drop position) becomes one chunk that predicts payoff timing; viewers learn *when* to attend. Moving the drop earlier/later by a beat is then a usable prediction error. Conversely, trending audio imports the audience's pre-built model of the trend — free chunking, rented novelty.
- **Text-behind-subject / depth typography:** works when text is the anomaly chunk and subject occlusion proves depth; fails when text competes with face (§1.2) or reading speed (§6) — place-name text must be readable within its hold at ≤17 CPS equivalent (a 9-letter place name is one chunk; a sentence behind a body is a split-attention error).

## 12. References (URLs as retrieved 2027-01-01)
**Studies / primary**
- Cowan (2001), magical number 4 — https://psycnet.apa.org/record/2001-01387-002
- Faces/saliency in dynamic social scenes, *J Vision* — https://jov.arvojournals.org/article.aspx?volume=14&issue=8&page=5
- Gaze cueing eye-tracking, *Heliyon* 2019 — https://pmc.ncbi.nlm.nih.gov/articles/PMC6497925/
- Dynamic face gaze allocation, *J Vision* 2012 — http://jov.arvojournals.org/view/journals/jovi/12/13/article-p3.xml
- Abrupt onsets & attention, Butler 2020 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7424137/
- Subtitle speed eye-tracking, Szarkowska & Gerber-Morón 2018 — https://pubmed.ncbi.nlm.nih.gov/29920538/
- Reading rate meta-analysis, Brysbaert 2019 — https://psycnet.apa.org/record/2019-59523-001
- Berger & Milkman 2012, full text — https://ximarketing.github.io/class/papers/viral.pdf
- Habituation/orienting, Ben-Shakhar & Gati 2003 — https://www.openu.ac.il/personal_sites/gershon-ben-shakhar/BGP2002.pdf
- Mere exposure meta-analysis summary (Bornstein 1989; Montoya 2017) — https://en.wikipedia.org/wiki/Mere_exposure_effect
**Official**
- Instagram Ranking Explained (Mosseri, 31 May 2023) — https://about.instagram.com/blog/announcements/instagram-ranking-explained
- Mosseri top-three signals, Jan 2025 (reported) — https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/
- TikTok: How TikTok recommends videos #ForYou — https://newsroom.tiktok.com/how-tiktok-recommends-videos-for-you?from_inapp_chatbot=1&lang=en
- TikTok creator tips / watch time — https://newsroom.tiktok.com/5-tips-for-tiktok-creators?lang=en&trk=article-ssr-frontend-pulse_little-text-block&utm_source=chatgpt.com
- YouTube: How recommendations work — https://support.google.com/youtube/answer/16089387?hl=en-GB
- YouTube: Search & discovery tips — Shorts — https://support.google.com/youtube/answer/11914225?amp%3Bp=search_and_discovery_tips_for_shorts&co=YOUTUBE._YTVideoType%3Dshorts
**Myth-check / synthesis**
- 8-second attention span provenance — https://uptonow.app/blog/is-the-8-second-attention-span-real.html
- Cognitive load theory synthesis — https://wiki.learningdesignalliance.org/theories/cognitive-load-theory/
- Peak–end rule synthesis (incl. 2022 meta-analysis) — https://cognitivebiases.academy/peak-end-rule

## 13. Confidence
- **Knows (sourced above):** salience vs faces/gaze cueing; ~4-chunk limit and load types; habituation/orienting, information gap, mere-exposure inverted-U; caption CPS ceilings and reading rates; retention/AVD/APV/skip-rate maths and definitions; Berger–Milkman arousal result and STEPPS limits; official Instagram/TikTok/YouTube signal statements with dates, and the absence of official weights/thresholds; goldfish-myth provenance.
- **Can execute:** chunk audits, hook specification, caption timing to CPS, curve-shape diagnosis vs own baseline, loop-seam checks, sends-per-reach logging, one-variable sequel tests.
- **Tested:** *not yet in this track* — no A/B or shadow-prediction test of these specifications was run during this research pass. Next testable predictions: (1) face-in-frame-1 + gap-by-3s cuts skip rate vs own median; (2) captions at 12–17 CPS vs >20 CPS on AVD; (3) peak-at-end vs CTA-at-end on sends/reach. Log predictions before posting; report misses plainly.
