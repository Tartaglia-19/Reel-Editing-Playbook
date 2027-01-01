# Editing Theory and Pacing

Stage 4 bulk study, 2027-01-01. Confidence: theory documented with sources; short-form execution already tested, long-form grammar and VFX assignment pending.

## Murch Rule of Six
Priority when a cut cannot satisfy everything (sacrifice bottom-up): Emotion 51%, Story 23%, Rhythm 10%, Eye-trace 7%, 2D plane/screen grammar 5%, 3D space 4%. Emotion alone outweighs the other five combined; emotion+story = 74%. Murch called the numbers slightly tongue-in-cheek: a hierarchy, not measured data. Break continuity before emotion; a continuity error is forgiven if feeling and story land, never the reverse. Eye-trace: end a shot with interest near where the next shot's interest begins.

## Kuleshov and Eisenstein
- Kuleshov: same neutral face + soup = hunger, + coffin = grief, + woman = desire. Meaning is built by juxtaposition, not inside the shot. Reaction-shot meaning is manufactured by the preceding shot. Caveat: original footage lost, replications mixed; context modulates, it does not make a face mean anything.
- Eisenstein montage = collision, A+B creates concept C in neither. Five types: metric (cut by absolute length), rhythmic (length from movement in frame), tonal (join by emotional/visual tone), overtonal (metric+rhythmic+tonal combined), intellectual (unrelated symbols collide into an idea, e.g. workers/cattle in Strike).

## Continuity, elliptical, parallel
- Continuity (invisible): establishing wide, coverage, re-establishing; 180 degree axis, 30 degree rule, eyeline match, match on action, screen direction. Intensified continuity (modern): same grammar, faster cuts, tighter singles, longer lenses, more camera movement.
- Elliptical: less screen time than story time; omit and let viewer infer. Jump cut is elliptical inside one apparent shot. Opposite is overlapping editing: repeat action across angles to expand time.
- Cross-cutting: alternate simultaneous lines in different places (suspense, convergence). Parallel editing: alternate thematically linked lines, possibly different times, for contrast. Shorten alternation intervals as lines converge to accelerate.

## Cut toolbox
Hard cut (default), match cut (shared shape/movement/position across scenes), match on action (movement finishes in next angle, most invisible), jump cut (time removed, same framing), smash cut (abrupt opposite, comedy/horror), invisible cut (hidden by whip blur, occlusion, black), J-cut (next audio starts before picture), L-cut (previous audio continues over new picture), cutaway (outside the master frame), insert (detail already in master, shown closer), reaction shot (impact over delivery), sound bridge (sound glues scenes). Dialogue split offsets: a few frames to 1-2s; scene-entry J-cuts 0.5-2s. Cutting picture+sound together on every speaker change is an amateur tell.

## Pacing numbers (ASL = runtime / shots)
- Late silent ~4.8s; early sound ~10.8s; classical Hollywood 8-11s (300-700 shots); 1960s 6-8s; 1980s music-video influence 3-4s; contemporary features 4-6s typical, action 2-3s (Mad Max Fury Road ~2.66s, Citizen Kane 11.4s mean but 4.8s median: always ask mean or median).
- Genre order is stable (action fastest, drama/horror slowest); absolute seconds depend on method. Shots per minute = 60 / ASL.
- Short-form practitioner bands (weaker evidence, label as such): TikTok 20-40 cuts/min, Reels 15-30, Shorts 15-25; visual change every 1.5-3s talking head; pattern interrupt every 3-5s, placed 1-2s before a known drop-off; hook first 3s dominates. Variance beats rate: metronomic cuts habituate; baseline + bursts + one held reaction.
- Act structure: shots longer at act boundaries, shorter mid-act (Cutting et al., 150 films).

## When to cut
- Blink (Murch): cut 1-2 frames before the actor blinks; during feels twitchy, after reads double-take. Heuristic, not physiology law.
- Movement: cut mid-movement, eye follows motion across the join. Enter late, leave early; do not cut after action settles unless pause is the meaning.
- Dialogue: L-cut to listener while line continues; J-cut next speaker over current face. Hold reaction past the punchline; hold horror reveal 3-5s past comfort.
- Test: does the new shot add place, face, detail, reaction, information or feeling? If not, do not cut.

