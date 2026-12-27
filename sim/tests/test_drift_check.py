"""Weekly drift check thresholds (scripts/drift_check.py) and the sample's amp booking (landing_rates.amp_booking_of).
Run from sim/: python3 -m unittest discover -s tests"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import drift_check as D  # noqa: E402
import landing_rates as L  # noqa: E402


def summ(mix, phase, heroes, amp="merged"):
    return {"mix": mix, "phase": phase, "amp_booking": amp,
            "heroes": {h: {"players": n, "mix": p, "phase": p} for h, (n, p) in heroes.items()}}


class Compare(unittest.TestCase):
    def test_no_drift_within_slack(self):
        base = summ(0.024, 0.032, {"Apollo": (400, 0.03)})
        self.assertEqual(D.compare(summ(0.027, 0.035, {"Apollo": (400, 0.04)}), base), [])

    def test_mean_and_hero_drift(self):
        base = summ(0.024, 0.032, {"Apollo": (400, 0.03), "Rem": (30, 0.02)})
        flags = D.compare(summ(0.036, 0.045, {"Apollo": (400, 0.12), "Rem": (30, 0.2)}), base)
        self.assertEqual(len(flags), 3)   # mix, per fifth, Apollo; Rem has too few players
        self.assertTrue(any("Apollo" in f for f in flags))

    def test_amp_booking_flip(self):
        base = summ(0.024, 0.032, {})
        self.assertEqual(len(D.compare(summ(0.024, 0.032, {}, amp="split"), base)), 1)


class AmpBooking(unittest.TestCase):
    def test_detects_split_and_merged(self):
        self.assertEqual(L.amp_booking_of({"citadel_weapon_x": 1e6, "upgrade_escalating_exposure": 1e4}), "split")
        self.assertEqual(L.amp_booking_of({"citadel_weapon_x": 1e6, "Bullet": 1e6}), "merged")


if __name__ == "__main__":
    unittest.main()
