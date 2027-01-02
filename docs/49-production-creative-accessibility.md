# Production Management, Creative Direction, Accessibility & Distribution

**Date:** January 2027 · **Scope:** curriculum Part 12 (production/creative/accessibility half). Rights basics in [Guide 20](20-copyright-ethics-accessibility.md), platform audio in [Guide 19](19-audio-and-platforms.md).
**Evidence labels:** `[STANDARD]` published standard/platform rule/WCAG/EBU/ATSC · `[PRACTICE]` professional convention · `[INFERRED]` solo-creator synthesis. Verify platform numbers live before paid delivery.
**Confidence:** Knows — terminology, specs, templates. Can execute — solo versions of every template. Tested — not yet; treat checklists as hypotheses for the next three shoots and log estimated vs actual.

> Production management is deciding in advance so the shoot day is only execution. Creative direction is deciding what it should feel like before choosing gear. Accessibility is deciding who can actually receive it, on what screen, under what rules. Solo, you are producer, AD, art department, DIT, editor and delivery house — four documents hold what your head cannot: one-page brief/lookbook, stripboard, call sheet, delivery+QA checklist.

---

## 1. Pre-production

**Breakdown** every scene/beat before scheduling — one sheet per scene: cast, background, wardrobe, props, vehicles, effects, continuity. [PRACTICE] Solo columns: Beat | INT/EXT, Day/Night | People | Wardrobe | Props | Sound | Camera move | Risk/permission. Tag anything that costs money, needs permission, breaks/gets dirty (needs repeats), or exists only at a certain time (sun, tide, crowd).

**Stripboard:** one colour-coded strip per scene in shooting order with day breaks; traditional colours white INT/DAY, yellow EXT/DAY, blue INT/NIGHT, green EXT/NIGHT. [PRACTICE] One-liner = whole shoot one line per scene; Day Out of Days reveals idle paid days; script length in eighths estimates time (feature 3–5 pages/day is genre-dependent — do not use for Reels); company move is dead time, budget it.

Scheduling rules that save a solo shoot:
1. Group by location first, story order last. Never return to a finished location.
2. Group by lighting state; avoid day→night→day flips.
3. Hardest/most permission-dependent shot first; easy pickups last as buffer.
4. Sun-critical shots get a clock time, not a sequence number ("17:42–18:05 golden, west-facing").
5. Estimate setups, not scenes (talking-head setup ~10–20 min, location move + audio check ~20–40 min [INFERRED — time your own shoot and replace]).
6. Add 25% contingency plus a named drop list decided in prep, so panic never cuts the hook.
7. Meal/break scheduled, not stolen.

**Call sheet even solo:** project/date, call/first shot/estimated wrap, location + parking + toilet/power/water, sunrise/sunset, weather + rain plan B, people + phones, nearest hospital, running order, wardrobe/props/kit checklist (cards formatted+labelled, batteries, audio, tripod, ND, releases), permissions carried, neighbour/noise notes. Send it the evening before to everyone involved including the location owner. [INFERRED]

## 2. Location scouting and permissions

**Recce** at the actual shoot time; **tech recce** with department heads near the shoot. [PRACTICE] Photograph/video: light direction and shadows at shoot hour, background distractions, logos/reflections; sound (traffic cycle, AC hum, announcements — record 30 s room tone, listen on headphones); power/toilet/water/shade/parking/load-in/signal; crowd flow and tripod blockage; safety (exits, traffic, water, heights, heat); continuity anchors.

Permissions distinction that matters:
- **Private place:** owner's written location agreement — dates/hours, usable areas, people/vehicles, fee, damage, restoration, right to show the place everywhere with no time limit. [PRACTICE]
- **Public/government place:** permit from the controlling office (police/municipal, railways, ASI for protected monuments, forest department). A shopkeeper's signature does not cover a public road. India examples [PRACTICE, verify current portal]: Delhi Tourism e-Film Clearance (~15-day target), Maharashtra Film Cell single-window, BMC ward process, India Cine Hub for foreign productions.
- Drones: registration + airspace zone check (Digital Sky in India) before the day.
- Recognisable person = appearance release; minors = guardian consent plus any child-performance rules.
- **Chain of title:** the folder proving you may use every location, performance, script, photo, music. "He said yes verbally" is not a chain.

Mistakes: scouting at noon for a sunset shoot; asking the watchman instead of who has authority; no printed permit on set; logos/plates you must later blur; "public place = no permission". Advanced: location library (photo, light times, contact, fee history, restrictions); apply for public permits first, log dates/reference numbers.