## Workflow
Logging/selects, assembly (everything, script order, too long), rough cut (does story work), feedback screening (3-6 fresh viewers, confusion/boredom points), fine cut (frame-accurate), picture lock (timing frozen; later changes invalidate sound/colour/VFX), conform/finishing/QC. Never polish frames before structure works. Illustrative shrinkage: 3h footage to 21:00 assembly, 14:30 rough, 13:40 fine, 12:00 lock.

## Multicam, proxy, timecode, nesting
- Multicam sync hierarchy: shared timecode, then waveform, then clap/marker, then manual. Same frame rate all cameras, scratch audio on every camera, lock master audio and cut picture only.
- Proxy: low-res intra-frame stand-in (ProRes Proxy/DNxHR LB), half res 1920x1080 from 4K, quarter 960x540 weak machines. Relink needs identical filename, fps, start timecode, duration, aspect, audio layout. Long-GOP H.264/HEVC (30-250 frame groups) is why proxies exist.
- Timecode HH:MM:SS:FF. 23.976/29.97/59.94 are 0.1% slow; drop-frame skips numbers 00/01 each minute except every 10th (108 numbers/hour, no picture frames dropped). No drop-frame for 23.976/24/25/50. Timelines start 01:00:00:00.
- Nested/compound: collapse a stable section into one item; flatten before colour/VFX conform; do not nest to hide a messy timeline.

## Transitions and speed (frame counts)
Think seconds first: 1 frame = 41.7ms at 24fps, 33.3ms at 30fps. Most transitions centre on the cut and need handle frames both sides.
- Hard/match cut 0f; flash 1-3f; glitch 3-8f at 24 (4-10 at 30); whip pan 6-10f snappy, 10-12 standard; zoom 6-12f total (outgoing 100 to 250-400%, incoming 130-300 to 100%); morph 12-24f (talking-head Morph Cut typical 10-20f, Adobe default 30f); short dissolve 4-12f, standard 12-18f, film/emotional 24-48f; dip to black 12-24f total, chapter 24-40f; fade open/close 24-72f; mask/occlusion wipe 8-20f.
- Easing: whip/zoom ease-in outgoing, ease-out incoming, velocity peaks on cut frame; impact/glitch no ease (hold/linear); dissolve gentle ease-in-out. Linear camera moves are the top amateur tell.
- Semantics: dissolve = time passes, dip = chapter/full stop, fade = beginning/end only.
- Speed ramp: S-curve ease, never linear or step; ease zone 6-12f per change, deceleration 8-20f longer than acceleration; hero ramp 100 to 20-40 to 100%; velocity edit rush 150-300%, moment 25-40%; ramp transition both clips 300-800% cut in blur. Slowest frame lands on beat. 1-3 hero ramps per short clip.
- Slow-mo maths: speed% = timeline fps / capture fps. 60 to 24 = 40%; 120 to 24 = 20%, to 30 = 25%; 240 to 30 = 12.5%. Clean floor = that ratio; below it software invents frames. Each doubling of capture fps at 180 degree shutter costs 1 stop of light. Conform (interpret) plays every frame once; optical flow warps on occlusions, hands, text, grain, transparency. Try sampling first, then optical flow, check slowest point frame by frame.
- Shutter: exposure = angle / (360 x fps); 180 degree = 1/(2xfps). Speeding up normal footage strobes: add synthetic blur 270-360 degree in fast zone only. AE shutter phase -90 with 180 angle centres blur.
- Short-form: transitions 4-8f at 30fps, whip/zoom to 15f; shot length 0.8-2.5s; hero transition max 1 per 8-10s; remove pauses over 250ms; shoot ramp material 60fps minimum, 120 preferred; record 2-3s handles.

Sources: Murch In the Blink of an Eye; Bordwell/Thompson; Salt ASL data; Cutting et al. 2011; Adobe time interpolation and Morph Cut docs; Nikon shutter angle; practitioner transition tables (convention, not standards).
