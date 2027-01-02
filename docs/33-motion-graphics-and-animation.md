# Motion Graphics and the 12 Animation Principles

Stage 4 bulk study, expanded 2027-01-02. In motion graphics the "character" is a logo, type, icon, card, chart element, or shape. Motion must answer one question per beat: what changed, where did it go, or why does it matter now?
Evidence labels used here: **[Established]** = primary standard, peer-reviewed study, or vendor documentation; **[Design system]** = published product guidance; **[Practitioner]** = widely used craft range, not a measured law; **[Heuristic]** = starting value to test on your own footage, never quote as fact.
Cross-links, do not duplicate: easing curves in `22-motion-easing.md`, captions in `05-captions.md`, static typography and social formats in `46-social-formats-typography-marketing.md`, scene transitions in `03-transitions-and-effects.md`, compositing in `32-vfx-and-compositing.md`.

## Terminology an agent must use precisely
- **Keyframe:** a stored value at a time. **Breakdown:** the key pose between two keys that defines the path. **In-between:** interpolated frames between keys.
- **Timing:** how many frames a move lasts. **Spacing:** distance travelled per frame; spacing, not timing alone, creates acceleration. **[Established]** Thomas and Johnston's distinction.
- **Ease-in / ease-out:** slow start / slow end. Enter usually ease-out (fast arrival, gentle stop); exit usually ease-in (gentle start, fast departure). See `22-motion-easing.md`.
- **Overshoot:** passing the target then settling back. **Settle:** the final small correction. Overshoot without settle reads as a mistake.
- **Stagger:** deliberate start-time offset across a group. **Cascade:** stagger ordered by reading direction or hierarchy.
- **Anchor / pivot:** the point scale and rotation act around; wrong anchor is the most common cause of "sliding" squash and logo wobble.
- **Hold:** frames where nothing moves on purpose. A hold is a design decision, not dead time; reading and recognition happen in holds.
- **Object constancy:** the viewer can track that element A in state 1 is element A in state 2. **[Established]** Central to chart animation, Heer and Robertson (2007).
- **Motion token:** a named, reused duration-plus-easing pair (for example `enter-medium = 300 ms, emphasized-decelerate`) so a whole video shares one motion language. **[Design system]**