## 3. Asset management, naming, backup

Separate originals, project, assets, exports, publishing record. A recoverable project needs media + project file + fonts/plugins/LUTs + licences + notes; backing up only the final MP4 leaves you unable to revise. [PRACTICE]

```
2027-01-02_PROJECT-SLUG/
  00_ADMIN/  brief, call sheets, releases, licences
  01_RAW/    CAM-A_CARD-01/ (card structure intact), AUDIO/
  02_PROJECT/ edit project, autosaves
  03_ASSETS/ music, SFX, graphics, fonts+licences, LUTs
  04_PROXIES/
  05_EXPORTS/ review/ master/ platform/
  06_CAPTIONS/ .srt/.vtt, transcript
  07_PUBLISHING/ thumbnail source, copy, links, dates
  99_LOGS/   ingest/checksum logs, README-archive.txt
```

Keep camera card structure intact; do not rename originals on ingest without metadata mapping; proxies never replace originals. Naming: ISO date first so alphabetical = chronological, `YYYY-MM-DD_project_asset_version`, version `v01…` + status word (`roughcut/review/locked/final`), never `final_final2`, one canonical location. Archive README: software versions, fonts, plugins, relink instructions, where the approved version was uploaded.

**3-2-1 backup:** 3 copies, 2 media types, 1 off-site. [STANDARD practice] Advanced 3-2-1-1-0 adds an offline/immutable copy and zero verification errors. RAID is not backup (availability, not deletion protection); sync is not backup (deletions propagate — need version history). Checksum on ingest; **do not format a card until footage exists in two verified locations**. Label cards, log ingest, test restores — an untested backup is a hope. Storage maths: `size ≈ bitrate × duration ÷ 8`; 10 Mbps ≈ 75 MB/minute.

## 4. Post pipeline and QA

`Ingest+checksum → proxies/dailies → offline edit → picture lock → conform/online → VFX/titles → colour → sound mix → captions → QC → masters → platform versions → archive`

Offline edit on proxies; online/conform rebuilds the locked cut from originals via EDL/AAF/XML + reference movie, handles typically 8–24 frames per cut. [PRACTICE] **Picture lock** freezes timing; everything downstream is built to it — changing picture after lock creates reconform work everywhere. Solo equivalent: lock picture before captions/grade/mix polish or redo all three. Keep stems (dialogue/music/effects, M&E for localisation) and textless elements even solo.

QA on the **exported file**, not the timeline (proxies, muted tracks, disabled effects hide problems): aspect/resolution/fps, no offline/black/flash frames, safe zones, spelling of every on-screen word, logos/plates cleared; integrated loudness + true peak measured whole-programme, sync head+tail, music licence covers this use; captions present/timed and matching the locked cut; releases/licences filed, AI-label decision made; correct codec/container, plays start-to-finish on phone and desktop, filename = version+spec, master + project backed up 3-2-1. Watch the export on a phone, with sound, once without looking at the timeline.

## 5. Delivery specs — broadcast vs social

The recipient's spec sheet always wins. [STANDARD]

