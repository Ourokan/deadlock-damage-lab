"""Event items the shop never sells stay out of the builds the searches make (normalize_game.py flags them)."""
import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
GAME = os.path.join(ROOT, "data", "game")
sys.path[:0] = [os.path.join(ROOT, "sim"), os.path.join(ROOT, "search", "scripts"), os.path.join(ROOT, "analysis", "scripts")]
import build_win_check as B  # noqa: E402
import export  # noqa: E402
import item_win_edge as W  # noqa: E402
import search as S  # noqa: E402


class SeasonalItems(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(GAME, "raw", "items.json")) as f:
            self.event = {x["id"] for x in json.load(f) if x.get("type") == "upgrade" and x.get("shopable")
                          and "/seasonal/" in (x.get("shop_image") or x.get("image") or "")}

    def test_flagged(self):
        self.assertEqual({i for i, it in S.G().items.items() if it.event}, self.event)

    def test_never_picked(self):
        bought = {"hero": {str(i): 1000 for i in self.event}}   # even when players hold them
        for limit in (2400, 8350, 24000, 44550):
            got = set(S.candidates(limit, bought))
            self.assertFalse(got & self.event)
            self.assertGreater(len(got), 20)
        for known in (W.COST, W.TARGET, B.ITEMS, {int(i) for i in export.item_meta(S.G())}):
            self.assertFalse(set(known) & self.event)


if __name__ == "__main__":
    unittest.main()
