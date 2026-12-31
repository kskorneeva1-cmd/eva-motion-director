import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("check_cues", ROOT/".agents/skills/eva-motion-director/scripts/check_cues.py")
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
GOOD=json.loads((ROOT/"examples/product-reveal.json").read_text())

class Cues(unittest.TestCase):
    def mutate(self, fn):
        sample=copy.deepcopy(GOOD)
        fn(sample)
        return mod.validate(sample)
    def test_valid(self): self.assertEqual(mod.validate(GOOD),[])
    def test_gap(self): self.assertTrue(self.mutate(lambda d:d["beats"][1].update(start_s=2.1)))
    def test_overlap(self): self.assertTrue(self.mutate(lambda d:d["beats"][1].update(start_s=1.9)))
    def test_incomplete(self): self.assertTrue(self.mutate(lambda d:d["beats"][0].pop("focus")))
    def test_rights_unknown(self): self.assertTrue(self.mutate(lambda d:d["beats"][0]["sound_events"][0].update(rights="unknown")))
    def test_sound_outside(self): self.assertTrue(self.mutate(lambda d:d["beats"][0]["sound_events"][0].update(at_s=2)))
    def test_duration_mismatch(self): self.assertTrue(self.mutate(lambda d:d.update(duration_s=7)))
    def test_invalid_type(self): self.assertTrue(self.mutate(lambda d:d["beats"][0]["sound_events"][0].update(type=[])))
    def test_boolean_time(self): self.assertTrue(self.mutate(lambda d:d["beats"][0].update(start_s=False)))
    def test_huge_integer(self): self.assertTrue(self.mutate(lambda d:d.update(duration_s=10**1000)))
    def test_nonfinite_time(self): self.assertTrue(self.mutate(lambda d:d['beats'][0].update(end_s=float('nan'))))
    def test_empty(self): self.assertTrue(mod.validate({"duration_s":6,"beats":[]}))
    def test_silence(self): self.assertTrue(self.mutate(lambda d:d["beats"][2]["sound_events"][0].update(rights="authorized")))

if __name__=="__main__": unittest.main()
