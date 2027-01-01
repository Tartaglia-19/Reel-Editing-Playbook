# Retention Math: The Metrics Workbook

> Practical companion, not theory. Why viewers stay is in [13-human-brain.md](13-human-brain.md) and [44-attention-retention-science.md](44-attention-retention-science.md); external benchmarks are in [15-data-benchmarks.md](15-data-benchmarks.md); format choice is in [46-social-formats-typography-marketing.md](46-social-formats-typography-marketing.md). This guide turns your own numbers into decisions.
> Labels: **[official]** = a platform's own definition/statement. **[consensus/heuristic]** = practitioner rule of thumb, not a platform threshold. Unlabelled formulas are arithmetic definitions you compute yourself.
> No platform publishes a pass mark for skip rate, retention, AVD/APV or sends that applies to every account **[official absence, guides 44/46]**. Every threshold below is relative to *your own* comparable posts unless stated otherwise.

## 1. The denominator rule (read first)

Every rate is `numerator ÷ denominator`. State both, every time. "6% share rate" is meaningless until you know: shares per view, per reach (unique accounts), or per engaged view? The same reel can look strong on one denominator and weak on another.
- **Views** count plays/replays; one person can add several. **Reach** counts unique accounts that saw it. Views ≥ reach, so per-view rates run lower than per-reach rates on looped content.
- **Engaged views** (YouTube) = viewers who stayed past the initial seconds, loops excluded **[official]**. YouTube AVD/APV are calculated from engaged views only, so early leavers do not drag them down **[official]**.
- Instagram's named trio is average watch time, **likes per reach** and **sends per reach**; sends slightly more important for non-follower (unconnected) reach, likes slightly more for follower (connected) reach **[official, Mosseri Jan 2025, via guide 46]**.
- Log the denominator, the platform, and the age of the post (24h / 72h / 7d) with every number. A rate without those three is not comparable to anything.

## 2. Core formulas

| Metric | Formula | Reads as |
|---|---|---|
| Share/send rate (per view) | shares ÷ views × 100 | % of plays that produced a share |
| Sends per reach | sends ÷ reach × 100 | sends per 100 unique accounts reached |
| Save rate | saves ÷ reach × 100 (or ÷ views — pick one, stay consistent) | utility / "need it later" strength |
| Comment rate | comments ÷ reach × 100 | discussion/tagging strength; count unique commenters separately if you can |
| Like rate | likes ÷ reach × 100 | approval among those reached |
| Skip rate (Instagram) | views skipped in first 3s ÷ initial views × 100 **[official definition]** | opening verdict only; lower is better |
| Stayed-to-watch (YouTube Shorts) | % who viewed vs swiped away **[official]** | the early-choice complement of skipping |
| AVD (average view duration) | total watch time ÷ views (YouTube: engaged views **[official]**) | absolute seconds held |
| APV (average % viewed) | AVD ÷ video length × 100 | share of the video held; can exceed 100% with loops/rewatches |
| Watch-through / completion | viewers reaching the end ÷ viewers who started × 100 | % who finished once; definition varies by platform — record which one yours uses |
| Follower conversion per 1k views | new followers attributed ÷ views × 1,000 | follows bought per thousand plays |
| Views-per-follower (VPF) | views ÷ follower count at posting | breakout multiple; discounts big-account size when studying others |

Notes that prevent self-deception:
- AVD and APV answer different questions. A 12s reel with AVD 9s (APV 75%) holds a larger *share* than a 30s reel with AVD 18s (APV 60%), but the 30s reel delivered twice the watch seconds. Report both; never optimise APV alone by amputating content **[consensus/heuristic]**.
- Watch-through punishes length mechanically: finishing 12s is easier than finishing 45s. Compare completion only within a length band (e.g. ±30% duration) **[consensus/heuristic]**.
- Follower conversion is attribution-fragile: platforms credit follows to a post imperfectly, and profile visits from elsewhere leak in. Use it to compare formats on your account, not as an exact causal claim **[consensus/heuristic]**.
- Borrowed/trend clips can win views while converting poorly; a recognisable face/series usually converts better per 1k views. That is a hypothesis to test on your scorecard (§7), not a law **[consensus/heuristic]**.

## 3. Worked examples (generic numbers, arithmetic only)

