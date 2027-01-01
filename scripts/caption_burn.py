#!/usr/bin/env python3
"""Burn word-timed captions. Usage: caption_burn.py in.mp4 words.json out.mp4
words.json: [{"word":"hello","start":0.0,"end":0.4}, ...] (faster-whisper output shape)
Groups max 6 words/line, ASS karaoke highlight, safe-zone placement."""
import sys, json, subprocess
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
def main():
    inp, words_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
    words = json.load(open(words_path))
    lines=[]; cur=[]
    for w in words:
        cur.append(w)
        if len(cur)>=6 or w["word"].endswith((".", "?", "!")):
            lines.append(cur); cur=[]
    if cur: lines.append(cur)
    ass = ["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","",
      "[V4+ Styles]",
      "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Alignment, MarginL, MarginR, MarginV, Outline, Shadow",
      "Style: Cap,Inter,64,&H00FFFFFF,&H003CD2FF,&H00000000,&H96000000,1,2,80,80,420,3,0","",
      "[Events]","Format: Layer, Start, End, Style, Text"]
    for line in lines:
        text = "".join(r"{\k%d}%s " % (max(1,int((w["end"]-w["start"])*100)), w["word"]) for w in line).strip()
        ass.append(f"Dialogue: 0,{ts(line[0]['start'])},{ts(line[-1]['end'])},Cap,{text}")
    open("/tmp/captions.ass","w").write("\n".join(ass))
    subprocess.check_call(["ffmpeg","-y","-i",inp,"-vf","ass=/tmp/captions.ass",
      "-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-c:a","copy",out])
    print(f"wrote {out} with {len(lines)} caption lines")
if __name__ == "__main__": main()
