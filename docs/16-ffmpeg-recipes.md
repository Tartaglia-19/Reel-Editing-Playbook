# FFmpeg Recipes
Beat grid: bar seconds = 240/BPM. 120 BPM = 2.0s, 134 = 1.791s, 140 = 1.714s.
Export: libx264 CRF 17-18 preset slow/medium, yuv420p, 30fps, AAC 192k, faststart.
Zoompan: pre-scale source to 2160x3840 first or it jitters.
Grade order: normalize -> denoise -> upscale (lanczos/AI) -> grade -> sharpen last.
Glow: split, gblur sigma 25-35, screen blend opacity 0.15-0.20.
Flash cut: 1 frame white. Whip pan: xfade slideleft 0.133s. Crossfade b-roll: 2 frames.
Loudnorm two-pass EBU R128 to -14 LUFS.
