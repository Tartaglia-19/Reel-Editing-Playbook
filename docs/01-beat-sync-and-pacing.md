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

## Worked example: 134 BPM track
- Beat = 60/134 = 0.448s; bar (4 beats) = 1.791s.
- Cut every bar for a music-video feel; every 2 beats (0.896s) for high energy; every 2 bars (3.582s) for calm mood.
- 8 bars = 14.33s — a clean reel length that loops on the bar line.

## Shot-length data
- Hook shot: 0.5–2s. Development: 2–3s. Payoff: 0.5–1s cuts.
- Emotional concepts: keep total ≤12s for cold audiences; specific hook in first 2s or skip rate explodes.
- Retention benchmark: strong reels hold ~54% at 3s; failed ones ~28%.
- Sends/reach 1–2% is strong; 3%+ is viral territory. Shares drive non-follower distribution.

## Caption/hashtag data (from a real account audit, anonymised)
- Captions of 1–40 characters outperform long captions (~1.31× in large samples).
- Hashtags: 1–2 tags ~1.07×, 3–5 ~1.05×, 6–10 ~0.81×. Cap at 5, niche-specific (topic/people/song), never generic piles.
- Theme medians matter: family/friends/office relatable themes beat aesthetic/yearning medians by 2–4× on the same account.
