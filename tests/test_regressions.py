"""Regression tests for the 7 audit fixes. Each test names its finding."""
import concurrent.futures, json, subprocess, sys, unittest
sys.path.insert(0, "scripts")
import caption_burn

def run(args):
    return subprocess.run([sys.executable]+args, capture_output=True, text=True)

class TestCaptionGaps(unittest.TestCase):
    def test_gap_becomes_karaoke_silence(self):
        words=[{"word":"hello","start":0.0,"end":0.4},
               {"word":"world","start":1.4,"end":1.8}]  # 1.0s gap
        ass,_=caption_burn.build_ass(words)
        self.assertIn(r"{\k100}", ass)  # gap encoded, no drift
    def test_ass_escaping(self):
        words=[{"word":r"{\pos(0,0)}hack\N","start":0.0,"end":0.5}]
        ass,_=caption_burn.build_ass(words)
        self.assertIn(r"\{", ass); self.assertNotIn(r"{\pos", ass)

class TestArgValidation(unittest.TestCase):
    def test_invalid_bpm_rejected(self):
        r=run(["scripts/beat_detect.py","/tmp/tone.m4a","999"])
        self.assertNotEqual(r.returncode,0); self.assertIn("40 and 240", r.stderr)
    def test_missing_file_clean_error(self):
        r=run(["scripts/qa_check.py","/tmp/does-not-exist.mp4"])
        self.assertNotEqual(r.returncode,0); self.assertIn("file not found", r.stderr)
        self.assertNotIn("Traceback", r.stderr)

class TestConcurrentCaptions(unittest.TestCase):
    def test_parallel_runs_do_not_collide(self):
        subprocess.check_call(["ffmpeg","-y","-v","error","-f","lavfi","-i",
          "color=s=1080x1920:r=30:d=3","-f","lavfi","-i","sine=frequency=110:d=3",
          "-shortest","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","/tmp/base3.mp4"])
        def job(i):
            words=[{"word":f"run{i}","start":0.0,"end":0.5}]
            json.dump(words,open(f"/tmp/words{i}.json","w"))
            return run(["scripts/caption_burn.py","/tmp/base3.mp4",
                        f"/tmp/words{i}.json",f"/tmp/cap{i}.mp4"]).returncode
        with concurrent.futures.ThreadPoolExecutor(4) as ex:
            self.assertEqual(list(ex.map(job,range(4))),[0,0,0,0])

class TestFaststart(unittest.TestCase):
    def make(self,path,fast):
        cmd=["ffmpeg","-y","-v","error","-f","lavfi","-i","color=s=1080x1920:r=30:d=6",
             "-f","lavfi","-i","sine=frequency=110:d=6","-shortest","-c:v","libx264",
             "-pix_fmt","yuv420p","-c:a","aac"]
        if fast: cmd+=["-movflags","+faststart"]
        subprocess.check_call(cmd+[path])
    def test_faststart_detected(self):
        self.make("/tmp/fast.mp4",True)
        r=run(["scripts/qa_check.py","/tmp/fast.mp4"])
        self.assertIn("PASS  faststart",r.stdout)
    def test_non_faststart_detected(self):
        self.make("/tmp/slow.mp4",False)
        r=run(["scripts/qa_check.py","/tmp/slow.mp4"])
        self.assertIn("FAIL  faststart",r.stdout)
if __name__=="__main__": unittest.main()
