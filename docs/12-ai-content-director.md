# The AI Content Director

An editor cuts footage. A director understands **why humans stop scrolling** — then edits for attention, psychology, storytelling, and retention. This guide is the decision layer above the craft guides: it does not re-teach captions, narrative, or metrics, it tells an agent (or a human using one) **what to decide, in what order, with what evidence, and when to stop**. Deep science lives in [44 — Attention & Retention Science](44-attention-retention-science.md) and [13 — How the Human Brain Watches](13-human-brain.md); story structure in [43 — Narrative Structure](43-narrative-structure.md); formats/typography/marketing in [46 — Social Formats, Typography, Marketing & Algorithm](46-social-formats-typography-marketing.md); the maths in [18 — Retention Math](18-retention-math.md) and [15 — Data & Benchmarks](15-data-benchmarks.md); evaluation in [50 — Reference Analysis, Evaluation & Consolidation](50-reference-analysis-evaluation-consolidation.md).

**Evidence labels:** `[official]` platform's own statement · `[study]` peer-reviewed or primary research · `[consensus]` professional practice consistent with evidence · `[guru-rejected]` widely repeated, unsupported or contradicted · `[heuristic]` this playbook's proposed threshold — test it, do not quote it as fact.
**Confidence:** Knows — the frameworks below. Can execute — score a hook, diagnose a curve, run the gates on a real edit. Tested — only after predictions are locked before posting and compared with real retention/share data across several posts (see §9). Reading this guide is not tested skill.

---

## 1. The four layers (preserved model)

1. **Human behaviour knowledge** — attention, prediction, memory, emotion, cognitive load.
2. **Creative decision-making** — hook selection, curiosity gaps, emotional storytelling, pacing.
3. **Video editing** — FFmpeg, word-level captions, sound design, transitions, B-roll, zooms.
4. **Quality & retention analysis** — hook scoring, pacing review, weak-section detection, real audience retention data feeding the next edit.

Most failed AI edits are layer-3 work with no layer-1/2 decision and no layer-4 check: technically rendered, strategically random. The director's job is to force the order **decide → build → measure → revise the decision rules**, and to refuse to let a render substitute for a decision. Agent skills teach an existing model how to reason and act; they do not retrain neural weights — so every "lesson" must exist as written, retrievable instruction, not as hoped-for memory (see [14 — Teach Your AI to Edit](14-teach-your-ai.md)).

**Terminology.** *Hook* = the opening unit that earns the next few seconds. *Open loop* = a question/promise deliberately left unresolved. *Pattern interrupt* = a salient change (cut, zoom, sound, text) that re-orients attention — a tool, not magic (§7). *Retention curve* = % of viewers still watching at each moment. *Average view duration (AVD)* and *average percentage viewed (APV)* are defined and worked in [18](18-retention-math.md); never quote them without the denominator (views vs reach vs impressions).

## 2. What the platforms actually reward `[official]`

Direct the edit at measured behaviour, not at folklore about "the algorithm":

- **Instagram:** head of Instagram Adam Mosseri (Jan 2025) named three top ranking signals — **watch time, likes, and sends** — advising creators to watch *average watch time, likes per reach, sends per reach*; likes count slightly more for connected (follower) reach, sends slightly more for unconnected (non-follower) reach `[official]`. Note "slightly": no official multiplier exists, so any claim like "a send is worth 5× a like" is `[guru-rejected]` until sourced. Oct 2026 refinement (guide 46): sends per reach emphasised first for new creators; Instagram focuses less on watch time than competitors. Re-verified 2027-01-02, no newer official ranking change found.
- **TikTok:** its recommendation-system documentation describes candidate selection, then prediction of actions (finish, skip, like, share, comment, favourite, follow, watch time), combined into a score, with diversity checks; finishing a longer video was given (2020) as an example of a strong signal vs weak ones like device type `[official]`. Exact weights are not published — point-value tables circulating online are `[guru-rejected]`.
- **YouTube:** the audience-retention report and its "key moments" (intro, top moments, spikes, dips) are the official diagnostic surface `[official]`; for longer videos YouTube has stated absolute watch time matters more, for short videos relative watch time matters more — so a 12-second loop and a 3-minute explainer are not optimised the same way.

**Director's translation `[consensus]`:** every edit decision should name which behaviour it buys — *stay* (watch time/completion), *send* (a specific person comes to mind), *like/save* (approval or future utility), or *follow* (identity/series promise). A decision that buys none of these is decoration; decoration is allowed only when it does not cost the first three.

