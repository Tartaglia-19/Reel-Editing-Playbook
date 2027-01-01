# Colour Grading

Grade by emotion, not by preset name. Apply LUTs at 40–70% strength.

| Beat | Look | FFmpeg tune |
|---|---|---|
| Menace / problem | Dark teal cinematic | `eq=contrast=1.15:saturation=0.85,colorbalance=bs=0.1:rm=-0.05` |
| Nostalgia / origin | Warm fade | `eq=gamma_r=1.05:gamma_b=0.95:saturation=0.92` |
| Shock / reveal | High-contrast punch | `eq=contrast=1.35:saturation=1.15:brightness=0.02` |
| Win / aspiration | Golden glow | `eq=gamma_r=1.08:saturation=1.1:brightness=0.04` |
| Technical / data | Clean neutral | `eq=saturation=0.95` |

- Match scenes before styling: exposure and white balance first, look second.
- Add light film grain (`noise=alls=6:allf=t`) and a vignette for a finished feel.
- 3D LUT files: `lut3d=file=grade.cube`.
