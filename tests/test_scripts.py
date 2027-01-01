import subprocess, sys, unittest, os
class TestScripts(unittest.TestCase):
    def test_beat_grid_fallback(self):
        # generate 4s tone, beat_detect should print a bar length
        subprocess.check_call(["ffmpeg","-y","-v","error","-f","lavfi","-i",
          "sine=frequency=110:d=4","-c:a","aac","/tmp/tone.m4a"])
        out = subprocess.check_output([sys.executable,"scripts/beat_detect.py","/tmp/tone.m4a","134"],text=True)
        self.assertIn("bar", out)
    def test_qa_rejects_wrong_size(self):
        subprocess.check_call(["ffmpeg","-y","-v","error","-f","lavfi","-i",
          "color=s=320x240:r=30:d=6","-f","lavfi","-i","sine=frequency=110:d=6",
          "-shortest","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","/tmp/small.mp4"])
        r = subprocess.run([sys.executable,"scripts/qa_check.py","/tmp/small.mp4"],
          capture_output=True,text=True)
        self.assertEqual(r.returncode,1)
        self.assertIn("FAIL",r.stdout)
    def test_caption_groups_max_6(self):
        import json
        words=[{"word":f"w{i}","start":i*0.3,"end":i*0.3+0.25} for i in range(13)]
        json.dump(words,open("/tmp/words.json","w"))
        subprocess.check_call(["ffmpeg","-y","-v","error","-f","lavfi","-i",
          "color=s=1080x1920:r=30:d=5","-f","lavfi","-i","sine=frequency=110:d=5",
          "-shortest","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","/tmp/base.mp4"])
        out=subprocess.check_output([sys.executable,"scripts/caption_burn.py",
          "/tmp/base.mp4","/tmp/words.json","/tmp/capped.mp4"],text=True)
        self.assertIn("3 caption lines",out)
if __name__=="__main__": unittest.main()
