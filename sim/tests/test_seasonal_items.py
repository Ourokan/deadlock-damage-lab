"""Event items the shop never sells stay out of the searches' item list (data/scripts/normalize_game.py)."""
import json
import os
import unittest

GAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "game")


class SeasonalItems(unittest.TestCase):
    def test_shop_has_no_event_items(self):
        with open(os.path.join(GAME, "raw", "items.json")) as f:
            event = {x["id"] for x in json.load(f) if "/seasonal/" in (x.get("shop_image") or x.get("image") or "")}
        with open(os.path.join(GAME, "shop_items.json")) as f:
            shop = json.load(f)
        self.assertEqual([x["name"] for x in shop if x["id"] in event], [])
        self.assertGreater(len(shop), 150)


if __name__ == "__main__":
    unittest.main()