## The 12 principles, applied with numbers
Origin: Disney animators in the 1930s, codified by Frank Thomas and Ollie Johnston, *The Illusion of Life* (1981). **[Established]** Ranges below are **[Practitioner]** translations to graphics, not Disney measurements.
1. **Squash and stretch:** keep volume constant. In 2D, `scaleX x scaleY` approx 1 (height 0.80, width 1.25); in 3D other axes scale by `1/sqrt(k)`. Impact squash `[1.20, 0.80]` for 2-4 frames, anchor at the contact point. Realistic 5-15% deformation, cartoony 20-50%, premium/rigid 0-5%. Sequence: stretch before impact, squash on contact, stretch on rebound, round at apex. Never squash a final logo lockup or data bar: it falsifies shape and value.
2. **Anticipation:** move 10-20% of the main travel in the opposite direction, 100-200 ms before the action; roughly 1:3 anticipation-to-action frames. UI dip before a launch: 3-8% scale. Interactive elements: none, or under 50 ms, otherwise it reads as input lag. In edited video (not interactive), anticipation is a storytelling cue, so 100-200 ms is affordable.
3. **Staging:** one clear idea per beat. Silhouette test: the frame must read as a black shape. Dim non-hero elements to 40-60% opacity; hero enters 100-200 ms after support elements so the eye lands last on what matters. Two equal simultaneous moves stage neither. Test at thumbnail size and at 0.5 s glance.
4. **Straight ahead vs pose-to-pose:** pose-to-pose is the default (keys, breakdowns, in-betweens) because timing can be approved before polish. Straight-ahead suits flame, cloth, particles, hand-drawn boil. Block timing with hold keyframes first; easing a move whose duration is wrong wastes the polish pass.
5. **Follow-through and overlapping action:** children trail the parent by 50-150 ms and stop 100-200 ms later; delay grows with distance from the root. Stagger 2-4 frames/word, 1-2 frames/letter, 3-6 frames/lower-third element. Settle overshoot 3-10% for product/UI, 0-3% corporate, 10-20% playful. Everything stopping on the same frame is the clearest "template" tell.
6. **Slow in and slow out (easing):** enter ease-out, exit ease-in and shorter, reposition ease-in-out. Defaults: `easeOutCubic cubic-bezier(0.33,1,0.68,1)`; hero `easeOutExpo (0.16,1,0.3,1)`; overshoot `easeOutBack (0.34,1.56,0.64,1)`. Linear only for rotation, progress bars, conveyors, and constant-velocity data. Full curve library: `22-motion-easing.md`.
7. **Arcs:** natural motion curves; a straight line reads mechanical, which is correct for machines, UI panels, and data. Even a 10-30 px arc on a 400 px move removes the robotic feel. Motion-path dot spacing shows speed: dots bunch where the element is slow.
8. **Secondary action:** supporting motion at 30-50% of primary amplitude, starting 50-100 ms later, with different easing. If a test viewer watches the secondary action, cut it. Example: card slides in (primary), its icon rotates 8 degrees and settles (secondary).
9. **Timing and spacing:** at 24 fps, 1-2 frames = instant, 4-6 = snappy, 8-12 = normal, 16-24 = slow/heavy. Light elements 100-250 ms, heavy 400-800 ms; card 200-350 ms; modal enter 300-400 ms, exit 200-250 ms; dramatic reveal 600-1200 ms. Entrances run 30-50% longer than exits. Doubling distance needs about 1.3x time, not 2x, or the element feels slower. **[Heuristic]**
10. **Exaggeration:** push one attribute per beat until the idea reads, stop before believability breaks. Overshoot dial: premium 0%, corporate 0-3%, playful 10-20%, energetic 15-30%. Exaggerating two attributes at once (scale and rotation and colour) reads as noise.
11. **Solid drawing:** consistent volume, light direction, and shadow; physically sensible anchors; avoid twinning (perfect mirror symmetry reads computer-generated). In flat graphics this becomes: consistent corner radius, stroke weight, and shadow offset across every element.
12. **Appeal:** clear shapes, big/medium/small size hierarchy, deliberate asymmetry, personality carried by timing rather than decoration. Appeal is testable only by the thumbnail, silhouette, and 0.5 s glance tests above.

## A duration system, not random numbers
- **[Design system]** Material Design 3 duration tokens: short 50/100/150/200 ms (icons, state changes), medium 250/300/350/400 ms (entering/exiting elements, expanding cards), long 450/500/550/600 ms (large surfaces), extra-long 700/800/900/1000 ms (rare, ambient). Larger area and longer travel earn longer duration.
- **[Design system]** Material easing tokens: standard `cubic-bezier(0.2,0,0,1)`, standard-decelerate `(0,0,0,1)` for entering, standard-accelerate `(0.3,0,1,1)` for leaving, emphasized-decelerate `(0.05,0.7,0.1,1)`, emphasized-accelerate `(0.3,0,0.8,0.15)`.
- **[Practitioner]** Most UI-style motion in explainer video should sit between 100 and 500 ms: under about 100 ms reads instant or jarring, over about 500 ms reads as waiting. Deliberate reveals and logo builds are the exception, not the norm.
- Build a token table for the project before animating: `micro 120 ms`, `enter 300 ms`, `exit 200 ms`, `hero 600 ms`, each with one easing. Reuse tokens; a video with 14 unique durations has no motion identity.
- Springs versus curves: a spring (stiffness, damping ratio, initial velocity) overshoots and settles naturally and can inherit gesture velocity; damping ratio 1.0 = no bounce, 0.8-1.0 = UI-safe, below 0.7 = playful only. **[Design system]** Material 3 Expressive and Apple HIG both moved to springs for spatial motion; colour/opacity should not overshoot.
- Worked example: a 1080x1920 explainer card travels 240 px up and fades in. Token `enter`: 300 ms (9 frames at 30 fps), emphasized-decelerate, opacity 0 to 100% over the first 200 ms, scale 0.96 to 1.00, no overshoot. Exit: 200 ms (6 frames), emphasized-accelerate, fade in last 120 ms. The asymmetry (300 in, 200 out) is the point.

