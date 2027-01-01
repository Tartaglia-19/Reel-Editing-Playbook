#!/usr/bin/env python3
"""QA a finished reel. Usage: qa_check.py final.mp4
Checks: 1080x1920, 30fps, duration, audio present (aac), loudness -14 LUFS +-1,
true peak, faststart (moov before mdat)."""
import argparse, json, os, re, subprocess, sys
from fractions import Fraction
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input"); a = ap.parse_args()
    if not os.path.exists(a.input): ap.error(f"file not found: {a.input}")
    probe = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries",
      "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate","-of","json",a.input]))
    v = next((s for s in probe["streams"] if s["codec_type"]=="video"), None)
    au = next((s for s in probe["streams"] if s["codec_type"]=="audio"), None)
    if v is None: print("FAIL  no video stream"); sys.exit(1)
    fps = float(Fraction(v["r_frame_rate"])) if "/" in v["r_frame_rate"] else float(v["r_frame_rate"])
    dur = float(probe["format"]["duration"])
    loud = subprocess.run(["ffmpeg","-i",a.input,"-af","loudnorm=I=-14:TP=-1:LRA=11:print_format=json","-f","null","-"],
      capture_output=True, text=True).stderr
    m = re.search(r'"input_i"\s*:\s*"([-\d.]+)".*?"input_tp"\s*:\s*"([-\d.]+)"', loud, re.S)
    lufs, tp = (float(m.group(1)), float(m.group(2))) if m else (None, None)
    # Parse MP4 top-level boxes properly (size+type), not raw byte search:
    # 'moov' bytes can appear inside media data and fool a naive find().
    moov = mdat = -1
    with open(a.input, "rb") as fh:
        offset = 0
        while True:
            header = fh.read(8)
            if len(header) < 8: break
            size = int.from_bytes(header[:4], "big"); box = header[4:8]
            if size == 1:  # 64-bit largesize
                size = int.from_bytes(fh.read(8), "big"); header_len = 16
            elif size == 0:  # box extends to EOF
                size = os.path.getsize(a.input) - offset; header_len = 8
            else:
                header_len = 8
            if box == b"moov" and moov == -1: moov = offset
            if box == b"mdat" and mdat == -1: mdat = offset
            if moov != -1 and mdat != -1: break
            if size < header_len: break
            fh.seek(offset + size); offset += size
    faststart = moov != -1 and (mdat == -1 or moov < mdat)
    checks = [
      ("resolution 1080x1920", (v["width"],v["height"])==(1080,1920), f'{v["width"]}x{v["height"]}'),
      ("video codec h264", v["codec_name"]=="h264", v["codec_name"]),
      ("fps 30", abs(fps-30)<0.1, f"{fps:.2f}"),
      ("duration 5-90s", 5<=dur<=90, f"{dur:.1f}s"),
      ("audio present aac", au is not None and au["codec_name"]=="aac",
        au["codec_name"] if au else "none"),
      ("loudness -14+-1 LUFS", lufs is not None and abs(lufs+14)<=1, f"{lufs} LUFS"),
      ("true peak <= -1 dBTP", tp is not None and tp<=-1, f"{tp} dBTP"),
      ("faststart moov before mdat", faststart, f"moov@{moov} mdat@{mdat}"),
    ]
    ok = True
    for name, passed, val in checks:
        print(f"{'PASS' if passed else 'FAIL'}  {name}: {val}"); ok &= passed
    print("QA:", "ALL PASS" if ok else "FIX FAILURES ABOVE")
    sys.exit(0 if ok else 1)
if __name__ == "__main__": main()
