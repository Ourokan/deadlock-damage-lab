"""Paradox's gun share fixes (2026-10-24): Kinetic Carbine damage grows with level bullet damage and charges for
MaxChargeDuration; Mystic Burst / Tankbuster release what has charged since the last release; Express Shot proc
shots and Escalating Exposure's amp are booked under the item, as the game's damage records do.
Run: python3 -m unittest discover -s tests -v (from sim/)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from deadsim import Loadout, Skill, duel, engine  # noqa: E402
from deadsim.engine import Engine  # noqa: E402
from deadsim.fight import make_fighter  # noqa: E402
import dataclasses  # noqa: E402
from deadsim.mechanics import DEFAULT, Mechanics  # noqa: E402

NO_PICKUPS = dataclasses.replace(DEFAULT, map_pickups=False)


def pair(e, a_hero, a_items, souls=800):
    a = make_fighter(e, Loadout(a_hero, a_items, souls=souls))
    b = make_fighter(e, Loadout("Abrams", [], souls=souls))
    a.enemy, b.enemy = b, a
    return a, b


class MysticBurstCharge(unittest.TestCase):
    def test_release_grows_with_time_since_last(self):
        e = Engine(mech=NO_PICKUPS)   # the target's pickup resist would trim the exact release
        a, b = pair(e, "Infernus", ["Mystic Burst"])
        e.damage(a, b, 120, "spirit", "big", is_ability=True)            # charged before the fight: full 40
        self.assertAlmostEqual(a.dmg_out["Mystic Burst"], 40.0, places=6)
        e.t = 7.0                                                         # half of the 14 s charge
        e.damage(a, b, 120, "spirit", "big", is_ability=True)
        self.assertAlmostEqual(a.dmg_out["Mystic Burst"], 60.0, places=6)
        e.t = 7.0                                                         # nothing charged since
        e.damage(a, b, 120, "spirit", "big", is_ability=True)
        self.assertAlmostEqual(a.dmg_out["Mystic Burst"], 60.0, places=6)
        e.t = 40.0                                                        # capped at a full charge
        e.damage(a, b, 120, "spirit", "big", is_ability=True)
        self.assertAlmostEqual(a.dmg_out["Mystic Burst"], 100.0, places=6)

    def test_tankbuster_release_scales_current_health_and_ignores_resist(self):
        e = Engine(mech=NO_PICKUPS)   # the target's pickup resist would trim the exact release
        a, b = pair(e, "Infernus", ["Tankbuster"], souls=9000)
        b.st.spirit_resist = [0.5]
        hp = b.hp
        e.damage(a, b, 400, "spirit", "big", is_ability=True)
        full = a.dmg_out["Tankbuster"]
        hp_at_release = hp - a.dmg_out["big"]
        self.assertAlmostEqual(full, 40.0 + hp_at_release * 0.075, places=4)   # no 50% resist taken off
        e.t = 3.5                                                         # a quarter of the 14 s charge
        before, big_before = a.dmg_out["Tankbuster"], a.dmg_out["big"]
        hp = b.hp
        e.damage(a, b, 400, "spirit", "big", is_ability=True)
        hp_at_release = hp - (a.dmg_out["big"] - big_before)
        self.assertAlmostEqual(a.dmg_out["Tankbuster"] - before, 0.25 * (40.0 + hp_at_release * 0.075), places=4)

    def test_tankbuster_minimum_is_before_the_targets_resist(self):
        """Tankbuster's 165 minimum checks the hit before the target's resist (replays: its trigger share ramps from
        80 to 165 dealt damage); Mystic Burst's 80 checks the damage dealt (a step at 80 dealt)."""
        e = Engine(mech=NO_PICKUPS)   # the target's pickup resist would trim the exact release
        a, b = pair(e, "Infernus", ["Tankbuster", "Mystic Burst"], souls=9000)
        b.st.spirit_resist = [0.4]
        e.damage(a, b, 120, "spirit", "small", is_ability=True)          # 120 before resist, 72 dealt
        self.assertNotIn("Tankbuster", a.dmg_out)
        self.assertNotIn("Mystic Burst", a.dmg_out)
        e.damage(a, b, 200, "spirit", "big", is_ability=True)            # 200 before resist, 120 dealt
        self.assertGreater(a.dmg_out.get("Tankbuster", 0.0), 0.0)
        self.assertGreater(a.dmg_out.get("Mystic Burst", 0.0), 0.0)
        e.t = 14.0
        before = dict(a.dmg_out)
        e.damage(a, b, 170, "spirit", "mid", is_ability=True)            # 170 before resist, 102 dealt
        self.assertGreater(a.dmg_out["Tankbuster"], before["Tankbuster"])
        self.assertGreater(a.dmg_out["Mystic Burst"], before["Mystic Burst"])