## Kinetic typography system
Static type rules live in `46-social-formats-typography-marketing.md`; caption timing in `05-captions.md`. This section is only about type that moves as the subject.
- Governing rule: animate the arrival and the departure, not the reading. Text that must be read holds still. **[Practitioner, consistent with cognitive-load research]** Moving text forces tracking plus reading, so it needs more time, not less.
- One phrase per screen, one focal word. Phrase length 3-6 words for social; longer copy belongs in captions or voiceover, not kinetic type.
- Reading budget: subtitles run about 160-180 words per minute; Netflix timed-text guidance is about 20 characters/second for adults and 42 characters/line. **[Established]** Working formula: `words x 0.4 s + entrance + 0.5 s stillness`; hold the finished screen still 0.5-1.0 s. Entrance and exit do not count as reading time.
- With voiceover, land each word on its spoken sound or 1-2 frames before it; landing after the sound reads as lag. Word-by-word reveal must keep earlier words visible or the viewer must rebuild the sentence from fragments.
- Entrance 6-10 frames punchy social, 12-20 frames calm brand, at 24 fps; scale frame counts by fps, keep milliseconds constant. Stagger 1-2 frames/letter, 2-4 frames/word. Overshoot 5-15% playful, 0-3% premium.
- Hierarchy in motion: one dominant element per frame; support text subordinate in size, weight, or opacity (40-60%). Same-size words force a search, and search time is stolen from reading time.
- Motion meaning: the movement should mirror the word (rise for "up", compress for "pressure", split for "break"). Random bounce on every word is decoration and dates quickly.
- Type at 1080p: body 48-64 px, line length 20-40 characters, line spacing 1.2-1.4, contrast at least 4.5:1 against its background plate. **[Established]** 4.5:1 is WCAG AA for normal text.
- Worked example: "views are not followers" (4 words). Entrance: words stagger 3 frames apart at 30 fps, each 8 frames, easeOutCubic, y +24 px to 0, opacity 0 to 100%. Budget: 4 x 0.4 + 0.3 entrance + 0.5 still = 2.4 s minimum slot. Focal word "followers" scales 1.00 to 1.08 over 150 ms after the phrase lands, accent colour, then holds. Exit: 6-frame fade, no slide, so the next phrase owns the movement.
- Failure test: mute the video, play at phone size, read every phrase aloud at natural speed. If you cannot finish before it leaves, the slot is too short regardless of how good it looks.

## Safe areas and lower thirds
- Broadcast: action safe 93%, title safe 90% (legacy title 80% still used by some stations). At 1920x1080, title margins are about 96 px sides, 54 px top/bottom. **[Established]** SMPTE/EBU practice.
- Vertical 1080x1920, intersection of Reels/TikTok/Shorts chrome: top 288 px, bottom 672 px (keep text above y=1248), left 120 px, right 192 px (300 px lower-right for action buttons); clear box about 768x960 px. **[Practitioner]** Platform chrome changes; re-verify against a current screenshot before a campaign, do not trust this number blindly.
- Lower third: role line 45-60% of name size, backing plate for contrast, inside title-safe, baseline 80-85% down frame in 16:9, identical position on every appearance. Stagger bar, name, role 3-6 frames apart. At 30 fps: enter 12-18 frames, hold 90-150 frames (read it aloud twice), exit 8-12 frames. Motion only at the ends; a lower third that drifts while being read is a defect.
- Animate into the safe area, not through it: an element that overshoots into platform chrome and settles back still flashes under buttons. Budget overshoot distance inside the clear box.

