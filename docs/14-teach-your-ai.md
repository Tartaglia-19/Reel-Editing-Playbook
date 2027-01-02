# Teach Your AI to Edit

An AI editor does not improve because you used it a lot. It improves because every reference, correction, prediction, and result is converted into **written, retrievable instruction** it must read next time. Agent skills and instruction files teach an existing model how to reason and act; they do not retrain neural weights — so if a lesson lives only in chat history, it does not exist. This guide is the training system; the creative judgement it trains is in [12 — The AI Content Director](12-ai-content-director.md), reference deconstruction and scoring in [50 — Reference Analysis, Evaluation & Consolidation](50-reference-analysis-evaluation-consolidation.md), metrics in [18 — Retention Math](18-retention-math.md) and [15 — Data & Benchmarks](15-data-benchmarks.md).

**Evidence labels:** `[official]` platform/tool documentation · `[study]` peer-reviewed or primary research · `[consensus]` professional practice · `[guru-rejected]` unsupported folklore · `[heuristic]` this playbook's threshold — test it.
**Confidence:** Knows — the loop and templates below. Can execute — run one full cycle (brief → build → correct → predict → compare → rule). Tested — only after several cycles where prediction accuracy and first-draft quality measurably improve; a tidy instruction file alone proves nothing.

---

## 1. The loop that works (preserved core)

1. **Feed references, not adjectives.** "Make it viral" teaches nothing. One reference reel watched frame by frame teaches mechanics: zoom direction, text position, timing, loop.
2. **Correct specifically.** "Bad" loops forever. "Zoom goes out, not in; no border; text centre" converges in one round.
3. **Make it judge as a watcher.** Scrolling POV, first 3 seconds, muted first. The editor's POV lies; the watcher's POV pays.
4. **Lock predictions before posting.** Views/shares range written down, compared at 24–72h. Misses reported plainly. This is how taste calibrates.
5. **Save lessons as rules.** Every correction becomes a written rule the AI reads next time (see AGENTS.md). Memory compounds; chat scrolls away.

Why this shape works `[study/consensus]`: it mirrors deliberate/purposeful practice — a specific target just beyond current ability, full attention, immediate informative feedback, repetition with refinement (Ericsson, Krampe & Tesch-Römer, 1993). Honest limit: meta-analyses (Macnamara, Hambrick & Oswald, 2014) find practice explains less variance outside well-structured domains, and short-form video is a noisy, shifting domain — so expect calibration, not mastery-by-hours, and never quote "10,000 hours" as a promise `[guru-rejected as a guarantee]`. Retrieval and spacing beat re-reading `[study — learning science, see 50 §10]`: make the agent *recall and apply* a rule on a new format, not just re-read it.

## 2. What to give your AI (preserved, expanded)

- Your winning posts with numbers (views, shares, share rate) — **with denominators and dates**: reach, sends/reach, saves/reach, AVD/APV, follower vs non-follower split. Raw views alone teach it to chase distribution luck (see [18 §1](18-retention-math.md)).
- References you want to match, with what exactly you like (§4 template).
- Constraints: time per day, phone-only, free tools only, no AI footage — plus aspect, length band, language, caption style, safe areas ([05](05-captions.md), [46 §2.4](46-social-formats-typography-marketing.md)).
- Exact approval: show the change, then apply. Outward-facing changes (posting, bio, captions on live posts, messaging people) need explicit approval of the exact artefact, every time `[consensus — blast-radius control]`.
- **Negative examples:** two or three failures with the reason each failed. An agent trained only on winners cannot recognise the boundary.
- **Your non-negotiables:** privacy (no personal data/photos in public artefacts), rights/AI-labelling ([20](20-copyright-ethics-accessibility.md)), budget/tool limits, topics to avoid.

## 3. What to demand back (preserved, expanded)

