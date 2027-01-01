# Transitions & Effects

Hard cuts carry no visual tax. Reach for effects only at real scene changes.

| Type | When | Duration | FFmpeg |
|---|---|---|---|
| Straight cut | Default, 90% of cuts | 0 frames | concat demuxer |
| Whip pan | Hook, high energy | 4 frames | `xfade=transition=slideleft:duration=0.133` |
| B-roll crossfade | B-roll in/out only | 2 frames | `xfade=transition=fade:duration=0.066` |
| Flash cut | Shock reveal | 1 frame white | `fade=t=in:st=T:d=0.033:color=white` |
| Morph dissolve | Rare | 8–12 frames | `xfade=transition=dissolve:duration=0.33` |

## Emphasis zoom
Punch in 8–12% over 4 frames on a stressed keyword, hold 15–20 frames, release in 3:
```bash
zoompan=z='if(lte(on,4),1+0.025*on,if(lte(on,24),1.10,1.10-0.033*(on-24)))':d=27:s=1080x1920
```

## Glow / bloom (dreamy reel look)
Split the frame, blur one copy (`gblur` sigma 25–35), screen-blend at 0.15–0.20 opacity.

## Chromatic aberration
- Subtle cinematic: `rgbashift=rh=3:bv=3:gh=-2`
- Strong glitch: `rgbashift=rh=10:bv=10:gh=-8`

## Speed ramps
Slow to half speed on the emotional beat, snap back on the beat. Smooth curves, never abrupt jumps. Never speed up AI-generated footage.