## Chart and data animation rules
- Data integrity first: animation must not distort perception. Bar length, area, and angle must encode the true value at every frame the viewer might read, especially the held final frame. **[Established]** Heer and Robertson (2007): transitions can significantly improve graphical perception, and can mislead when they violate data semantics.
- Object constancy: the same datum keeps identity across states (same colour, same label, continuous path). A morph that turns series A into series B because it looks smooth is a data lie.
- Staged reveal beats simultaneous interpolation: axes and labels first, then data, then highlight. One kind of change per phase (move, then resize, then recolour) is trackable; three at once is not. Note honestly: staging did not significantly help every chart type in the 2007 experiments, and stacked bars showed no animation advantage. **[Established]**
- No false-value overshoot: bars, counters, and gauges must not overshoot past the true value and settle back, because viewers read the peak. Use critically damped easing (no overshoot) for anything encoding quantity. This overrides the playful overshoot dial.
- Timing, UI scale: bar 500 ms with 50 ms stagger, line draw 1000 ms, pie 750 ms. Video scale: axes first, data builds over 2-4 s (bars stagger 0.1-0.25 s from the baseline, line left-to-right, pie clockwise from 12 o'clock, largest slice first), hold the built chart 3-5 s, highlight by dimming others to about 30% opacity, comparison move 1-2 s plus hold. Minimum chart scene about 5 s. **[Practitioner]**
- KPI counter: 1.5-2.0 s, easeOutCubic, tabular (monospaced) digits so width does not jitter, and the same eased progress value drives both the number and its bar so they can never disagree.
- Hero arrives last, in colour, with the longest run; supporting series in grey. Never animate the axis scale mid-build: a growing axis makes early bars look larger than they are.
- Worked example: 5 bars, values 12/19/7/25/16. Axes fade 300 ms. Bars grow from baseline, stagger 150 ms, each 600 ms easeOutCubic, no overshoot, value labels fade in during the last 150 ms of each bar. Total build about 1.5 s, hold 3 s, then hero bar (25) stays full colour, others dim to 30% over 300 ms while the takeaway line appears. Scene total about 5.3 s.

## Logo animation
- The idea comes from the mark itself: lines draw, circles roll, letters stack, a hidden shape resolves. A generic particle burst applied to any logo is not a logo animation, it is an effect with a logo in it. **[Practitioner]**
- Structure: anticipation (200-400 ms), build/reveal (400-800 ms for a sting, longer for a full reveal), settle (200-400 ms), hold. Full reveal envelope about 0.8-2.5 s for the motion itself; brand-film intros may run 3-6 s including hold; a social sting is 1-2 s total. Hold the settled mark at least 0.4 s, ideally 1-2 s, before any cut. **[Practitioner]** Sources disagree on intro length; the sting numbers are the ones that matter for short-form.
- Pattern timings: stroke draw-on 0.6-1.2 s per path, easeInOutCubic `cubic-bezier(0.65,0,0.35,1)`; mask-wipe reveal 0.5-0.9 s, easeOutQuint `(0.22,1,0.36,1)`; build-on per piece 0.4-0.6 s, stagger 60-100 ms; morph 0.6-1.0 s; final settle scale 1.04 to 1.00 over 120-200 ms.
- Lockup integrity: symbol leads, wordmark follows, both land in the exact approved relationship. Final frame must match the static logo pixel-for-pixel in proportion, colour, and spacing. Uniform scale, fade, translate, and mask are safe; non-uniform scale, skew, and squash on the final mark read as off-brand. Clearspace: keep a margin of about one cap-height clear of particles and overshoot.
- Deliverables: 16:9, 9:16, 1:1, transparent alpha version, light and dark backgrounds, a version without sound. Sound logo 1-3 s landing on the resolve beat, mixed quietly; silent autoplay means the animation must read with no audio.
- Mistake: animating brand colour away from spec mid-reveal, or revealing in a colour the brand never uses. Grey-to-brand is acceptable only as a deliberate, approved beat.

## Shape layers, masks, and track mattes
- Trim Paths: line draw-on (stroke on, fill off, End 0 to 100%). Repeater: radial copies at `360/copies` degrees, grids, echoes. Offset Paths: ripples and expanding rings. Wiggle Paths: organic wobble. Merge Paths: boolean add/subtract/intersect. Modifier order matters: the stack is evaluated top to bottom, so Repeater-then-Trim and Trim-then-Repeater are different animations. **[Established]** Adobe documentation.
- Mask cuts its own layer and moves with it; feather is symmetric (20 px feather = 10 px in + 10 px out); expansion moves the edge (choke -2 px removes colour fringe).
- Track matte is a separate layer: Alpha (show where matte is opaque), Alpha Inverted, Luma (white shows), Luma Inverted; grey in the matte is semi-transparent in the result.
- Decision rule: cutout moves with the content = mask. Cutout moves while content stays, or the cutout artwork is complex = track matte. Text reveal through a sliding rectangle is a track matte; a vignette that follows a face is a mask.
- Animate mask path points sparingly: every animated point is a future wobble. Prefer animating mask expansion, feather, or a parent null over hand-keyframing 12 path points.
- Shape animation hygiene: name shape groups by role (`bar`, `ring`, `check`), keep one shape layer per logical element so stagger and tokens stay manageable, and convert text to shapes only at delivery, never before timing is locked.

## Graph editor workflow
- Easy Ease (F9) sets speed 0 at the keyframe with 33.33% influence each side. **[Established]** Adobe documentation. It is a starting point, never the result; symmetric ease on every move is the default-template look.
- Value graph: vertical axis is the actual property value (px, degrees, %); slope is speed; overshoot is visible as the curve passing the target. Speed graph: vertical axis is rate of change (units/second); a peak is fast, zero is stopped. Temporal properties default to value graph, spatial (Position) to speed graph.
- Combined Position has no per-axis temporal handles in the value graph. Right-click Position, Separate Dimensions, to get independent X and Y curves: essential for a thrown arc (X near-linear, Y ease-in then ease-out) and for per-axis overshoot. Cost: you lose the single motion path with spatial handles, and copying keyframes between layers gets awkward. Decide before keyframing, not after.
- Workflow: 1) block keys with hold keyframes and approve timing; 2) apply Easy Ease; 3) open graph editor (Shift+F3), turn off Auto-Select Graph Type so you know which graph you are reading; 4) shape influence per recipe below; 5) check speed graph for unintended zero-speed dips mid-move (a dip to zero between keys reads as a hitch); 6) play at full speed, then frame-step the settle.
- Influence recipes **[Practitioner]**: appearing element, out-influence 10-20%, in-influence 80-90% (fast start, long gentle arrival); kinetic type out 20-40%, in 70-85%; snap/click 80% both sides; impact in about 85%, out about 0% (arrive fast, stop dead, then squash).
- Keyframe Velocity dialog is for matching an ease across layers numerically instead of eyeballing curves: copy incoming/outgoing speed and influence values between properties.
- Motion blur: exposure = `angle/360 x 1/fps`; 180 degrees is standard (1/48 s at 24 fps, 1/60 s at 30 fps), kinetic type 180-240 degrees, shutter phase -90 centres the blur for 180 degrees. Samples per frame 16-32 for kinetic type, 32 when text travels 1000 px or more in 3 frames. Blur off for charts, logos at rest, and small UI; hold frames must be tack sharp or text looks out of focus.