**Example A — rate beats raw count.** Reel X: 4,000 views, 240 shares → share rate 6.0%. Reel Y: 40,000 views, 480 shares → 1.2%. Y has double the shares and one-fifth the share rate. If the goal is unconnected reach, X's format is the one to sequel; Y may just have been shown to more people. (This is the stub's original example, kept as arithmetic, not as a benchmark.)
**Example B — sends per reach.** 30 sends ÷ 2,000 reach = 1.5 sends per 100 reached. The same 30 sends on 20,000 reach = 0.15 per 100 — a tenfold weaker signal hiding behind an identical raw count.
**Example C — conversion.** 25 new followers from 50,000 views = 0.5 per 1k views. 40 followers from 20,000 views = 2.0 per 1k. The smaller reel converted four times better; if growth is the goal, sequel the second format even though the first "won".
**Example D — VPF when studying others.** A 500K-view reel from a 2,000-follower account = 250× VPF (a format breakout worth copying). A 500K-view reel from a 2M-follower account = 0.25× VPF (audience size, not format evidence). Rank study candidates by VPF alongside raw views **[consensus/heuristic]**.
**Example E — AVD/APV pair.** Two 20s reels, both AVD 12s (APV 60%). One lost half its viewers in 2s then held flat; the other bled steadily. Identical averages, opposite fixes — which is why §4 exists.

## 4. Reading a retention curve: shape → diagnosis → fix

The curve R(t) is the % of initial viewers still watching at time t. It always slopes down; flatter = more engaged **[official guidance, via guide 44]**. Compare against your own median curve for the same format/length, not against a screenshot from another account. Full science: guide 44 §5.

| Shape | Likely diagnosis | First fix to test |
|---|---|---|
| Cliff in 0–3s, flat after | First frame illegible, promise unclear, or wrong audience matched | Re-cut the opening only; keep the body |
| Healthy start, sharp dip at one timestamp | Confusion, tangent, dead air, or text overload at that beat | Cut/tighten that beat; check chunk count there (guide 13) |
| Steady steep slope throughout | Payoff too distant or weak; intrinsic load too high | Shorten, move payoff earlier, remove one idea |
| Long plateau | That beat is the format's engine | Protect it; build the sequel around it |
| Spike above neighbours | Rewatch — delight *or* confusion | Check comments: delight → make it next hook; confusion → clarify |
| Cliff just before the payoff | Outro/CTA signalled "over" too early | End on the payoff; CTA ≤1s after value or in caption |
| APV >100% / rise at the end | Loop is working | Verify the loop seam (guide 44 §5.4); watch sends for resentment |
| Low skip rate, steep mid drop | Opening promised what the body didn't deliver | Fix promise–payoff match, not the hook |
| High skip rate, strong AVD among stayers | Good reel, weak opening | Test a new first 3s on the same body |

One variable per sequel. If you change hook, length and payoff position together, the next curve teaches you nothing about which change worked **[consensus/heuristic]**.

## 5. Sample-size honesty: why 4 attempts, medians, and intervals

**Why judge a format after ~4 attempts, not 1.** A single post mixes format quality with topic luck, posting time, initial audience match and trend decay. Four attempts is a *minimum screen*, not proof: it is the smallest run where a median exists that one outlier cannot fully own, and where "3 of 4 beat my baseline" means something. Treat 4 as "enough to decide whether to invest more", 8–10 as "enough to trust the direction", ~20 comparable posts as a stable baseline **[consensus/heuristic]**. If a format is expensive to make, 4 cheap attempts beat 1 polished guess.
**Medians, not means.** View counts are right-skewed: a floor near zero, no ceiling. Example: four attempts get 800, 900, 1,200, 1,500 views and a fifth gets 200,000. Mean = 40,880 (describes no actual post); median = 1,200 (the typical attempt). One viral outlier lies about the format; the median reports the format you actually have. Report median + range (or interquartile range) + n, always together. Keep the outlier in the log — it is real — but never let it set the expectation.
**Confidence intervals, without fake precision.** A rate from a small denominator is a guess wearing a % sign. For a proportion x/n, the Wilson score interval is the standard default: it stays inside 0–100%, works at zero events, and covers near its nominal level at small n, unlike the textbook Wald interval which can go negative or collapse to a point.
- Formula (95%, z = 1.96): centre = (p + z²/2n) ÷ (1 + z²/n); half-width = z ÷ (1 + z²/n) × √(p(1−p)/n + z²/4n²), where p = x/n.
- Same observed rate, different honesty: 3 sends / 200 reach = 1.5%, Wilson 95% interval ≈ 0.5%–4.3%. 30 / 2,000 = 1.5%, interval ≈ 1.1%–2.1%. The first could plausibly be a third or nearly triple the second's true rate; do not rank formats on it.
- Zero is not zero: 0 sends in 200 reach still allows a true rate up to ~1.5% (rule of three: one-sided upper 95% bound ≈ 3/n; two-sided Wilson upper ≈ 1.9%). "Nobody sent it" on a small reach proves little.
- Caveat: Wilson assumes independent trials with one fixed denominator. Reel viewers are not independent coin flips (the platform chooses who sees it, and early behaviour changes later distribution), so treat the interval as a *minimum* uncertainty — real uncertainty is larger. Its job is to stop you over-reading small numbers, not to certify exact ones.
**Practical rule:** before comparing two rates, ask (1) are denominators comparable in size and definition? (2) would the ranking survive if each rate moved to its interval's far end? If not, collect more attempts instead of arguing **[consensus/heuristic]**.