## 3. The decision framework: five questions before any cut

Answer in writing, one line each, before building. If an answer is "everyone / viral / engaging", the brief is not ready.

| # | Question | Weak answer | Director-grade answer (generic example) |
|---|---|---|---|
| 1 | Who stops, and why them? | "Gen Z" | "First-job office workers who commute; the first frame shows a packed train door they recognise" |
| 2 | What is the one feeling? | "Funny and emotional" | "Recognition laugh: 'this is exactly my Monday'" |
| 3 | What is promised, by when? | "Watch till the end" | "The last line reverses the first; payoff at 0:11 of 0:13" |
| 4 | Why would someone send it? | "It's relatable" | "They send it to the one friend who is always late; the caption names that role, not a person" |
| 5 | What proves it worked? | "Views" | "Sends/reach and APV vs the account's last-10 median; prediction locked in §9 log" |

**Format choice** then follows from the answers, using the format map in [46 §1](46-social-formats-typography-marketing.md) (POV, relatable comedy, mood/calm, explainer, transformation, day-in-life, ASMR, review) and its selection test. **Length choice `[consensus]`:** length is set by the payoff, not by a target duration — cut every second that does not raise curiosity, emotion, information, or rhythm; a tight 9 seconds that loops beats a padded 30 that leaks. Claims of a single optimal length (e.g. "exactly 7 seconds") without platform, format, and denominator are `[guru-rejected]`; check any such number against [15](15-data-benchmarks.md) methodology before repeating it.

## 4. Hook psychology: the 10 trigger families, operationalised

Preserved list: **curiosity gap · emotional trigger · storytelling · pattern interrupt · relatability · conflict/tension · surprise · social proof · identity call-out · open loop.** A hook normally stacks 2–3 families; stacking all ten produces noise (cognitive load, §6).

- **Curiosity gap `[study]`:** Loewenstein (1994) framed curiosity as a felt information gap; Kang et al. (2009, *Psychological Science*) found curiosity is an inverted-U in confidence — people are most curious when they half-know (≈50% confidence), least when clueless or certain — and would spend tokens/waiting time for answers when curious. Edit rule: give enough context to form a guess, withhold the answer. "You won't believe this" gives no edges to the gap; "I stopped doing the one thing every beginner does" lets the viewer guess.
- **Emotional trigger / share arousal `[study]`:** Berger & Milkman (2012, *Journal of Marketing Research*, ~7,000 newspaper articles) found high-arousal emotions (awe, anger, anxiety) were shared more, low-arousal sadness less, controlling for surprise, interest, and practical value. Transfer to short video is `[consensus]`, not proven identical — and calm/mood formats can still earn sends through identity/recognition rather than arousal (see [46 §1.4](46-social-formats-typography-marketing.md)). Do not manufacture outrage to chase this effect; it corrodes trust and recommendation eligibility.
- **Relatability / identity call-out `[consensus]`:** specificity is the mechanism — a named situation, role, or object ("the friend who…", "day 1 of…") outperforms a demographic label, because the viewer pattern-matches a memory or a person to send it to.
- **Conflict/tension & open loop:** state the tension early, resolve late; never close every question at once (preserved rule). Each answered micro-question should open or sharpen the next.
- **Surprise / pattern interrupt:** prediction error re-orients attention `[study — orienting response, see 44 §4]`; it must be *relevant* surprise (the payoff is unexpected), not random loudness.
- **Social proof:** numbers, queues, reactions — only if true and checkable; fabricated proof is both an ethics and a policy risk (see [20 — Copyright, Ethics & Accessibility](20-copyright-ethics-accessibility.md)).

## 5. Hook-scoring rubric (weighted, 100 points) `[heuristic]`

Score the **first 2 seconds as a muted stranger** (sound-off, mid-scroll), then again sound-on. Weights reflect §2: staying and sending outrank prettiness. Calibrate weights against your own locked predictions (§9); until then treat totals as a sorting tool, not a forecast.