## Anticipation and follow-through in UI-style video
Explainer and product video borrows UI motion; the rules tighten because the viewer is reading, not watching a character.
- Anticipation shrinks: a button that dips 3-8% for 80-120 ms before a panel opens reads as cause and effect. A 200 ms wind-up before every panel reads as lag. Reserve full anticipation for the one hero reveal per scene.
- Follow-through becomes hierarchy: panel arrives first (300 ms), its title 50 ms later, body lines stagger 40-60 ms, call-to-action last with the only overshoot (3-5%). The eye is walked down the reading order by start times.
- Exit order reverses emphasis: secondary elements leave first or together, hero leaves last, so the final frame before the cut still shows what mattered.
- Interruptibility is a video illusion: in real UI a spring can be grabbed mid-flight; in rendered video it cannot, so never animate an element to a state the narration has already moved past. Sync the settle frame to the spoken word, not the start frame.
- Worked example: phone mockup slides up 400 px over 350 ms easeOutExpo; notification card inside starts 80 ms later, travels 40 px, 250 ms, overshoot 4%; badge pops at +180 ms, scale 0.6 to 1.0 in 180 ms easeOutBack, then holds. Total choreography under 700 ms, three layers, one overshoot.

## Code-driven animation: FFmpeg, CSS, Remotion-style
Concepts only; check current documentation before writing production code, APIs change between versions.
- **Frame-deterministic principle:** every visual value is a pure function of frame number (or time `t`), never of wall-clock playback. Same input, same frame, every render. This is what makes code animation testable and seekable.
- **Interpolation:** map an input range to an output range with an easing function and explicit clamping at both ends, so values cannot run past their targets before or after the move. Remotion-style: `interpolate(frame, [0, 20], [0, 1], {easing, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})`. **[Established]** Remotion documentation pattern.
- **Springs in code:** a spring driver outputs roughly 0 to 1 with physics overshoot; feed that driver into interpolation for position/scale. Delay by subtracting start frame (`frame - i * stagger`). High damping (for example 200 in Remotion units) gives no bounce; lower damping gives overshoot. Do not copy numeric presets between libraries: units differ.
- **CSS:** `transition` and `@keyframes` with `cubic-bezier()` tokens suit web previews and HTML overlays; animate `transform` and `opacity` only, because they avoid layout and paint cost. In frame-rendered video pipelines, CSS animations tied to real time are not frame-deterministic; drive values from the frame counter instead.
- **FFmpeg:** expressions evaluate per frame; `drawtext` with an `enable` expression shows text only in a time window, and x/y/alpha expressions can ease a title in (for example alpha ramping over 0.3 s with a clamped linear or `pow` curve). Overlay position expressions do the same for graphics. Keep expressions in a script file, test one frame at start/middle/end with frame extraction before a full render. Recipes: `16-ffmpeg-recipes.md`.
- **Stagger in code is arithmetic:** `start_i = base + i * step`, with step 40-80 ms for list items, 1-2 frames for letters. Cap total cascade time: 20 items at 80 ms is 1.6 s before the last item starts, which is too slow; compress step as count grows (`step = min(80, 600 / count)` ms). **[Heuristic]**
- **Seeded randomness:** wiggle and particle jitter must use a fixed seed per element, or every render differs and frame-accurate fixes become impossible. Same rule as expressions below.