- Evidence before claims: checked, watched, measured — or labelled unconfirmed. "I watched the reference" must come with timestamps/mechanics, or it did not happen.
- One best option, copyable, not five guesses — with the reasoning and the runner-up's fatal flaw in one line each.
- Honest limits stated before building, not after failing: tool limits, platform limits (app-only features), and what it cannot verify.
- A watcher-POV self-review (§7 gates) attached to every draft, including the weakest second named by timestamp.
- A locked prediction (§6) before anything is posted, and a plain miss report after.
- Uncertainty labels on every number: `[official] / [study] / [consensus] / [heuristic] / unverified`. An agent that cannot source a number must say so, not round it into existence.

## 4. Template: the reference brief

Never send a bare link. A reference without a brief teaches the agent to copy the surface; a brief teaches the mechanism (full deconstruction method: [50 §1–3](50-reference-analysis-evaluation-consolidation.md)).

```text
REFERENCE BRIEF
Link/file: <url or path>   Watched: full / frame-by-frame (agent confirms with timestamps)
Copy the MECHANIC of: <e.g. zoom-out reveal at 0:03; text centre, 5 words; loop seam on the door slam>
Do NOT copy: <the joke, the person, the exact text, the audio if not licensed/trending-appropriate>
Why it works (my guess): <curiosity gap / recognition / send trigger — one line>
Adapt to my constraints: <length, phone-only, my footage, language, caption style>
Success looks like: <premise legible muted in 2s; payoff at 0:11; sends/reach ≥ my median>
```

Agent's reply must restate the mechanic in checkable terms (direction, position, timing, duration, loop point) **before** building. If it cannot restate it, it has not watched it — stop and fix that first. This single gate prevents the most common expensive failure: a confident render of the wrong mechanic.

## 5. Template: the correction format

Corrections are training data. Write them so they can be pasted into the instruction file unchanged.

```text
CORRECTION
Timestamp/element: 0:00–0:03, opening zoom
Wrong: zoom pushes IN, border visible, text bottom-left, 11 words
Right: zoom pulls OUT, no border, text centre, ≤6 words, readable muted
Rule for next time: "Trend recreations: match zoom direction and text position
  from the reference brief before styling; verify frame 1 muted."
Scope: trend recreations only / all edits / this format only
```

Rules for corrections `[consensus]`: one correction per element (bundled "fix everything" teaches nothing); observable language (direction, position, seconds, word count) over taste adjectives ("more premium"); always end with the generalised rule + scope, or the same mistake returns next session. When the agent errs twice on the same rule, the rule is badly written or buried — rewrite/shorten it (§8), do not just repeat it louder.

## 6. Template: the prediction log

Lock **before** posting; compare at 24h and 72h; never edit the locked row (append the result). Fields (maths and bands: [18 §6](18-retention-math.md)):

| Field | Example (invented, labelled) |
|---|---|
| Date / format / length | 2027-01-05 · relatable comedy · 13s |
| Hook score + weakest criterion | 82/100 ([12 §5](12-ai-content-director.md)) · send trigger |
| Predicted APV band | 65–85% (anchor: last-10 median 72%) |
| Predicted sends/reach band | 0.8–1.5% |
| Predicted views band | 2,000–6,000 (wide on purpose — distribution is noisy) |
| Weakest second + why | 0:07, repeated gag |
| Actuals (24h / 72h) | appended later, with reach denominator |
| Verdict + rule updated | "Miss low: hook legible but no recipient in mind → send-trigger check added to gates" |

Calibration rule `[heuristic]`: judge the agent (and yourself) on **band hit-rate and miss direction over ≥10 posts**, not on any single post. Consistently predicting high means the rubric is flattering; consistently low means it is missing a real strength. Sample-size honesty applies — four posts prove almost nothing ([18 §5](18-retention-math.md)).

## 7. Evaluation gates: make it judge as a watcher

Every draft passes, in order, before a human is asked to approve `[consensus]`:

