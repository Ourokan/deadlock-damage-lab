"""Apollo's Riposte (deadsim/heroes/fencer.py): its own damage hit since the late-November 2026 hotfix. Run from sim/:
    python3 -m unittest discover -s tests
"""
import heapq
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from deadsim import Loadout  # noqa: E402
from deadsim.engine import Engine  # noqa: E402
from deadsim.fight import make_fighter  # noqa: E402


class TestRiposte(unittest.TestCase):
    def counter(self, tier=1):
        e = Engine(distance=5, max_time=60, mech=None)
        f = make_fighter(e, Loadout("Apollo", [], souls=20000))
        g = make_fighter(e, Loadout("Abrams", [], souls=20000))
        f.enemy, g.enemy = g, f
        for s in f.abilities + g.abilities:
            s.start()
        rip = {s.ab.class_name: s for s in f.abilities}["ability_fencer_riposte"]
        rip.tier = tier
        rip.cast()
        rip.impl.counter(rip.ctx)
        e.t = 1.0
        while e.q and e.q[0][0] <= e.t:
            _, _, fn, args = heapq.heappop(e.q)
            fn(*args)
        return f, g, rip

    def test_counter_hits_under_riposte_since_the_november_hotfix(self):
        """Since the late-November 2026 hotfix the counter-attack deals Riposte's own spirit damage (December API
        samples: ability_fencer_riposte ~9% of Apollo's damage) instead of a stun and a basic melee follow-up."""
        f, g, rip = self.counter()
        if not rip.ctx.raw("Damage"):
            self.skipTest("game data before the late-November 2026 Riposte rework")
        self.assertGreater(f.dmg_out.get("Riposte", 0.0), 0.0)
        self.assertEqual(f.dmg_out.get("melee", 0.0), 0.0)
        self.assertFalse(g.mods.active("stun"))
        self.assertTrue(g.can_shoot())

    def test_apollo_follows_the_median_order(self):
        from deadsim.fight import ORDER_HEROES, default_ability_order
        from deadsim import game
        self.assertIn("Apollo", ORDER_HEROES)
        h = game().hero("Apollo")
        order = json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", "ability_order.json")))
        self.assertEqual(list(default_ability_order(h)), order["heroes"][str(h.id)]["order"])


if __name__ == "__main__":
    unittest.main()
