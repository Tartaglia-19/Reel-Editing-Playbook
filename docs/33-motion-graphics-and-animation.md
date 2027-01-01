# Motion Graphics and the 12 Animation Principles

Stage 4 bulk study, 2027-01-01. Confidence: theory documented; template motion graphics tested (easing/pops), character animation untested.

Origin: Disney 1930s, Thomas and Johnston, The Illusion of Life (1981). In motion graphics the character is a logo, type, icon, card or chart element.

## The 12 principles, applied with numbers
1. Squash and stretch: volume constant. 2D scaleX x scaleY approx 1 (height 0.80, width 1.25); 3D other axes 1/sqrt(k). Impact squash [1.20, 0.80] for 2-4 frames, anchor at contact point. Realistic 5-15% deformation, cartoony 20-50%, premium/rigid 0-5%. Stretch before impact, squash on contact, stretch rebound, round at apex.
2. Anticipation: move 10-20% of main travel opposite direction, 100-200ms before; ratio about 1:3 anticipation to action frames. UI dip 3-8%. Interactive elements: none or under 50ms, else input lag.
3. Staging: one clear idea per beat, silhouette test, dim non-hero to 40-60% opacity, hero enters 100-200ms after support. Two equal simultaneous moves stage neither.
4. Straight ahead vs pose-to-pose: pose-to-pose default (keys, breakdowns, in-betweens); straight-ahead for flame/cloth/particles. Block timing in hold keyframes before polishing easing.
5. Follow-through and overlap: children trail parent 50-150ms, stop 100-200ms later, delay grows with distance from root. Stagger 2-4f/word, 1-2f/letter, 3-6f lower-third element. Settle overshoot 3-10% product/UI.
6. Slow in and out (ease): enter ease-out, exit ease-in shorter, reposition ease-in-out. easeOutCubic cubic-bezier(0.33,1,0.68,1) default; easeOutExpo (0.16,1,0.3,1) hero; easeOutBack (0.34,1.56,0.64,1) overshoot. Linear only rotation/progress/conveyor.
7. Arcs: natural motion curves; straight line reads mechanical except machines/UI/data. Even 10-30px arc on 400px move kills robotic feel. Motion path dot spacing shows speed.
8. Secondary action: 30-50% of primary amplitude, 50-100ms later, different easing. If viewer watches secondary, cut it.
9. Timing and spacing: timing = frame count, spacing = distance per frame. At 24fps 1-2f instant, 4-6f snappy, 8-12f normal, 16-24f slow/heavy. Light elements 100-250ms, heavy 400-800ms; card 200-350ms, modal enter 300-400 exit 200-250, dramatic reveal 600-1200ms. Entrances 30-50% longer than exits. Double distance about 1.3x time, not 2x.
10. Exaggeration: push one attribute per beat until idea reads, stop before believability breaks. Overshoot dial: premium 0%, corporate 0-3%, playful 10-20%, energetic 15-30%.
11. Solid drawing: consistent volume/light/shadow, physically sensible anchors, avoid twinning (perfect symmetry reads computer-generated).
12. Appeal: clear shapes, big/medium/small hierarchy, asymmetry, personality in timing. Test at thumbnail size, silhouette, 0.5s glance.

## Kinetic typography
Motion means what the word means; one phrase per screen, one focal word. Reading: subtitles 160-180 wpm; Netflix 20 chars/sec adults, 42 chars/line. Formula words x 0.4s + entrance + 0.5s stillness; phrase 3-6 words; hold finished screen 0.5-1s still; with voice, word on its sound or 1-2f before. Entrance 6-10f punchy social, 12-20f calm brand at 24fps; stagger 1-2f/letter, 2-4f/word; overshoot 5-15%. Type at 1080p: body 48-64px, line 20-40 chars, spacing 1.2-1.4, contrast at least 4.5:1. No flashing over 3x/second.

## Safe areas and lower thirds
Broadcast: action safe 93%, title safe 90% (legacy title 80% still used by some stations). 1920x1080 title margins 96px sides, 54px top/bottom.
Vertical 1080x1920 intersection of Reels/TikTok/Shorts: top 288px, bottom 672px (text above y=1248), left 120, right 192 (300 lower-right buttons); clear box about 768x960.
Lower third: role 45-60% of name size, backing plate, inside title-safe, baseline 80-85% down (16:9), same position every appearance. Stagger bar, name, role 3-6f apart. At 30fps enter 12-18f, hold 90-150f (read aloud twice), exit 8-12f. Motion only at ends.

## Infographic animation
Data integrity first: animation must not distort perception; object constancy across transitions; staged reveal. UI scale: bar 500ms stagger 50ms, line 1000ms, pie 750ms. Video scale: axes first, data builds 2-4s (bars stagger 0.1-0.25s from baseline, line left-to-right, pie clockwise from 12 o'clock largest first), hold built chart 3-5s, highlight others dim to ~30%, comparison 1-2s + hold, KPI counter 1.5-2s easeOutCubic with tabular digits, same eased progress drives bar and number. Minimum chart scene about 5s. Hero arrives last, in colour, longer run.

## Shape layers, masks, track mattes
Trim Paths line draw-on (stroke on, fill off, End 0 to 100); Repeater radial 360/copies, grids, echoes; Offset Paths ripples; Wiggle Paths organic; Merge Paths booleans. Modifier order matters.
Mask cuts its own layer and moves with it; feather symmetric (20px = 10 in + 10 out); expansion moves edge (choke -2px removes fringe). Track matte is a separate layer: Alpha (opaque where matte opaque), Alpha Inverted, Luma (white shows), Luma Inverted; grey is semi-transparent. Cutout moves with content = mask; cutout moves while content stays, or complex artwork = track matte.

## Expressions basics (After Effects)
wiggle(2,30) 2x/sec plus-minus 30 units; loopOut cycle/pingpong/offset/continue; time*90 rotation 90 deg/sec; linear/ease range mapping; sine sway loops, wiggle does not; seedRandom(index,true) stable per layer; valueAtTime(time-0.1) follow leader 0.1s late; posterizeTime(12) stepped feel. Inertial bounce amp 0.05-0.10, freq 3-4, decay 5-8. One slider control drives many layers.

## Graph editor and motion blur
Easy Ease default speed 0 at key, influence 33.33% each side: a starting point, never the result. Speed graph shows rate, cannot show overshoot on combined Position; value graph shows actual value and overshoot, needs Separate Dimensions for per-axis overshoot. Recipes: appearing out-influence 10-20%, in 80-90%; kinetic type out 20-40 in 70-85; snap 80% both; impact in ~85 out ~0.
Motion blur: exposure = angle/360 x 1/fps; 180 degree standard (1/48 at 24, 1/60 at 30), kinetic type 180-240, phase -90 centres blur for 180. Samples per frame 16-32 kinetic type, 32 when text travels 1000px+ in 3f. Off for charts, logos at rest, small UI; hold frames tack sharp.

## Frame rates
12fps/on twos hand-drawn; 24 film/cinematic; 25 PAL broadcast; 30 default web/social/explainer; 60 games/UI/sports (interpolated character animation to 60 looks weightless). Match comp fps to delivery before keyframing; keep seconds, recalculate frames. Social vertical 30fps safe default.

Sources: Thomas and Johnston; Pluralsight and animation-principle references; BBC/Netflix timed-text standards; SMPTE/EBU safe areas; Adobe shape/mask/expression docs; easing libraries.
