#!/usr/bin/env python3
"""Detect beats. Usage: beat_detect.py input.mp4 [bpm_hint]
Needs ffmpeg; librosa optional (BPM-grid fallback)."""
import argparse, json, os, subprocess
def duration(path):
    out = subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","json",path])
    return float(json.loads(out)["format"]["duration"])
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input"); ap.add_argument("bpm", nargs="?", type=float, default=None)
    a = ap.parse_args()
    if not os.path.exists(a.input): ap.error(f"file not found: {a.input}")
    if a.bpm is not None and not (40 <= a.bpm <= 240):
        ap.error("bpm hint must be between 40 and 240")
    try:
        import librosa
        y, sr = librosa.load(a.input, sr=22050, mono=True)
        tempo, beats = librosa.beat.beat_track(y=y, sr=sr, start_bpm=a.bpm or 120)
        times = librosa.frames_to_time(beats, sr=sr)
        print(f"tempo={float(tempo):.1f} BPM  beats={len(times)}")
        print("beat_times=" + ",".join(f"{t:.3f}" for t in times))
        print(f"bar_seconds={240/float(tempo):.3f}")
    except ImportError:
        bpm = a.bpm or 120; dur = duration(a.input); bar = 240/bpm
        print(f"librosa missing, BPM grid fallback: bpm={bpm} bar={bar:.3f}s")
        print("cut_times=" + ",".join(f"{i*bar:.3f}" for i in range(int(dur/bar)+1)))
if __name__ == "__main__": main()