1. **Muted stranger gate:** frame 1 + first 2s, sound off — premise, feeling, and focal point legible? Text readable at phone size, inside safe areas?
2. **Audio-only gate:** story/ joke survives without picture, or is deliberately visual-only (state which).
3. **Loop gate:** three consecutive loops; seam invisible in action, audio, and text state.
4. **Promise gate:** everything the hook/caption promises is delivered on screen; no borrowed credibility.
5. **Rights/privacy gate:** footage, audio, faces, and AI-labelling checked ([20](20-copyright-ethics-accessibility.md)); no personal data in public artefacts.
6. **Score gate:** hook rubric ([12 §5](12-ai-content-director.md)) and, for larger pieces, the 100-point rubric ([50 §8](50-reference-analysis-evaluation-consolidation.md)), scored category-by-category with timestamps — never a bare total.

**Judge-bias controls `[study]`:** LLM judges show position bias (verdict flips when order swaps), verbosity bias (padding rewarded), and self-preference risk (Zheng et al., 2023, *NeurIPS*: a strong judge agreed with humans ~85% on decisive pairwise votes, yet gave consistent verdicts only ~65% of the time when answer order was swapped). Therefore: never let the generating agent be the sole grader of its own edit; swap order in pairwise comparisons and count only consistent wins; prefer single-artefact rubric scoring with anchored criteria; keep a human or independent rater for ship decisions. An agent grading itself "9/10, viral potential high" is `[guru-rejected]` as evidence.

## 8. The instruction file (AGENTS.md) structure

`AGENTS.md` is an open Markdown format for agent instructions, read by many coding/agent tools; there is no required schema `[official — agents.md]`. Analysis of thousands of repositories (GitHub, 2025) found effective files cover commands, testing, structure, style, workflow, and boundaries; practitioner guidance converges on **short, specific, current** — roughly ≤150–200 lines for the root file, detail pushed into linked docs `[consensus]`. Adapted for an editing agent:

```markdown
# AGENTS.md — <account/project> editing rules
## Identity & goal        (one paragraph: audience, promise, what success means)
## Hard constraints       (time/day, tools, budget, no-AI-footage, privacy, approval rule)
## Commands / pipeline    (exact render, caption, QA commands with flags — runnable, not named)
## Style rules            (caption spec, fonts, safe areas, sound rules — link deep guides)
## Format playbooks       (one short block per proven format: hook, structure, length, send trigger)
## Learned rules          (dated, scoped, falsifiable — from §5 corrections; prune failures)
## Boundaries             (ALWAYS / ASK FIRST / NEVER — posting, messaging, spending, deleting)
## Prediction & review    (log location, 24–72h compare ritual, weekly rule prune)
## Known limits           (app-only features, unverifiable claims, tools that cannot do X)
```

Maintenance rules `[consensus]`: every line must pass "would the agent get something wrong without this?"; examples beat adjectives; delete stale rules (a wrong rule obeyed confidently is worse than no rule); date platform facts (features/thresholds change — e.g. trial-reel eligibility, [12 §8](12-ai-content-director.md)); keep the root file a router to deep guides, not a warehouse. Test the file: start a fresh session, give one brief, and check whether first-draft errors are the ones the file was written to prevent.

## 9. Worked example: one full cycle (generic, invented)

**Brief:** reference brief (§4) for a zoom-out reveal trend; mechanic = pull-out from a detail to full scene at 0:03, centre text ≤6 words, loop on the reveal. **Draft 1:** agent zooms in, text bottom-left — correction issued in §5 format; rule saved. **Draft 2:** mechanic correct; watcher gate fails muted legibility (9 words, low contrast) — fixed to 5 words, hook score 78. **Prediction locked:** APV 60–80%, sends/reach 0.5–1.2%, weakest second 0:08. **Result (invented):** APV 71% (hit), sends/reach 0.3% (miss low) — diagnosis: recognisable but no specific recipient; rule added: "Relatable formats must name the recipient role in caption or final line." Next post tests that single change. That is the whole method: each cycle costs one post and buys one durable rule.