## 6. Prediction log (lock it before posting)

Predictions written after seeing results are memories, not forecasts. Lock a range and a probability *before* posting; score at fixed ages (24h and 7d); update rules from misses.

```text
Date/time locked:
Format / length / topic:
Prediction: views in [low–high] at 24h; sends/reach vs my median: above/below
P(beat my format median on sends/reach) = 0.__   (a number, not "likely")
Reason (one line — the mechanism you believe):
Result 24h: views ___  sends/reach ___  skip rate ___  AVD/APV ___
Result 7d:  views ___  followers/1k views ___
Verdict: hit / miss / inside-range-but-wrong-reason
Rule updated: (what changes next time, or "none — noise")
```

Scoring:
- **Hit/miss on the range:** did the result land inside [low–high]? Track hit rate over the last 20. Ranges that always hit are too wide to teach anything; ranges that never hit are fantasy. Narrow until you miss sometimes **[consensus/heuristic]**.
- **Calibration on the probability:** group predictions by stated probability (e.g. all the ~70% calls). If about 70% of them happened, you are calibrated; if 30% happened, you are overconfident — shrink future probabilities toward 50% until the bins match.
- **Brier score (optional, one number):** BS = mean of (forecast probability − outcome)², outcome 1 = happened, 0 = didn't. Lower is better; always saying 50% scores 0.25; confident-and-right approaches 0; confident-and-wrong approaches 1. It rewards honest probabilities over bravado. Compare your BS against the base rate (always predicting your historical beat-median frequency) — beating that baseline is the skill test.
- A miss with a named mechanism ("hook fine, payoff at 18s too late — dip at 14s") is worth more than a hit with no explanation. Log the mechanism, not just the score.

## 7. Format scorecard template

One row per attempt; one block per format. Judge the block, not the row.

```text
Format: __________  Length band: ____  Goal metric (pick ONE): sends/reach | saves/reach | followers/1k | AVD
Baseline = my median goal-metric over last 20 comparable posts: ____
# | date | topic instance | views | reach | sends/reach | saves/reach | likes/reach | comments/reach | skip% | AVD/APV | follows/1k | VPF | prediction hit?
1 |
2 |
3 |
4 |
Median (goal metric): ____   Range: ____–____   Attempts beating baseline: __/4
Curve shape code (from §4): ____   Cost per attempt (minutes): ____
Decision (from §8): kill / iterate (change: ______) / sequel / scale
```

Rules for the scorecard: same length band and same goal metric within a block; borrowed/trend instances flagged (they inflate views, deflate conversion); cost recorded, because a format that wins by 10% at triple the production time may still lose **[consensus/heuristic]**.

## 8. Decision rules (heuristics, labelled as such)

All thresholds are relative to your own baseline median for comparable posts. None is a platform rule **[consensus/heuristic throughout]**.
- **Sequel / scale:** median goal-metric ≥ ~1.5× baseline across ≥4 attempts, with at least 3 of 4 beating baseline → make the next instance with one new specific twist; keep container, vary instance (guide 46 §7).
- **Iterate:** median near baseline (roughly 0.8–1.5×) *and* the curve shows one fixable shape (§4) → change exactly that one thing, run up to 4 more attempts. No named fix = no iteration, just repetition.
- **Kill / park:** median ≤ ~0.8× baseline after ≥4 attempts, or 0 of 4 beating baseline with no single fixable cause → park it. Parking is not failure; it returns your limited hours to formats with evidence. Revisit only if a new mechanism (not hope) appears.
- **Outlier clause:** one attempt ≥10× the format median does not promote the format by itself. Sequel the *specific instance's* mechanism once to test repeatability; judge on the new median including the outlier, per §5.
- **Conversion override:** if the goal is followers, a high-views/low-follows-per-1k format loses to a modest-views/high-conversion format (§3C), whatever the view count says. Pick the goal metric before the first attempt, or the loudest metric will pick for you.
- **Cost clause:** divide by effort. Median goal-metric per production hour is a legitimate tie-breaker between two surviving formats.

