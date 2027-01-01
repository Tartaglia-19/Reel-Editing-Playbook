# Beat Sync & Pacing

Beat sync is the single biggest difference between an edit that feels professional and one that feels random.

## Detect real beats
- With an audio file: use `librosa.beat.beat_track` to get actual beat/onset times.
- Snap cuts, captions, and SFX to the nearest beat or downbeat, frame-rounded, shifting at most 0.15s.
- Without audio (licensed track added in-app): cut on the BPM grid. One bar = `240 / BPM` seconds. State the grid assumption.

## Pacing is rhythm, not a rule
- Calm/setup sections: 2–3 seconds per shot.
- Payoff montage: cuts as fast as 0.5 seconds.
- Save the biggest visual moment for the drop.
- Cut on motion or gesture, about half a second before the action completes — the viewer's brain finishes the movement.
- Kill dead air aggressively; 200ms trimmed from 20 clips returns 4 seconds.

## Zoom pulse (use sparingly)
```bash
zoompan=z='1+0.05*abs(sin(PI*t*2))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30
```