| Destination | Integrated loudness | True peak |
|---|---|---|
| Europe TV/radio, EBU R128 | −23.0 LUFS (±0.5 typical) | −1 dBTP max |
| US TV, ATSC A/85 | −24 LKFS (~±2, don't aim at edge) | below −2 dBTP |
| Netflix (example) | −27 LKFS ±2 dialogue-gated | −2 dBTP |
| Podcast stereo | ~−16 LUFS ±1 | −1 dBTP |
| Social | ~−14 LUFS working target | ≤ −1 dBTP |

R128 measures the whole mix; A/85 measures dialogue on long-form. Platforms do not publish a loudness target — −14 is [PRACTICE]. A Reel at −23 sounds quiet in feed; broadcast at −14 fails QC. Picture: broadcast 25/50 or 29.97/59.94, ProRes 422 HQ/XDCAM/IMF per spec, 48 kHz WAV stems, action-safe ~93%/title-safe ~90%, legal levels 16–235 nominal. Social vertical: 1080×1920, MP4 H.264 High yuv420p Rec.709, VBR ~10–16 Mbps at 24–30 fps / 16–24 at 50–60, AAC 128–192 kbps 48 kHz, burned captions plus sidecar where supported. OTT may require IMF/ProRes 4444 XQ, SDR+HDR masters, textless, M&E. A graded MP4 is not an archive master.

## 6. Creative direction

**Production designer** holds the visual world (spaces, colour, period, texture) with director+DOP; **art director** turns it into drawings, budgets, builds, schedules. [PRACTICE] Small productions merge both. Solo: 20 minutes as designer (palette, references, what the room says about the character) before spending as art director. Find a location giving ~80% of the look, change the last 20%.

**Costume/styling continuity:** photograph every look front/back/detail at first setup; log scene, story day, state (clean/dirty/wet/torn), accessories, hair/makeup, which hand holds what; hold multiples of anything dirtied/wetted/torn/eaten, labelled Look1-A/B/C; fixed-point set photos before/after. Solo trap: same Reel across two days, different shirt/watch/background. Agree costume palette with set palette — value separation first, hue second.

**Colour scripting:** a row of small keys, one per beat in story order, mapping colour/value/saturation across the whole piece before it is made — read left to right like sheet music. [PRACTICE] Brought to Pixar by Ralph Eggleston; *Up* (Lou Romano, 121 script images): saturated while Ellie lives, desaturated greys after her death, colour returns with the balloons. Use it to spot three consecutive scenes at one emotional temperature, or a climax visually quieter than the setup. Solo 15-minute version: table of beat → feeling → key colour hex → value → saturation → wardrobe/set note; shoot/grade to the strip, not per-shot taste. Mistakes: script made after the grade (decoration), everything saturated (no dynamics, no climax), palette without costume/set agreement.

**Visual identity:** moodboard asks "what should it feel like?"; style guide answers "how do we make everything look like that every time?" [PRACTICE] Workable solo identity: 3–5 main colours + neutrals, 2 fonts max, consistent imagery, 3–5 recurring templates, one-page identity sheet (hex+role, fonts/weights, caption style, cover template, watermark, grade treatment, voice keywords). Consistency is a recall device; changing identity every trend resets recognition. [INFERRED] Moodboard method: collect 15–20 references across fields, annotate *what exactly* you take (light/palette/framing/texture/type/pacing — "vibe" is not annotatable), cluster, delete duplicates, force one direction, extract rules, test on 2–3 drafts before locking. References are internal direction; recreating a look ≠ reusing an asset.

## 7. Accessibility and distribution

**Subtitles** (hearing viewer, other language, dialogue only) vs **captions/SDH** (deaf viewer: dialogue + speaker ID + meaningful sounds `[door slams]`) vs **open captions** (burned in). WCAG 2.x [STANDARD]: 1.2.2 (A) prerecorded video → captions; 1.2.5 (AA) → audio description; 1.2.4 (AA) live → live captions; auto-captions are a draft until human-corrected. Craft numbers [PRACTICE]: ~42 characters/line max, 2 lines, ~22 chars/sec adult subtitles, ~25 SDH. Solo deliverable: burned-in captions + sidecar `.srt`/`.vtt` + transcript where the platform allows — covers mute, deaf, search, translation.

**Audio description:** narration in natural pauses for key visuals — actions, on-screen text, scene changes, visual joke payoff. Solo integrated description: say the important visual, read on-screen text aloud, name speakers; leave pauses in the script (wall-to-wall dialogue leaves nowhere for AD — a scripting decision, not a post fix). Describe story information, not inventory.

**Aspect-ratio adaptation:** full-height 9:16 crop of 16:9 keeps 81/256 ≈ **31.6% of the width**; 1920×1080 yields a ~608×1080 slice upscaled 1.78×. Reframing is re-composing: two-shots, landscape scale, frame-wide text break first. Shoot 4K if vertical crops are planned (3840×2160 → 1215×2160 slice, downscale to 1080×1920). Protect for vertical at shoot: subject near centre, headroom, nothing critical at far left/right. Auto-reframe tracks salience, not dialogue meaning — run on a copy, hand-keyframe two-shots/products, rebuild graphics for vertical. Alternatives: stacked 50/50 split (each 1080×960), blurred pillarbox sparingly, or reshoot native vertical.

Vertical safe zones 1080×1920 [PRACTICE]: design to the strict cross-platform box — top 269 px, bottom 672 px, sides 65 px (guides 05/11/46; Meta Reels ads bottom 35%). Looser organic margins exist but vary by caption length and app version. Protect the profile-grid centre ~1080×1440 crop for title/face.

**Surviving platform compression:** export from highest-quality source, never from a file that passed through multiple apps; H.264 High MP4 Rec.709 fast-start; VBR 10–16 Mbps at 30 fps vertical. Killers: fine grain/noise, tiny text, thin lines, fast pans over detail, dark gradients, saturated reds, confetti/water/wind-blown trees. Mitigate: slight denoise, larger/bolder text with stroke, slower moves, lift crushed blacks slightly, true peak ≤ −1 dBTP for transcode headroom. Check the *published* version on a phone; the platform copy is never your master.

**Colour accessibility:** WCAG [STANDARD] 1.4.1 colour never the only means of conveying information; 1.4.3 contrast 4.5:1 normal text, 3:1 large; 1.4.11 non-text 3:1. Okabe–Ito palette (separable under common CVD): `#000000 #E69F00 #56B4E9 #009E73 #F0E442 #0072B2 #D55E00 #CC79A7` — orange/sky/yellow fail 3:1 on white, use on dark or as labelled fills; blue `#0072B2` passes 4.5:1 on white. Rules: lightness separation survives, hue may not — check in greyscale; never red-vs-green alone (add label/icon/position/pattern); caption text needs dark stroke/box against *every* background frame; simulate deuteranopia/protanopia/tritanopia before locking; sequential data uses Viridis/Cividis, not rainbow.

**Music licensing:** every recording = two copyrights, composition (publisher) + master (label). Sync = composition with picture; master use = specific recording; mechanical = audio-only reproduction (never covers video; a cover still needs sync); public performance = PRO blanket; production/library = both sides pre-cleared; sampling needs both owners. [PRACTICE] Traps: platform in-app audio is licensed for that platform/account type only — business accounts restricted, off-platform/ad use can exceed it; "royalty-free" is a licence model with caps, keep the PDF in `00_ADMIN`; cue-sheet every use; public-domain composition ≠ public-domain recording.

**AI disclosure:** converging rule [PRACTICE, check live policy] — label realistic AI-generated or meaningfully AI-altered people/places/events/audio (YouTube Studio attributes, Meta "Add AI label", TikTok toggle). Usually no label for AI script/captions help, clearly unrealistic animation, minor edits (colour, filters, cleanup). Platforms read C2PA provenance and may auto-label — do not strip metadata to evade. Solo rule: *Does it look/sound real? Did AI create or change what it shows?* Both yes → label plus a plain caption line that travels when quoted. When in doubt, label.

## 8. Diagnostic table

| Symptom | Likely production cause |
|---|---|
| Shoot 3 hours over | No setup estimates/drop list; moves unbudgeted |
| Continuity jumps | No continuity photos/multiples |
| Shoot stopped | Verbal yes from wrong person; no printed permit |
| Footage lost | Card formatted before 2 verified copies |
| "Final" confusion | `final_final2`, two canonical locations |
| Quiet in feed / broadcast QC fail | Wrong loudness target; no true-peak ceiling |
| Captions under UI | Safe zones ignored; 16:9 captions reused |
| Vertical unwatchable | Centre crop of two-shot; auto-reframe uncorrected |
| Mushy upload | Low-bitrate export, noisy dark gradient, tiny text |
| Red/green unreadable | Colour-only encoding |
| Music claimed | Platform library off-platform/in ad; sync+master uncleared |
| AI post de-recommended | Realistic AI unlabelled; metadata stripped |

**Advanced:** previsualisation/storyboard for complex beats; same-day dailies with circled takes; versioned delivery matrix (broadcast/OTT/social/textless/stems/captions/transcript, each QC'd); archive as deliverable with restore test; post-mortem log turning [INFERRED] numbers into your [TESTED] numbers. Accessibility is reach: captions + transcript + described visuals + CVD-safe graphics widen audience and search surface together. [INFERRED]

**Minimum viable system:** brief + colour strip + palette/fonts sheet → stripboard with estimates, sun times, drop list, +25% → call sheet night before, permissions printed → checksum ingest, 2 verified copies before format, 3-2-1 by day end → lock picture → grade/mix/captions → archive master → platform version (−14 LUFS, 1080×1920, safe zones) → watch export on phone, QA signed → file licences/AI decision/publishing record, log estimated vs actual.

## References

Stripboard/call-sheet templates · 3-2-1 backup workflows · EBU R128 / ATSC A/85 loudness · Pixar colour scripts (Eggleston, Romano *Up*) · production design/art direction references · India film-permit guidance · post-production finishing/QC references · WCAG 2.x time-based media and colour criteria · Okabe–Ito palette · aspect-ratio reframing and safe-zone measurements · music licensing (sync/master/mechanical/performance) · platform AI-labelling policies. Full URLs in research log, January 2027.
