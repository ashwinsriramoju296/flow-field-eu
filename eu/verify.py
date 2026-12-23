"""EU upgrade for flow-field-eu (fork of su2code/SU2, LGPL-2.1).

Pre-flight checks a CFD engineer runs before a SU2 case: are the reference
values consistent, and is the flow regime the one the case file claims.

Pure Python, no SU2 build needed. Run: python3 verify.py
"""
import math
import unittest

R_AIR = 287.05  # J/(kg K)
GAMMA = 1.4


def speed_of_sound(temp_k):
    return math.sqrt(GAMMA * R_AIR * temp_k)


def mach(speed_ms, temp_k):
    return speed_ms / speed_of_sound(temp_k)


def reynolds(density, speed, length, mu):
    return density * speed * length / mu


def dynamic_pressure(density, speed):
    return 0.5 * density * speed * speed


def regime(m):
    if m < 0.3:
        return "incompressible"
    if m < 0.8:
        return "subsonic"
    if m < 1.2:
        return "transonic"
    return "supersonic"


def check_case(mach_claim, speed, temp_k):
    """True when the case file's Mach number matches the stated speed."""
    real = mach(speed, temp_k)
    return abs(real - mach_claim) <= 0.02, round(real, 3)


class TestVerify(unittest.TestCase):
    def test_sea_level_sound(self):
        self.assertAlmostEqual(speed_of_sound(288.15), 340.3, places=0)

    def test_mach(self):
        self.assertAlmostEqual(mach(255, 288.15), 0.75, places=2)

    def test_regime_edges(self):
        self.assertEqual(regime(0.2), "incompressible")
        self.assertEqual(regime(0.5), "subsonic")
        self.assertEqual(regime(0.9), "transonic")
        self.assertEqual(regime(1.5), "supersonic")

    def test_check_case_ok_and_bad(self):
        ok, real = check_case(0.75, 255.0, 288.15)
        self.assertTrue(ok)
        self.assertEqual(real, 0.749)
        bad, _ = check_case(0.5, 255.0, 288.15)
        self.assertFalse(bad)

    def test_reynolds_and_q(self):
        self.assertAlmostEqual(reynolds(1.225, 50, 1.0, 1.8e-5) / 1e6, 3.40, places=2)
        self.assertAlmostEqual(dynamic_pressure(1.225, 50), 1531.25, places=2)


if __name__ == "__main__":
    print("M 0.75 at 255 m/s:", round(mach(255, 288.15), 3), regime(0.75))
    unittest.main(verbosity=2)
