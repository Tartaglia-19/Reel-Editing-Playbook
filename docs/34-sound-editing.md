# Sound Editing

Stage 4 bulk study, 2027-01-01. Confidence: loudness/sync/beat tested; dialogue editing, Foley and design theory documented, untested.

## Dialogue editing
Order: choose/comp take, cut fluffs with handles, fix plosives/clicks, reduce breaths, de-ess, high-pass, light compression, noise reduction only if still needed. Edit first, process second; compression raises breaths and room.
Room tone: record 30-60s per setup, lay under whole scene, fill every gap; dead silence reads as a hole. Handles 100-200ms, audio crossfade 2-10ms. Mic 15-30cm, slightly off-axis, pop filter.
Breaths: never delete all (robotic). Reduce inside-sentence breaths 6-12dB, keep before new idea/emotion, leave 100-200ms if trimming; benchmark about -20dB relative to dialogue peak.
Plosives: cut first 20-40ms of word plus crossfade, or dip 4-8dB over ~30ms, or clip-level high-pass 100-150Hz on that syllable. Mouth clicks live 4-10kHz, dip 10-15dB over 10-20ms.
De-essing: band 4-10kHz (men 3-6, women 5-8, centre 5-7; sweep to find), reduction 2-6dB on loudest esses only, more = lisp. Re-check after presence EQ and compression. Never static treble cut.
Hum: 50Hz India/most world, notch fundamental plus harmonics narrow Q only at confirmed frequency.

## Voice EQ bands
Cut narrow, boost wide, most moves plus-minus 1-4dB.
High-pass 80-120Hz most voices (deep male 60-90, female 120-150), 12dB/oct. Fundamentals/body 90-250Hz. Mud 200-500Hz wide cut 2-4dB Q1-2 around 300Hz, most common vocal move. Boxiness 400-900 narrow cut. Nasal 800Hz-1.5kHz. Presence/intelligibility 2-5kHz broad boost 1-3dB, overdone = harsh 2.5-6kHz. Sibilance 5-10kHz de-esser not EQ. Air shelf from 10-12kHz +1-3dB, raises hiss, audition noisiest section.

## Compression (dialogue)
Ratio 2:1-4:1, start 3:1. Threshold relative: typical -20 to -10dBFS, only louder syllables cross. Gain reduction 3-6dB loudest phrases; over ~6dB one stage alters voice. Attack 5-30ms (10-20 sweet spot; under ~3ms dulls consonants), release 40-200ms start 100 (too short pumps, too long holds next word down), soft knee 6-12dB. Clip-gain rides before compressor; makeup gain A/B at matched loudness. Serial: fast peak-catcher plus slow leveller. Prefer room tone and rides over hard gate.

## Noise reduction limits
Steady noise only; profile 0.5-2s pure noise. Safe voice reduction up to 12dB, 6-9 often enough; two light passes beat one heavy. Over-reduction: watery/musical artifacts, thin voice, smeared sibilants, vanished word endings. De-reverb 3-8dB acceptable. If over ~10dB needed, re-record closer. Targets: pause floor under -55dBFS speech, under -60 music, before compression. Work 48kHz/24-bit for video.

## Foley and ambience
Foley three passes recorded separately: feet (character x surface, most labour), cloth/movement, props/specifics. Layer 3-5 sounds (footfall + thud + crunch + tail); sit under dialogue, peaks -20 to -12dBFS, match room reverb/EQ or it sounds pasted.
Ambience three strata: bed (continuous, stereo, -24 to -18dBFS, high-pass 40-80Hz), details (2-3 repeating layers), events (single placed sounds between lines). Felt not noticed; mute test should make scene dead, not dialogue clearer. Duck 2-4dB under dialogue. Walla must be unintelligible: 3+ voices, low-pass 3-5kHz, 10-20dB below main dialogue.

## Bridges, J/L cuts, transition FX
J-cut audio leads picture, L-cut audio lingers; offsets dialogue frames to 1-2s, scene transitions 0.5-3s. Assemble straight cuts first, then split.
Whoosh: filtered noise sweep, 0.3-1.2s, lead 4-10 frames, peak on cut, high-pass 150-250Hz, never every cut.
Riser: ends exactly on event; 1-8s video, 2-4s Shorts; layers tonal sweep +12 to +24 semitones, noise sweep 200Hz to 8-10kHz, rhythmic roll; one-beat dropout before hit multiplies impact.
Impact: transient on exact frame; layers sub 40-80Hz sine drop, body 200-500Hz, transient over 3kHz; tail reverb 3-6s high-passed 200Hz; sub mono centred.

## Stereo and mono
Mid/side: centre vocal/kick/bass/snare mid only. Correlation healthy average +0.3 to +0.9; sustained under 0 cancels in mono. Keep lows mono under ~100-120Hz; widen mids/highs side boost +1.5 to +3dB 2-12kHz. Haas delay comb-filters in mono. Test mono button, phone, Bluetooth.

## Loudness and true peak
LUFS integrated, gated, BS.1770. Normalization gain = target minus measured; louder than target gains nothing.
Targets: Spotify/YouTube/Instagram/TikTok about -14 LUFS (Instagram/TikTok unpublished, measured consensus), Apple Music/podcasts -16, EBU R128 -23 plus-minus 0.5, ATSC -24, Netflix -27 dialogue-gated, Atmos music -18. Short-form practical -14 LUFS, -1dBTP, 48kHz stereo; music duck 12-18dB under dialogue.
True peak: inter-sample peak via 4x oversampling, always at least sample peak; lossy codecs add 0.8-1.5dB overshoot. Ceiling -1dBTP standard, -2 for loud masters/Netflix/heavy bass. True-peak limiter last; re-measure after AAC encode.

## Music editing
Beat = 60/BPM seconds, bar 4/4 = 240/BPM (120 BPM beat 0.5s bar 2s). Hierarchy: phrase 4/8 bars scene change, bar shot change, beat flash/pop, half-beat accent. Cutting every beat whole video exhausts. Shorten by removing whole phrases from middle, keep real intro/ending, cut on downbeat, crossfade 10-50ms. Backtime ending to last frame. Cut 1-2 frames before beat often feels on-beat.

## Reverb
RT60 = decay 60dB; decay is not wet level. Pre-delay 10-40ms keeps vocal upfront. EQ return high-pass 150-300Hz, low-pass 6-10kHz.
Room 0.3-1.5s, plate 0.5-4s (vocal 1.0-2.5), spring 0.5-3s, hall 1.5-3.5s, cathedral 4-10s effect only, convolution most realistic. Fast arrangements hall under 2s or duck tail. Setup: short room ~0.8s glue, plate 1.5-2s vocal, long hall 2.5s+ moments.

Sources: dialogue editing and Foley references; vocal EQ/compression guides; iZotope RX noise-reduction practice; BS.1770/EBU R128 loudness; platform loudness measurements 2026.