## Expressions basics (After Effects)
- `wiggle(2,30)`: 2 times/second, plus-minus 30 units. `loopOut` modes: cycle, pingpong, offset, continue. `time*90` rotation = 90 degrees/second. `linear`/`ease` map an input range to an output range.
- Sine sway loops perfectly; wiggle does not. `seedRandom(index,true)` keeps randomness stable per layer. `valueAtTime(time-0.1)` makes a follower trail its leader by 0.1 s, which is follow-through as one line.
- `posterizeTime(12)` gives a stepped, on-twos feel inside a 24/30 fps comp. Inertial bounce after a keyframe: amplitude 0.05-0.10, frequency 3-4, decay 5-8. **[Practitioner]**
- One slider control driving many layers (a "progress" 0-100) beats 30 hand-timed keyframes: retiming becomes one curve edit. This is the graph-editor equivalent of a motion token.

## Accessibility: motion and flash limits
- **[Established]** WCAG 2.3.1 (Level A): nothing may flash more than 3 times in any one-second period, unless below the general flash and red flash thresholds. A general flash is a pair of opposing relative-luminance changes of 10% or more where the darker state is below 0.80; the area threshold is 25% of a 10-degree visual field (about a 341x256 px rectangle at 1024x768). Saturated red flashes have a stricter threshold.
- Practical rule for video: design to zero strobing. Beat-synced full-frame flashes, invert pulses, and rapid zoom pulses are the usual offenders. If an effect might approach the threshold, test with a flash-analysis tool (PEAT/Harding class), do not eyeball it. `prefers-reduced-motion` does not excuse a flash violation; 2.3.1 applies to everyone.
- **[Established]** WCAG 2.2.2 (Level A): auto-starting moving content lasting over 5 seconds alongside other content needs pause/stop/hide in interactive contexts. In rendered video the equivalent duty is: no endless looping background motion behind reading material.
- **[Established]** WCAG 2.3.3 (Level AAA) and Apple HIG: interaction-triggered motion animation should be disableable unless essential; honour `prefers-reduced-motion` by replacing slides/zooms/parallax with fades, tightening springs to zero bounce, and stopping auto-playing loops. Opacity/colour change is not "motion animation" in the WCAG definition; large scaling and panning are the vestibular triggers MDN names.
- For short-form video there is no viewer setting to honour, so bake restraint in: avoid full-screen rotation, continuous zoom over 10 s, and parallax behind captions. Provide the information in a held frame, not only mid-motion, so a paused frame still communicates.
- Contrast and size floors from the kinetic type section (4.5:1, 48-64 px at 1080p) are accessibility rules, not style preferences.

