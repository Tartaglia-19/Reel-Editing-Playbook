#!/usr/bin/env python3
"""Detect beats in an audio/video file. Usage: beat_detect.py input.mp4 [bpm_hint]
Needs: pip install librosa. Falls back to BPM grid if librosa missing."""
import sys, subprocess, json
def duration(path):
    out = subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","json",path])
    return float(json.loads(out)["format"]["duration"])
def main():
    path = sys.argv[1]; bpm_hint = float(sys.argv[2]) if len(sys.argv)>2 else None
    try:
        import librosa
        y, sr = librosa.load(path, sr=22050, mono=True)
        tempo, beats = librosa.beat.beat_track(y=y, sr=sr, start_bpm=bpm_hint or 120)
        times = librosa.frames_to_time(beats, sr=sr)
        print(f"tempo={float(tempo):.1f} BPM  beats={len(times)}")
        print("beat_times=" + ",".join(f"{t:.3f}" for t in times))
        print(f"bar_seconds={240/float(tempo):.3f}")
    except ImportError:
        bpm = bpm_hint or 120; dur = duration(path); bar = 240/bpm
        print(f"librosa missing, BPM grid fallback: bpm={bpm} bar={bar:.3f}s")
        print("cut_times=" + ",".join(f"{i*bar:.3f}" for i in range(int(dur/bar)+1)))
if __name__ == "__main__": main()