class Booking(unittest.TestCase):
    """The API's damage matrix as recorded until late November 2026 (engine.AMP_BOOKING "split")."""
    def setUp(self):
        self._mode = engine.AMP_BOOKING
        engine.set_amp_booking("split")

    def tearDown(self):
        engine.set_amp_booking(self._mode)

    def test_express_shot_proc_booked_under_item(self):
        aim = Skill(accuracy=1.0, headshot=0.0, use_abilities=False, use_actives=False)
        r = duel(Loadout("Haze", ["Express Shot"], souls=9000, skill=aim),
                 Loadout("Abrams", [], souls=9000, skill=Skill(accuracy=0.0, use_abilities=False)),
                 distance=10.0, max_time=10.0, mechanics=Mechanics(range_drift=False))
        self.assertGreater(r.a_dmg.get("Express Shot", 0), 0, dict(r.a_dmg))
        self.assertGreater(r.a_dmg.get("gun", 0), r.a_dmg["Express Shot"], dict(r.a_dmg))

    def test_escalating_exposure_amp_booked_under_item(self):
        e = Engine()
        a, b = pair(e, "Infernus", ["Escalating Exposure"], souls=9000)
        b.st.spirit_resist = []
        e.damage(a, b, 100, "spirit", "first", is_ability=True)          # adds the first stack after the hit
        amp = b.stat("spirit_amp_taken")
        self.assertGreater(amp, 0)
        e.damage(a, b, 100, "spirit", "second", is_ability=True)
        total = a.dmg_out["second"] + a.dmg_out["Escalating Exposure"]
        self.assertAlmostEqual(a.dmg_out["Escalating Exposure"] / total, amp / (1 + amp), places=6)

    def test_escalating_exposure_amp_gets_its_item_factor_in_realistic_mode(self):
        """Realistic mode scales the booked amp (not the hit) by the item's factor, like an item's own damage."""
        def second_hit(factor):
            e = Engine()
            a, b = pair(e, "Infernus", ["Escalating Exposure"], souls=9000)
            if factor is not None:
                a.skill.item_landing = {"Escalating Exposure": factor}
            b.st.spirit_resist = []
            e.damage(a, b, 100, "spirit", "first", is_ability=True)
            e.damage(a, b, 100, "spirit", "second", is_ability=True)
            return a.dmg_out["second"], a.dmg_out["Escalating Exposure"]
        hit, amp = second_hit(None)
        hit_half, amp_half = second_hit(0.5)
        self.assertAlmostEqual(hit_half, hit, places=6)
        self.assertAlmostEqual(amp_half, amp * 0.5, places=6)


    def test_rabbit_hex_amp_booked_under_the_hex(self):
        """Rabbit Hex deals no damage; the game books its damage amp on the target under it (2026-10-25)."""
        def hit(factor):
            e = Engine()
            a, b = pair(e, "Sinclair", [], souls=9000)
            if factor is not None:
                a.skill.ability_landing = {"Rabbit Hex": factor}
            b.mods.add("damage_taken_amp", 0.15, 5.0, ("ability_magician_animalhexarea", "damage_taken_amp", a.name))
            e.damage(a, b, 100, "bullet", "gun")
            return a.dmg_out["gun"], a.dmg_out.get("Rabbit Hex", 0.0)
        gun, hx = hit(None)
        self.assertAlmostEqual(hx / (gun + hx), 0.15 / 1.15, places=6)
        gun_h, hx_h = hit(0.5)
        self.assertAlmostEqual(gun_h, gun, places=6)
        self.assertAlmostEqual(hx_h, hx * 0.5, places=6)

    def test_rabbit_hex_amp_not_booked_on_someone_elses_hits(self):
        e = Engine()
        a, b = pair(e, "Haze", [], souls=9000)
        b.mods.add("damage_taken_amp", 0.15, 5.0, ("ability_magician_animalhexarea", "damage_taken_amp", "Sinclair"))
        a.skill.ability_landing = {"Rabbit Hex": 0.5}
        e.damage(a, b, 100, "bullet", "gun")
        self.assertNotIn("Rabbit Hex", a.dmg_out)


class MergedBooking(unittest.TestCase):
    """Since a late-November 2026 API update the damage matrix books amps under the hit they amplified (December
    samples have no Escalating Exposure / Rabbit Hex / Bloodscent / Blasted labels); totals stay as in "split"."""
    def setUp(self):
        self._mode = engine.AMP_BOOKING
        engine.set_amp_booking("merged")

    def tearDown(self):
        engine.set_amp_booking(self._mode)

    def amp_hits(self, factor):
        e = Engine()
        a, b = pair(e, "Infernus", ["Escalating Exposure"], souls=9000)
        if factor is not None:
            a.skill.item_landing = {"Escalating Exposure": factor}
        b.st.spirit_resist = []
        e.damage(a, b, 100, "spirit", "first", is_ability=True)
        e.damage(a, b, 100, "spirit", "second", is_ability=True)
        return a

    def test_escalating_exposure_amp_booked_under_the_hit(self):
        a = self.amp_hits(None)
        self.assertNotIn("Escalating Exposure", a.dmg_out)
        engine.set_amp_booking("split")
        s = self.amp_hits(None)
        self.assertAlmostEqual(a.dmg_out["second"], s.dmg_out["second"] + s.dmg_out["Escalating Exposure"], places=6)

    def test_amp_keeps_its_item_factor(self):
        a = self.amp_hits(0.5)
        engine.set_amp_booking("split")
        s = self.amp_hits(0.5)
        self.assertAlmostEqual(a.dmg_out["second"], s.dmg_out["second"] + s.dmg_out["Escalating Exposure"], places=6)

    def test_rabbit_hex_amp_booked_under_the_gun(self):
        e = Engine()
        a, b = pair(e, "Sinclair", [], souls=9000)
        b.mods.add("damage_taken_amp", 0.15, 5.0, ("ability_magician_animalhexarea", "damage_taken_amp", a.name))
        e.damage(a, b, 100, "bullet", "gun")
        self.assertNotIn("Rabbit Hex", a.dmg_out)
        self.assertGreater(a.dmg_out["gun"], 0)