## Step-by-step: build any motion-graphics beat
1. Write the beat in one sentence ("the price drops from 999 to 499") and name the hero element. If the sentence has two verbs, it is two beats.
2. Block timing with hold keyframes or still frames; check reading budget and safe area before any easing exists.
3. Assign tokens: duration and easing per element from the project token table; mark the single overshoot allowed in the beat.
4. Animate primary motion only; play it. Add secondary action and follow-through only if the primary already reads.
5. Stagger groups by reading order; cap total cascade under about 600 ms.
6. Shape curves in the graph editor using the influence recipes; check the speed graph for zero-speed hitches.
7. Add motion blur last, only where travel is fast; verify hold frames are sharp.
8. Judge muted, phone-size, at full speed, then frame-step the settle and the final held frame against the static design.
9. Flash check: count luminance reversals per second in the busiest second; redesign anything approaching 3.

## Common mistakes and rejected myths
- **Myth: "More bounce equals more energy."** Rejected: energy comes from timing contrast (fast move, real hold). Bounce on everything reads as a children's template and destroys premium positioning.
- **Myth: "60 fps makes animation better."** Rejected: frame rate is not quality. Interpolated character motion at 60 fps looks weightless; well-spaced 24/30 fps with correct easing beats badly spaced 60. Match comp fps to delivery before keyframing.
- **Myth: "Ease everything the same way."** Rejected: identical symmetric easing on enter, exit, and reposition removes cause and effect. Direction determines curve.
- **Myth: "Text must keep moving to hold attention."** Rejected: unreadable moving text holds no one. Attention comes from the next idea arriving on time.
- **Mistake:** animating from scale 0. Elements growing from nothing look like pop-ups; start at 0.92-0.97 scale with fade for UI, reserve 0 for deliberate pops (badge, sticker).
- **Mistake:** overshoot into safe-area chrome, counters overshooting true values, axis rescaling mid-chart, logo landing off-lockup, lower third drifting while read.
- **Mistake:** stagger so long the last item arrives after narration moved on. Cascade total is part of the reading budget.
- **Mistake:** motion blur on held text, and blur samples too low on fast travel, which strobes instead of smearing.
- **Mistake:** copying duration numbers from a UI guideline into a 2.5 s social sting without rechecking scale; context (interactive vs watched) changes the right number.

## Advanced techniques
- **Choreography across cuts:** match element position and velocity across a cut so motion continues through the edit (graphic match cut). The outgoing element's last-frame velocity becomes the incoming element's first-frame velocity.
- **Velocity-matched handoff:** when one element transforms into another (dot to bar, icon to panel), match speed at the handoff frame; a speed discontinuity reads as a different object, breaking object constancy.
- **Offset easing per property:** opacity completes at 60-70% of the move while position finishes at 100%, so the element is fully visible before it lands. Reverse on exit: position leaves, opacity trails.
- **Anticipation by camera instead of object:** a 2-4% scale-down of the whole frame over 120 ms before a reveal gives anticipation without distorting the hero.
- **Procedural systems:** one progress slider or code driver feeding position, opacity, chart value, and counter guarantees synchronisation that hand keyframes drift away from. Prefer systems when the same beat repeats with different data.
- **Loop design:** a seamless loop needs identical first and last frames in position, velocity, and blur. Design the cycle duration first (1.5-4 s for idle logo/icon loops), then fit motion inside it.
- **Sound-led timing:** place settle frames on audio transients, not start frames; the ear marks the landing. Keep one accent per beat or the mix turns to percussion. See `34-sound-editing.md`.