## 10. Common mistakes

- **Adjective briefs** ("make it cinematic/viral") — uncheckable, so every draft is a lottery.
- **Letting it claim it watched** without timestamps/mechanics restated (§4 gate skipped).
- **Correcting in chat only** — the lesson evaporates; §5 rule never reaches the file.
- **Training on winners only** — no negative boundary, so it cannot recognise failure.
- **Self-grading** — position/verbosity/self-preference bias (§7) turns QA into applause.
- **Changing five variables** after a flop, then crediting/blaming one.
- **A bloated instruction file** — 600 lines of stale, contradictory rules; the agent obeys the nearest one. Prune weekly.
- **Approving outward actions in bulk** — exact-artefact approval is the control; "you handle posting" without gates is how wrong captions/bios go live.
- **Expecting weight-level learning** — the model does not remember you; the file does. No file, no compounding.

## 11. Advanced techniques

- **Shadow mode:** for a new format, the agent predicts and drafts but nothing posts until its locked predictions on *existing* posts calibrate (hit-rate over ≥10). Learn without experimenting on the live account.
- **Blind A/B of hooks:** two openings, filenames hidden, order swapped, scored by rubric + a human watcher; winner's *mechanic* becomes a rule, loser becomes a negative example.
- **Rule regression test:** after editing the instruction file, re-run three old briefs; if a previously-fixed error returns, the edit broke a rule — revert that hunk.
- **Format scorecard:** per-format medians (sends/reach, APV, follows/1k) from [18 §7](18-retention-math.md) decide what the agent is asked to make more of — exploit proven formats, explore one new format at a time.
- **Teach-back:** weekly, the agent writes a one-page summary of current rules from memory of the file; gaps between summary and file reveal buried/contradictory rules `[study — retrieval practice]`.
- **Escalating autonomy, earned:** draft-only → draft + caption → scheduled draft for approval → (rarely) posting within pre-approved exact templates. Each step requires prediction calibration at the previous step; autonomy is revoked by a miss pattern, not by one flop.

## 12. Scored assignment (training drill)

Run one complete cycle on a generic format. (1) Reference brief with mechanic restated by the agent before building — 20 pts. (2) One §5-format correction converted into a scoped, dated rule in the instruction file — 20. (3) Draft passes all six §7 gates with timestamps, weakest second named — 20. (4) Prediction locked pre-post with bands anchored to a median — 20. (5) 24–72h comparison appended, verdict plain, exactly one rule added/pruned — 20. Pass ≥70, no zero criterion. Repeat in a second format; claim "tested" only when first-draft gate pass-rate and prediction hit-rate improve across cycles.

## References

- Ericsson, K.A., Krampe, R.T. & Tesch-Römer, C. (1993). The role of deliberate practice in the acquisition of expert performance. *Psychological Review* 100(3), 363–406 `[study]`.
- Macnamara, B.N., Hambrick, D.Z. & Oswald, F.L. (2014). Deliberate practice and performance in music, games, sports, education, and professions: A meta-analysis. *Psychological Science* 25(8) `[study — limits of practice claims]`.
- Zheng, L. et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *NeurIPS 2023* — position/verbosity/self-preference biases; order-swap mitigation `[study]`.
- AGENTS.md open format (agents.md) `[official]`; GitHub analysis of 2,500+ AGENTS.md files (2025) — six core areas `[consensus]`; Anthropic, effective context engineering for AI agents (2025) — smallest high-signal context `[consensus]`.
- Instagram trial reels / ranking signals and TikTok/YouTube diagnostics — see [12 §2, §8](12-ai-content-director.md) `[official]`.
- Internal cross-links: [05](05-captions.md) · [12](12-ai-content-director.md) · [15](15-data-benchmarks.md) · [18](18-retention-math.md) · [20](20-copyright-ethics-accessibility.md) · [46](46-social-formats-typography-marketing.md) · [50](50-reference-analysis-evaluation-consolidation.md).
