import copy, json, unittest
from pathlib import Path
from game_design import validate

SEG = json.loads((Path(__file__).parents[2] / "design/ch1-hook.segment.json").read_text())

class TestSegment(unittest.TestCase):
    def test_hook_passes(self): self.assertEqual(validate(copy.deepcopy(SEG)), [])
    def test_fake_choice_fails(self):
        s = copy.deepcopy(SEG); s["flags"][2]["consume_by_value"] = False
        self.assertTrue(any("fake choice" in e for e in validate(s)))
    def test_quest_no_payoff_fails(self):
        s = copy.deepcopy(SEG); s["quests"][0]["world_change"] = ""
        self.assertTrue(validate(s))
    def test_third_reward_fails(self):
        s = copy.deepcopy(SEG); s["chapter_rewards_total"] = 3
        self.assertTrue(validate(s))
    def test_telegraph_fails(self):
        s = copy.deepcopy(SEG); s["combat"]["telegraph_sec"] = 0.3
        self.assertTrue(validate(s))
    def test_mystery_load_fails(self):
        s = copy.deepcopy(SEG); s["anti_generic"]["mystery_hooks"] = ["a","b","c"]
        self.assertTrue(validate(s))
    def test_minutes_fail(self):
        s = copy.deepcopy(SEG); s["beats"][0]["minutes"] = 2
        self.assertTrue(validate(s))

if __name__ == "__main__": unittest.main()
