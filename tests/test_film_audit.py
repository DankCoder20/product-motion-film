import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("film_audit", ROOT / "scripts" / "film_audit.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class TimelineTests(unittest.TestCase):
    def base(self):
        return {"fps": "30000/1001", "duration_frames": 60,
                "scenes": [{"id": "a", "start_frame": 0, "end_frame": 30},
                           {"id": "b", "start_frame": 30, "end_frame": 60}],
                "cues": [{"id": "hit", "frame": 59}]}

    def test_rational_fps_and_half_open_bounds(self):
        self.assertEqual(audit.validate_timeline(self.base()), [])

    def test_gap_and_overlap(self):
        for start in (29, 31):
            data = self.base()
            data["scenes"][1]["start_frame"] = start
            self.assertTrue(audit.validate_timeline(data))

    def test_cue_outside(self):
        data = self.base()
        data["cues"][0]["frame"] = 60
        self.assertTrue(audit.validate_timeline(data))

    def test_invalid_fps(self):
        for fps in (True, "0/1", "30/0", "bad"):
            data = self.base()
            data["fps"] = fps
            self.assertTrue(audit.validate_timeline(data))

    def test_boolean_frame(self):
        data = self.base()
        data["scenes"][0]["start_frame"] = False
        self.assertTrue(audit.validate_timeline(data))

    def test_missing_media(self):
        with self.assertRaises(ValueError):
            audit.probe(ROOT / "nonexistent-test-input.mp4")


if __name__ == "__main__":
    unittest.main()
