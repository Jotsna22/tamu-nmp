import unittest

from engine.manure import (
    effluent_nutrients,
    gallons_from_acre_feet,
    moisture_from_dry_matter,
    solids_nutrients,
)


class ManureTests(unittest.TestCase):
    def test_solids_one_percent_half_moisture(self):
        load = solids_nutrients(1, 1, 1, 50)
        self.assertAlmostEqual(load.n, 8.0)
        self.assertAlmostEqual(load.p2o5, 22.9)
        self.assertAlmostEqual(load.k2o, 12.0)
        self.assertEqual(load.units, "lb / wet ton")

    def test_effluent_matches_excel_structure(self):
        load = effluent_nutrients(1, 1, 1)
        # 1% N: ((0.01 * 62.43/7.48 * 27154) / 27.154) * 0.8
        expected_n = ((0.01 * (62.43 / 7.48) * 27154) / 27.154) * 0.8
        expected_p = (0.01 * (62.43 / 7.48) * 27154 * 2.29) / 27.154
        expected_k = (0.01 * (62.43 / 7.48) * 27154 * 1.2) / 27.154
        self.assertAlmostEqual(load.n, expected_n)
        self.assertAlmostEqual(load.p2o5, expected_p)
        self.assertAlmostEqual(load.k2o, expected_k)

    def test_acre_feet_to_gallons(self):
        self.assertEqual(gallons_from_acre_feet(1), 12 * 27154)

    def test_moisture_from_dry_matter(self):
        self.assertEqual(moisture_from_dry_matter(75), 25)


if __name__ == "__main__":
    unittest.main()