class MergedPassives(unittest.TestCase):
    """Drifter's Bloodscent and Billy's Blasted add their extra under the amplified hit in "merged" mode."""
    def setUp(self):
        self._mode = engine.AMP_BOOKING

    def tearDown(self):
        engine.set_amp_booking(self._mode)

    def run_duel(self, hero, mode):
        engine.set_amp_booking(mode)
        r = duel(Loadout(hero, ["Extra Health"], souls=20000), Loadout("Abrams", ["Extra Health"], souls=20000),
                 max_time=20)
        return r.a_dmg

    def test_same_total_other_label(self):
        for hero, label in (("Drifter", "Bloodscent"), ("Billy", "Blasted")):
            split, merged = self.run_duel(hero, "split"), self.run_duel(hero, "merged")
            self.assertGreater(split.get(label, 0.0), 0.0, hero)
            self.assertNotIn(label, merged, hero)
            self.assertAlmostEqual(sum(split.values()), sum(merged.values()), places=6)


class KineticCarbine(unittest.TestCase):
    def carbine_hit(self, souls):
        aim = Skill(accuracy=0.0, headshot=0.0, spirit_accuracy=1.0, use_abilities=True, use_actives=False)
        r = duel(Loadout("Paradox", [], souls=souls, skill=aim, unlocked=[False, False, True, False]),
                 Loadout("Abrams", [], souls=souls, skill=Skill(accuracy=0.0, use_abilities=False)),
                 distance=10.0, max_time=4.0, mechanics=Mechanics(range_drift=False))
        return r.a_dmg.get("Kinetic Carbine", 0)

    def test_charge_time_and_hit_size(self):
        """Hit after MaxChargeDuration (2.5 s); the early hit is near the replays' 96 (0-5 min, after resists)."""
        from deadsim import engine
        seen = []
        orig = engine.Engine.damage

        def rec(self, src, dst, raw, kind, source, *a, **k):
            r = orig(self, src, dst, raw, kind, source, *a, **k)
            if source == "Kinetic Carbine" and r:
                seen.append((self.t, raw))
            return r
        engine.Engine.damage = rec
        try:
            self.carbine_hit(1000)
        finally:
            engine.Engine.damage = orig
        self.assertTrue(seen)
        cast = [t for t, _ in seen][0]
        self.assertGreaterEqual(cast, 2.5 - 1e-6)
        self.assertLess(cast, 3.0)
        self.assertGreater(seen[0][1], 100)    # 5 + 125 x growth x (1 + weapon bonus), before resists
        self.assertLess(seen[0][1], 170)

    def test_time_wall_bonus_is_shoot_through_share(self):
        import deadsim.heroes.chrono as C
        aim = Skill(accuracy=0.0, headshot=0.0, spirit_accuracy=1.0, use_abilities=True, use_actives=False)
        from deadsim import engine
        best = [0.0]
        orig = engine.Engine.fire

        def fire(self, f):
            if f.name.endswith("(A)"):
                best[0] = max(best[0], f.mods.sum("weapon_pct"))
            return orig(self, f)
        engine.Engine.fire = fire
        try:
            duel(Loadout("Paradox", [], souls=3000, skill=aim, unlocked=[False, True, False, False]),
                 Loadout("Abrams", [], souls=3000, skill=Skill(accuracy=0.0, use_abilities=False)),
                 distance=10.0, max_time=6.0, mechanics=Mechanics(range_drift=False))
        finally:
            engine.Engine.fire = orig
        self.assertAlmostEqual(best[0], 0.30 * C.TIMEWALL_SHOOT_THROUGH, places=6)

    def test_hit_grows_with_level_bullet_damage(self):
        """Replays: a Carbine hit stays 10-17x a gun hit all match (96 at 0-5 min, ~470 at 20-30 min)."""
        early, late = self.carbine_hit(1000), self.carbine_hit(30000)
        self.assertGreater(early, 0)
        self.assertGreater(late / early, 1.4)


if __name__ == "__main__":
    unittest.main()