## 9. Metric traps

- **Vanity metrics:** raw views/likes/follower count with no denominator, no baseline and no decision attached. If a number cannot change what you do next, it is decoration.
- **Survivorship:** studying only reels that survived the feed (viral lists, "top formats" datasets) hides every failed copy of the same format. Winners-only data overstates every format's hit rate — guide 15's studies carry this warning, and guide 46's format multipliers are explicitly survivorship-biased. Your own scorecard, failures included, is the antidote.
- **Comparing unlike formats/durations:** a 7s loop vs a 45s explainer on APV; a mood reel judged on comments; a comedy reel judged on saves. Each format wins a different metric (guide 15, run 2). Compare within format + length band, on the metric that format is for.
- **Definition changes:** platforms redefine metrics — Instagram replaced view rate with skip rate (Aug 2025) **[official]**; YouTube Shorts views began counting every start/replay (31 Mar 2025), with the stricter count surviving as engaged views **[official, via guide 44]**. Numbers across a definition change are not a trend; mark the break in your log and restart the baseline.
- **Denominator drift:** per-view vs per-reach vs per-engaged-view, follower vs non-follower reach mixed together, trial/boosted/collab posts with different insight support. Same label, different fraction.
- **Hour-one verdicts:** distribution is still being tested early; retention data can lag. Judge at fixed ages (24h/7d), not by the first screenshot **[consensus/heuristic]**.
- **Correlation as cause:** "winners had 4 hashtags" does not mean hashtags caused the win when format, topic and account size also differed. One-variable sequels (§4) are how a creator earns causal claims.
- **Goodhart drift:** optimising the metric instead of the thing — APV by amputation, comments by bait, sends by outrage. Pair every target metric with a guardrail (e.g. sends/reach + likes/reach among non-followers) and watch for divergence (guide 44 §11).

## 10. Weekly routine (30 minutes) **[consensus/heuristic]**

1. Fill scorecard rows for the week's posts at 24h; update 7d rows.
2. Recompute format medians; apply §8 decisions in writing.
3. Score predictions; check calibration bins; note one rule updated from a miss.
4. Pick next week's formats from surviving blocks + at most one new format entering its 4-attempt screen.
5. Archive curve-shape codes; the recurring shape is your current editing lesson.

## References (opened for this guide)
- YouTube Help, "Understand your YouTube content performance" — engaged views, stayed-to-watch, AVD/APV definitions **[official]**: https://support.google.com/youtube/answer/12220281?hl=en-gb
- Second Take, "Instagram Skip Rate" — quotes Meta developer definition of skip rate and Mosseri's Jan 2025 signals; secondary source, definitions cross-checked against guides 44/46: https://secondtake.studio/blog/instagram-skip-rate/
- Capture.Study, "Confidence Interval Calculator for a Proportion" — Wilson/Wald/Clopper–Pearson formulas, rule of three, worked intervals: https://capture.study/solutions/ci-proportion-calculator
- Zubair Khalid, "Mean vs Median" — definitions, outlier sensitivity, when to report each: https://www.zubairkhalid.com/blog/data-analysis/mean-vs-median-differences
- Brier score — definition, formula, calibration/reliability: https://en.wikipedia.org/wiki/Brier_score
- Survivorship bias — definition and selection mechanism: https://en.wikipedia.org/wiki/Survivorship_bias
- Internal: [13-human-brain.md](13-human-brain.md) · [15-data-benchmarks.md](15-data-benchmarks.md) · [44-attention-retention-science.md](44-attention-retention-science.md) · [46-social-formats-typography-marketing.md](46-social-formats-typography-marketing.md)

## Confidence
- **Knows:** all formulas and denominator distinctions above; official Instagram skip-rate and YouTube engaged-view/AVD/APV definitions as sourced; median-vs-mean behaviour under skew; Wilson interval formula and its independence caveat; Brier scoring and calibration bins; survivorship and definition-change traps.
- **Can execute:** scorecard + prediction log setup, curve-shape diagnosis against an own-account baseline, Wilson intervals by hand/spreadsheet, kill/iterate/sequel decisions from medians.
- **Tested:** arithmetic in §3 and §5 recomputed and verified during writing (rates, median/mean example, Wilson intervals for 3/200 and 30/2,000, rule-of-three bound). **Not tested in this pass:** the §8 heuristic thresholds (1.5× / 0.8×, 4-attempt screen) against a live account's logged formats — they are decision heuristics awaiting scorecard evidence, and no platform threshold is claimed anywhere in this guide.
