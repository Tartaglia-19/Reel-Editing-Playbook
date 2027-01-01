# 23 · Instagram Edits App + Trending Audio/Effects/Transitions

> Researched 2027-01-01. Edits app state as of Nov–Dec 2026 updates; trending audio as of 28 Dec 2026–1 Jan 2027. Audio trends decay in days — verify the ↗ arrow in-app before using.

## Edits app (Meta's free editor, iOS/Android, since 22 Apr 2025)

Five tabs: **Ideas** (sticky notes, saved reels/sounds/collections), **Inspiration** (trend feed, "Use template"), **Projects**, **Camera**, **Insights** (7/30-day numbers, per-reel skip rate, comment summaries — check skip rate first, it is the hook verdict).

### Exact iPhone steps

**Keyframes (zoom/position on clips, text, overlays, cutouts)**
1. Select clip/text/overlay → move playhead to animation start → tap diamond-with-plus (add keyframe).
2. Move playhead to end → pinch to zoom / drag to reposition → second keyframe auto-creates.
3. Slow push-in on a still: keyframe at start 100%, end 110–115% over full clip. Keep move ≤15% or it looks like a zoom effect, not cinema.

**Auto captions**
1. Mute any clip whose audio should not be captioned (select clip → Volume → 0).
2. Deselect all → tap **CC Captions → Add captions** (generates in background since Nov 2026, keep editing).
3. Fix names/slang by tapping words. Restyle: font, colour, position; save style as preset for next reel.
4. Bilingual captions still on Meta's roadmap — not shipped yet. Hindi+English mixed speech will need manual fixes.

**Green screen / cutout**
- While recording: Camera → Green screen → Change background → pick photo/video → pinch to frame subject and background separately.
- After recording: select clip → **Cutout** → background removed → place subject over any layer below.

**Teleprompter**
Camera → Teleprompter → paste script → set scroll speed + text size → drag/resize box near the lens so eyes stay on camera. Best for 10–15s spoken hooks.

**Camera**
Quality corner setting: HD/2K/4K, 30/60fps. Record speed 0.3x/0.5x/1x/3x. Add audio before filming and it plays while recording (lip-sync/dance). Screen-light mode brightens display as face light.

**Audio**
Audio tab → licensed + royalty-free library, SFX, voice effects. Voiceover button records straight onto timeline. **Volume Ducking** ON = music auto-dips under speech. Audio enhance = noise reduction + levelling for phone-recorded voice.

**Effects**
- Object/person-targeted AI effects: **Scribble, Outline, Glitter**, object blur, outfit tagging.
- **Restyle** = AI look transform, ~90s render, check for Meta AI watermark before publishing; AI-info label required on post.
- Regular: flicker, blur/pixelate, camera pan, cinema zoom, shake, reverse, speed slider. Speed curves still roadmap — no curve editor yet, use FFmpeg/CapCut for velocity ramps.
- Nov 2026: new filters + **LUT import (.cube) via Labs** for log footage.

**Export**
Tap quality next to Export → **2K 30fps SDR** is enough for most reels (Instagram recompresses); 4K only if source is 4K and detailed. 24/30/60fps, SDR/HDR selectable. No watermark. Wait for AI effects to finish rendering or they will be missing from export. Share direct to Instagram/Facebook or save to camera roll.

**Missing / use another tool:** bilingual captions, advanced colour, speed curves, complex keyframed templates (all roadmap). For velocity ramps and precise easing, FFmpeg pipeline (guides 03/16/22) still wins.

## Trending audio (28 Dec 2026 – 1 Jan 2027)

Global (multiple trend reports agree):
- **I'm With You** — Avril Lavigne (emotional/mood)
- **Coming Up Roses** — Harry Styles (recap, 150k+ reels late Nov, decaying after New Year)
- **vintage vuitton** — earfzilla (photo recap zoom-out)
- **Human Nature** — Michael Jackson (~234k reels, night-city/mood, survives into January)
- **Time** — Pink Floyd (same-sun/time-pass formats)
- **Back in Black** — AC/DC (before/after hard cut)
- **Let Me Think About It (Club Mix)** — Fedde Le Grand & Ida Corr (languages/format lists)
- **Don't Know What to Call It** — Kevin Gates ("What's it like being married to a…?" profession reveal)
- **Mambo No. 5** — Lou Bega; **December Magic / Snowman (Slowed)** — seasonal, dead after 31 Dec
- **Kangana Tera Ni** — Abeer Arora (rising in Virlo 1 Jan data, India-relevant)
- Card-tap sound (~12k reels, payment/relatable formats)

India party/New Year layer (YouTube/party mixes, reel use varies): Shararat, Aaj Ki Raat, Aayi Nai, Ramba Ho, Tauba Tauba, Ashke (Karan Aujla, dhol mixes), Dhurandhar title track, Saiyaara/Sahiba (romantic), Alfaaz. Treat as seasonal — verify ↗ in the audio picker; licensed tracks may be unavailable on business accounts (creator account is fine).

Rule: pick audio with the ↗ climbing arrow and <50k reels if you want early-trend lift; >500k means saturated, format must carry it.

## Trending transitions + how to replicate

Five mechanics cover almost everything: fast camera move, object passes lens, identical shape match, repeated body position, generated bridge frame.

| Transition | Recipe | Edits app | FFmpeg |
|---|---|---|---|
| Whip pan | End A panning fast, start B same direction/speed, cut mid-blur, whoosh on cut. Blur section 0.3–0.5s | Shoot the pan in-camera; trim to peak blur; add whoosh SFX | `xfade=transition=slideleft:duration=0.13` + `tblend`/motion blur, 4 frames |
| Speed ramp | 100→400% over last 8 frames of A, cut, 400→100% first 8 frames of B. Shoot 60fps | Speed slider only (no curves) — approximate with split + stepped speeds | `setpts` with time-varying factor or segment concat with atempo-matched audio |
| Object/hand wipe | Palm/object covers lens fully, hold 3 frames, cut to B uncovering | Shoot it; cut on full-cover frame | Hard cut at cover frame; no filter needed |
| Match cut | Same shape/position/framing across two shots | Alignment guides for text/stickers; overlay B at 50% opacity to match, then remove | `overlay` ghost frame to align, then hard cut |
| Zoom punch | Scale 100→112% in 4 frames on beat, hold, release | Keyframes: two diamonds 4 frames apart | `zoompan`/`scale+crop` eased (guide 22 curves) |
| Morph/glitch | Warp blend or RGB split; keep <1s, hide behind motion blur | Restyle/AI animation for morph; flicker effect for glitch | `rgbashift`, `xfade=fade` short, datamosh via frame repeat |
| Flash cut | 1-frame white on beat drop | White overlay 1 frame / flicker effect | `fade` 1 frame or white `color` segment 0.033s |

Timing rules: one visual event every 1.5–3s; fastest transition saved for payoff, not opening; transition expresses a change (place=whip, outfit=wipe, time=ramp, idea=morph). Lock exposure/WB and frame rate across a transition pair or morphs go muddy. Shutter ≈ 2× fps for natural blur.

## Sources
Primal Video Edits tutorial 2026; ReachLee Edits guide (Dec 2026); The Influencer Program Edits guide + trending audio 30 Dec 2026; CreatorDB trending audio 30 Dec 2026; Virlo trending songs 1 Jan 2027; Buffer/Later/InMagic Dec 2026 trend reports; Domer transition guides; NapoleonCat Jan 2027 trends.