| Criterion | Weight | 0 looks like | Full marks look like |
|---|---:|---|---|
| Instant legibility (who/what/feeling in ≤2s, muted) | 20 | Needs context or audio to parse | Premise readable from frame 1 + ≤7 on-screen words |
| Curiosity gap with edges (viewer can guess) | 15 | No question, or empty tease | A specific unanswered question with a plausible guess |
| Identity/recognition ("that's me / that's them") | 15 | Generic scene | A named situation/role/object the target recognises |
| Send trigger (a specific recipient comes to mind) | 15 | "Share if you agree" | Viewer can picture the one person/role they'd send it to |
| Motion/face/contrast salience | 10 | Static, low-contrast, no focal point | Face, movement, or strong contrast in frame 1 `[study — 44 §1]` |
| Promise credibility (payoff visibly coming) | 10 | Clickbait with no delivery path | Early glimpse/proof the payoff exists |
| Emotional clarity (one feeling, high or calm) | 10 | Mixed/flat tone | One legible feeling in 2s |
| Craft floor (readable text, safe areas, no artefacts) | 5 | Text clipped/unreadable | Passes caption/safe-area checks ([05](05-captions.md), [46 §2.4](46-social-formats-typography-marketing.md)) |

**Gates `[heuristic]`:** ≥75 ship after §8 checks · 60–74 fix the lowest-scoring criterion only, rescore · <60 rebuild the hook, do not polish the body. **Anti-gaming rule:** a hook that scores high by promising what the video does not deliver fails the promise-credibility criterion to zero and the whole hook with it — retention bought by deception is repaid as early exits on the *next* post and distrust of the account. Score two hooks blind where possible (filenames hidden, order swapped) because single-rater and LLM-judge scores carry position/self-preference bias `[study — Zheng et al. 2023, see 14 §6]`.

**Worked example (invented, labelled):** a generic 13s office-commute comedy. Hook A: slow pan of an office, text "office life is hard" → legibility 8/20, gap 2/15, identity 6/15, send 3/15, salience 3/10, promise 4/10, emotion 4/10, craft 5/5 = **35 — rebuild**. Hook B: face at a closing train door, text "POV: the train leaves without you again", door chime, cut to running → 17+11+14+13+9+8+9+5 = **86 — ship**. The numbers are illustrative arithmetic, not measured results.

## 6. Retention mechanics (preserved, with evidence status)

