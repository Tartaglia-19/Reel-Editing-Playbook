#!/usr/bin/env python3
"""Burn word-timed captions. Usage: caption_burn.py in.mp4 words.json out.mp4
words.json: [{"word":"hello","start":0.0,"end":0.4}, ...]
Max 6 words/line, ASS karaoke highlight anchored to real timestamps (gaps included)."""
import argparse, json, os, subprocess, sys, tempfile
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
def esc(text):
    # Escape ASS control characters so transcript text cannot inject overrides
    return text.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("\n", " ")
def build_ass(words):
    lines=[]; cur=[]
    for w in words:
        cur.append(w)
        if len(cur)>=6 or str(w["word"]).endswith((".", "?", "!")):
            lines.append(cur); cur=[]
    if cur: lines.append(cur)
    ass = ["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","",
      "[V4+ Styles]",
      "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Alignment, MarginL, MarginR, MarginV, Outline, Shadow",
      "Style: Cap,Inter,64,&H00FFFFFF,&H003CD2FF,&H00000000,&H96000000,1,2,80,80,420,3,0","",
      "[Events]","Format: Layer, Start, End, Style, Text"]
    for line in lines:
        parts=[]; cursor=line[0]["start"]
        for w in line:
            gap = max(0.0, w["start"] - cursor)   # silence before this word
            if gap > 0.01:
                parts.append(r"{\k%d} " % round(gap*100))
            dur = max(0.01, w["end"] - w["start"])
            parts.append(r"{\k%d}%s " % (round(dur*100), esc(str(w["word"]))))
            cursor = w["end"]
        ass.append(f"Dialogue: 0,{ts(line[0]['start'])},{ts(line[-1]['end'])},Cap,{''.join(parts).strip()}")
    return "\n".join(ass), len(lines)
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input"); ap.add_argument("words"); ap.add_argument("output")
    a = ap.parse_args()
    for p in (a.input, a.words):
        if not os.path.exists(p): ap.error(f"file not found: {p}")
    words = json.load(open(a.words))
    if not isinstance(words, list) or not words:
        ap.error("words.json must be a non-empty list")
    for w in words:
        if not all(k in w for k in ("word","start","end")) or w["end"] < w["start"]:
            ap.error(f"bad word entry: {w}")
    content, n = build_ass(words)
    with tempfile.TemporaryDirectory() as td:   # unique per run, cleaned up
        ass_path = os.path.join(td, "captions.ass")
        open(ass_path, "w").write(content)
        subprocess.check_call(["ffmpeg","-y","-v","error","-i",a.input,
          "-vf",f"ass={ass_path}","-c:v","libx264","-preset","medium","-crf","17",
          "-pix_fmt","yuv420p","-c:a","copy",a.output])
    print(f"wrote {a.output} with {n} caption lines")
if __name__ == "__main__": main()