## Worked example: one 3-second beat, frame by frame (30 fps)
Beat: "the price drops from 999 to 499." Hero: the new price. Tokens: enter 300 ms, exit 200 ms, hero overshoot 4%.
- Frames 0-9 (0-300 ms): old price card enters, y +24 px to 0, opacity 0 to 100% by frame 6, emphasized-decelerate. Nothing else moves; staging is clean.
- Frames 10-24 (333-800 ms): full hold. Viewer reads "999" and registers it as the before-state. Cutting this hold is the usual error.
- Frames 25-30 (833-1000 ms): anticipation. Card dips 3% scale over 6 frames; a strike line draws across "999" with Trim Paths, End 0 to 100%, easeInOutCubic.
- Frames 31-39 (1033-1300 ms): new price "499" enters below, 9 frames, easeOutBack overshoot 4%, accent colour; old price dims to 45% opacity and scales to 0.94, follow-through delayed 3 frames behind the hero.
- Frames 40-75 (1333-2500 ms): hold with zero motion. The comparison, not the animation, is the content now.
- Frames 76-81 (2533-2700 ms): exit, secondary text first, hero last, 6 frames emphasized-accelerate, fade in the final 4 frames.
- Check: one overshoot, one anticipation, holds total about 1.65 s of the 2.7 s beat, settle lands before narration says "four ninety-nine" ends.

## Frame rates
12 fps / on twos: hand-drawn feel. 24 fps: film/cinematic. 25 fps: PAL broadcast. 30 fps: default web/social/explainer. 60 fps: games, UI capture, sports. Match comp fps to delivery before keyframing; keep durations in milliseconds and recalculate frames when fps changes. Social vertical default: 30 fps, 1080x1920.

## Assignment: prove it, with pass criteria
Build one 6-8 s vertical piece containing: a 4-word kinetic phrase, a 5-bar chart, and a logo sting, using a written token table.
- Pass: token table exists and every duration/easing in the piece comes from it; no unique one-off values.
- Pass: kinetic phrase slot meets `words x 0.4 + entrance + 0.5` seconds and holds still at least 0.5 s; readable muted at phone size.
- Pass: chart bars never overshoot true values, axis never rescales, built chart holds at least 3 s, hero dimming applied.
- Pass: logo lands on exact lockup, holds at least 0.4 s, sting total 2 s or under, no non-uniform scale on the final mark.
- Pass: all text inside the 768x960 clear box including overshoot frames; contrast at least 4.5:1.
- Pass: no second contains more than 3 luminance flashes; no strobe effects present.
- Pass: exactly one overshoot per beat; secondary actions under 50% primary amplitude.
- Fail and redo if: any element stops on the same frame as its parent, hold frames are blurred, or the final frame of any beat differs from its approved static design.

## References
- Thomas, F. and Johnston, O. (1981) *The Illusion of Life: Disney Animation*. Source of the 12 principles.
- Heer, J. and Robertson, G. (2007) "Animated Transitions in Statistical Data Graphics", *IEEE Transactions on Visualization and Computer Graphics* 13(6). Object constancy, staging, data-semantics warnings.
- W3C WCAG 2.2: SC 2.2.2 Pause Stop Hide, SC 2.3.1 Three Flashes or Below Threshold, SC 2.3.3 Animation from Interactions, and Understanding documents.
- MDN Web Docs: `prefers-reduced-motion` media feature.
- Apple Human Interface Guidelines: Motion; Accessibility (Reduce Motion).
- Google Material Design 3: motion tokens, easing and duration scales, motion physics/springs.
- Adobe After Effects Help: animation basics, graph editor (value/speed), Separate Dimensions, shape layers, masks and track mattes, expressions.
- Remotion documentation: `interpolate()`, `spring()`, `Easing` (frame-deterministic model).
- Netflix timed-text style guidance; BBC subtitle guidelines (reading speed context).
- SMPTE/EBU safe-area practice for action/title safe.

## Confidence
- **Knows:** the 12 principles and their graphics translations; token-based duration/easing systems; graph editor value vs speed distinction; WCAG flash thresholds; object constancy and no-false-overshoot chart rules. These are documented above with sources.
- **Can execute:** kinetic type slots from a reading budget, lower thirds, bar/line/pie builds, logo sting structure, shape/mask/track-matte choices, code-driven interpolation with clamping and stagger arithmetic.
- **Tested:** template motion graphics with easing and pop/settle timing in rendered short-form pieces; caption-adjacent kinetic type holds. Not yet tested: character animation, hand-drawn on-twos work, broadcast safe-area delivery, flash-analyser tooling on a finished piece, and logo animation for a real brand lockup.
- **Unverified flags:** platform safe-area pixel values change with app chrome and must be rechecked per campaign; practitioner duration ranges (logo, chart video scale, influence recipes) are craft consensus, not measured optima; spring numeric presets do not transfer between libraries.