- **Hook (0–2s):** curiosity gap + pattern interrupt. Face, motion, contrast, or a claim the viewer must verify. `[consensus built on 44 §3 — no study proves a universal 2.0s boundary]`
- **Open loops:** tease the payoff early, deliver late. Never close every question at once.
- **Pattern interrupts every 2–3s:** zoom punch, SFX hit, text pop, scene change, camera move. `[heuristic cadence]` — the mechanism (re-orienting after habituation) is `[study]`; the exact interval is format-dependent. Calm/mood edits may hold far longer when stillness *is* the content; interrupting them on a timer destroys the product.
- **Kill boring sections:** detect pauses and dead air; trim aggressively. Test: if removing a second changes nothing the viewer knows or feels, remove it.
- **Word-level captions:** animated, karaoke-style; they hold muted viewers. Timing/typography numbers live in [05 — Captions](05-captions.md); reading-speed limits in [44 §6](44-attention-retention-science.md). Captions that outrun reading speed convert a retention aid into cognitive load.
- **Sound design:** whoosh on transitions, ding on reveals, riser before payoff, silence before the punch. Silence is an interrupt too; constant SFX habituates into wallpaper.
- **Cognitive load `[study]`:** working memory holds roughly 4 chunks (Cowan's synthesis; see [44 §2](44-attention-retention-science.md)). One idea, one focal point, one text block at a time. If the viewer must read, listen, and decode a busy frame simultaneously, something is being dropped — usually the video.
- **Analyse yourself:** grade the hook (§5), estimate an attention heatmap, fix weak sections before publishing. Estimates are not measured attention — real retention data is. Label every pre-post score a prediction.

## 7. Myths the director must reject

- **"Humans have an 8-second attention span, less than a goldfish" `[guru-rejected]`:** the figures trace to one slide in a 2015 Microsoft Canada marketing report citing a statistics website; BBC *More or Less* (2017) and subsequent checks found no underlying study, and attention researchers note attention is task-dependent, so a single average in seconds is meaningless. There is **no universal eight-second human attention span**. Attention depends on task, interest, cognitive load, context, and individual differences. Do not build on neuroscience myths. (What *has* been measured is narrower, e.g. screen-switching intervals in workplace logging — a behaviour, not a biological cap.)
- **"Pattern interrupt every 2 seconds or death" `[guru-rejected as a law]`:** see §6; cadence serves the format.
- **"The algorithm boosts watch time by X / a send = 5 likes" `[guru-rejected]`:** platforms publish signals, not weights (§2).
- **"Post at exactly HH:MM / use exactly N hashtags" `[guru-rejected without account data]`:** timing and tag effects are account- and audience-specific; test on your own log ([18](18-retention-math.md)), keep tags few and niche-specific ([29](29-hashtags-and-caption-seo.md)).
- **"Dopamine = pleasure, so add dopamine hits" `[guru-rejected simplification]`:** anticipation/reward-prediction is the defensible framing ([13](13-human-brain.md)); do not dress editing tricks in fake neuroscience.

## 8. Retention-curve diagnosis table

Read shape, not one number; compare against your own typical curve (YouTube shows typical retention from recent similar-length videos `[official]`; apply the same self-benchmark logic elsewhere). Full maths and sample-size honesty in [18](18-retention-math.md); do not diagnose from a handful of views.

| Shape | Likely cause `[consensus]` | Director's fix (next edit, one variable) |
|---|---|---|
| Steep drop in first 2–3s | Hook illegible muted, or promise mismatch with caption/thumbnail | Rebuild frame 1 + first line; score with §5 before reshooting body |
| Healthy start, cliff at one timestamp | Dead section, repeated information, payoff already given | Cut/move that section; check the 3s *before* the cliff — viewers decide before they leave |
| Steady steep slope throughout | No open loop; each second answers without re-opening | Add mid-video question/escalation; shorten total length |
| Flat and high, weak sends | Satisfying but not identity/send-triggering | Keep structure; add a named role/situation or a sendable final line |
| Spike (rewatch) at a moment | Highlight — or confusion needing a replay | If highlight: make it earlier/clearer, consider a sequel; if confusion: clarify captions/visuals |
| Dip then recovery | Skippable segment (intro, logo, recap) | Delete the segment; start at the recovery point |
| End drop-off before payoff | Payoff telegraphed too late or ending signals "over" (fade, thanks, CTA first) | Move payoff earlier; end on the payoff/loop point, CTA after value |
| Loop seam visible (jump at restart) | Last/first frames mismatch in action, audio, or text | Match action and audio across the seam; test 3 consecutive loops muted |

**Trial/testing surfaces `[official]`:** Instagram trial reels (announced Dec 2024) show a reel to non-followers first, off-profile, with insights typically within 24h and auto-share judged on early performance; eligibility requires a public, recommendation-eligible account (professional ≥200 followers / personal ≥1,000 at time of writing — recheck in-app, features change). Use trials to test a *new format/hook*, not to re-post identical content (Instagram warns duplicate content may get limited reach). A trial result is one noisy sample, not an A/B test — see [18 §5](18-retention-math.md) before declaring a winner.

## 9. The director's loop: predict, publish, compare, update rules

1. **Before posting, lock a prediction:** hook score (§5), expected AVD/APV band, sends/reach band, weakest second, and *why*. Bands, not point guesses; use your last-10 median as the anchor ([15](15-data-benchmarks.md), [18 §6](18-retention-math.md)).
2. **After 24–72h, compare plainly.** Hit, miss high, miss low — and which criterion misled you. Misses reported plainly; never rewrite the prediction after seeing results.
3. **Convert the lesson into a rule** in the instruction file ([14](14-teach-your-ai.md)): dated, scoped ("for relatable comedy under 15s…"), and falsifiable. Delete or demote rules that keep failing.
4. **Change one major variable per iteration** when diagnosing; changing hook, length, audio, and caption at once teaches nothing `[consensus — experimental design]`.

**Pre-publish gates `[consensus/heuristic]`:** (a) muted stranger test — premise legible in 2s; (b) audio-only test — story survives without picture (or is intentionally visual-only); (c) caption/safe-area pass ([05](05-captions.md)); (d) promise delivered on screen, not just in caption; (e) rights/AI-labelling check ([20](20-copyright-ethics-accessibility.md)); (f) exact-change approval from the account owner for anything outward-facing. Fail a gate → fix or explicitly accept the risk in the log; do not silently ship.

## 10. Common mistakes

- **Optimising the body, shipping a weak hook.** Distribution is decided early; a brilliant second half nobody reaches has zero value.
- **Confusing views with quality.** Views mix distribution luck, topic demand, and craft. Judge sends/reach, APV vs own median, and prediction accuracy.
- **Copying a reference's surface** (same text, same joke) instead of its mechanism (timing, gap, loop) — see deconstruction method in [50](50-reference-analysis-evaluation-consolidation.md).
- **Over-interrupting.** Cuts/SFX faster than comprehension raise load and train viewers to expect noise.
- **Burying the send trigger.** If no specific recipient comes to mind, sends/reach will say so.
- **Treating an AI heatmap/score as data.** It is a hypothesis until real retention arrives.
- **Chasing every trend.** Trend mechanics are borrowed attention; the account still needs a recognisable promise (formats in [46](46-social-formats-typography-marketing.md)).

## 11. Advanced techniques

- **Hook–payoff mirroring:** final frame/line rhymes with the first, so the loop itself becomes the payoff and rewatch is effortless.
- **Escalation ladder:** three beats of rising stakes/absurdity; cut the weakest rung rather than adding a fourth.
- **Withheld reaction:** delay the face/reaction shot by a beat; the viewer leans in to complete it (suspense vs surprise, [43 §8](43-narrative-structure.md)).
- **Information rationing:** reveal one new fact per segment, each fact re-opening the main question (curiosity inverted-U, §4).
- **Series promise:** a repeatable format with a variable slot ("Day N of…", one-rule premises) converts one video's retention into follow intent; production system in [28 — Series Production](28-series-production.md).
- **Portfolio directing:** judge a week, not a post — mix proven formats (exploit) with one deliberate experiment (explore), so learning continues without betting the account on novelty.

## 12. Projects worth studying (preserved)

OpenNolan (full research→script→voiceover→captions→render pipeline), ForwrdCut (agent editing playbook), HOOK_ANALYZER (attention heatmaps), viral-hooks-skill (100 hook formulas), storytelling-skills, video-reels-shorts-skills, Human Behavioral Neurobiology (knowledge base for AI/RAG), Human Attention Research, Brain, BBBD Dataset (EEG + eye-tracking during video). Treat these as *study material and tooling leads*, not as evidence: a hook-formula list does not validate a hook, and an EEG dataset does not license neuroscience claims in a caption. Verify current status/licence before depending on any of them `[unverified until checked]`.

## 13. Scored assignment (director drill)

Take one existing edit (yours or a public reference you may analyse, not repost). (1) Answer §3's five questions from the video alone — 20 pts. (2) Score its hook with §5, citing timestamps — 20. (3) Predict its curve shape and weakest second *before* looking at any analytics — 20. (4) Diagnose using §8 and propose exactly one change — 20. (5) State what evidence would prove your diagnosis wrong — 20. Pass ≥70 with no criterion at zero; repeat on a second format before claiming transfer. Scoring method and bias controls: [50 §8–9](50-reference-analysis-evaluation-consolidation.md).

## References

- Instagram/Mosseri ranking statements (2023 ranking explainer; Jan 2025 top-three signals: watch time, likes, sends) `[official]` — via Instagram/Meta announcements as reported Jan 2025.
- TikTok, "How TikTok recommends videos #ForYou" (2020) and Transparency Center recommendation-system description `[official]`.
- YouTube Help, audience retention / key moments (intro, top moments, spikes, dips; typical-retention comparison) `[official]`.
- Instagram trial reels announcement (10 Dec 2024) and Help Center eligibility/insights `[official]` — recheck in-app; thresholds change.
- Loewenstein, G. (1994). The psychology of curiosity. *Psychological Bulletin* 116(1), 75–98 `[study]`.
- Kang, M.J. et al. (2009). The wick in the candle of learning. *Psychological Science* 20(8), 963–973. https://www.cmu.edu/dietrich/sds/docs/loewenstein/WickCandleLearning.pdf `[study]`
- Berger, J. & Milkman, K.L. (2012). What makes online content viral? *Journal of Marketing Research* 49(2), 192–205. https://jonahberger.com/wp-content/uploads/2013/02/ViralityB.pdf `[study]`
- Microsoft Canada (2015) attention-spans report and BBC *More or Less* (2017) trace of the 8-second/goldfish claim — no underlying study found `[guru-rejected]`.
- Zheng, L. et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *NeurIPS 2023* — judge position/verbosity/self-preference biases `[study]`.
- Internal cross-links: [05](05-captions.md) · [13](13-human-brain.md) · [14](14-teach-your-ai.md) · [15](15-data-benchmarks.md) · [18](18-retention-math.md) · [20](20-copyright-ethics-accessibility.md) · [28](28-series-production.md) · [29](29-hashtags-and-caption-seo.md) · [43](43-narrative-structure.md) · [44](44-attention-retention-science.md) · [46](46-social-formats-typography-marketing.md) · [50](50-reference-analysis-evaluation-consolidation.md).
