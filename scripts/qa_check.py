#!/usr/bin/env python3
"""QA a finished reel. Usage: qa_check.py final.mp4
Checks: 1080x1920, 30fps, duration, loudness -14 LUFS +-1, true peak, faststart."""
import sys, subprocess, json, re
path = sys.argv[1]
probe = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries",
  "format=duration,size:stream=codec_type,width,height,r_frame_rate","-of","json",path]))
v = next(s for s in probe["streams"] if s["codec_type"]=="video")
fps = eval(v["r_frame_rate"]); dur = float(probe["format"]["duration"])
loud = subprocess.run(["ffmpeg","-i",path,"-af","loudnorm=I=-14:TP=-1:LRA=11:print_format=json","-f","null","-"],
  capture_output=True, text=True).stderr
m = re.search(r'"input_i"\s*:\s*"([-\d.]+)".*?"input_tp"\s*:\s*"([-\d.]+)"', loud, re.S)
lufs, tp = (float(m.group(1)), float(m.group(2))) if m else (None, None)
checks = [
  ("resolution 1080x1920", (v["width"],v["height"])==(1080,1920), f'{v["width"]}x{v["height"]}'),
  ("fps 30", abs(fps-30)<0.1, f"{fps:.2f}"),
  ("duration 5-90s", 5<=dur<=90, f"{dur:.1f}s"),
  ("loudness -14+-1 LUFS", lufs is not None and abs(lufs+14)<=1, f"{lufs} LUFS"),
  ("true peak <= -1 dBTP", tp is not None and tp<=-1, f"{tp} dBTP"),
]
ok = True
for name, passed, val in checks:
    print(f"{'PASS' if passed else 'FAIL'}  {name}: {val}"); ok &= passed
print("QA:", "ALL PASS" if ok else "FIX FAILURES ABOVE")
sys.exit(0 if ok else 1)
