import importlib.util
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "prepare_wechat_issue.py"
SPEC = importlib.util.spec_from_file_location("prepare_wechat_issue", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class WechatSourceMixTests(unittest.TestCase):
    def test_eleven_story_mix_is_nine_domestic_two_foreign(self):
        self.assertEqual((9, 2), MODULE.source_mix_targets(11))

    def test_other_story_counts_stay_near_eighty_percent(self):
        self.assertEqual((10, 2), MODULE.source_mix_targets(12))
        self.assertEqual((11, 3), MODULE.source_mix_targets(14))


if __name__ == "__main__":
    unittest.main()
