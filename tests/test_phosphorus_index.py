import unittest

from engine.phosphorus_index import classify_total, score_phosphorus_index


class PhosphorusIndexTests(unittest.TestCase):
    def _all(self, **overrides):
        base = {
            "soil_test_p": "N/A",
            "inorganic_rate": "None Applied",
            "organic_rate": "None Applied",
            "inorganic_method": "None Applied",
            "organic_method": "None Applied",
            "proximity": "Very Low      >2000 feet",
            "runoff": "Negligible",
            "erosion": "Very Low  <1 t/ac",
        }
        base.update(overrides)
        return base

    def test_all_lowest_is_zero_very_low(self):
        result = score_phosphorus_index(self._all())
        self.assertEqual(result.total, 0)
        self.assertEqual(result.classification, "Very Low - Low")

    def test_soil_test_very_high_is_eight(self):
        result = score_phosphorus_index(self._all(soil_test_p="Very High"))
        self.assertEqual(result.total, 8)

    def test_medium_threshold_at_12(self):
        self.assertEqual(classify_total(11.9), "Very Low - Low")
        self.assertEqual(classify_total(12), "Medium")
        self.assertEqual(classify_total(22.9), "Medium")
        self.assertEqual(classify_total(23), "High")
        self.assertEqual(classify_total(32.0), "High")
        self.assertEqual(classify_total(32.1), "Very High")

    def test_west_thresholds(self):
        self.assertEqual(classify_total(14.9, region="west"), "Very Low - Low")
        self.assertEqual(classify_total(15, region="west"), "Medium")
        self.assertEqual(classify_total(25, region="west"), "High")
        self.assertEqual(classify_total(35.1, region="west"), "Very High")

    def test_workbook_example_sums_to_medium(self):
        # High STP (4) + org 41-90 (1.5) + incorporated org method (0.5)
        # + proximity 500-999 (2.5) + runoff moderate (2) + erosion 1-3 (1.5) = 12
        result = score_phosphorus_index(
            self._all(
                soil_test_p="High",
                organic_rate="41-90 lbs/ac P2O5",
                organic_method="Placed Deeper than 2 in. or broadcast with incorporation within 48 hrs.*",
                proximity="Medium                 500 - 999 feet",
                runoff="Moderate",
                erosion="Low                         1-3 t/ac",
            )
        )
        self.assertEqual(result.total, 12)
        self.assertEqual(result.classification, "Medium")

    def test_rejects_incomplete(self):
        with self.assertRaises(ValueError):
            score_phosphorus_index({"soil_test_p": "High"})

    def test_west_method_options(self):
        result = score_phosphorus_index(
            self._all(
                inorganic_method="Incorporated immediately before Planting or Green-Up",
                organic_method="Incorporated immediately before Planting",
            ),
            region="west",
        )
        self.assertEqual(result.total, 2.0)  # 1.0 + 1.0 from method columns


if __name__ == "__main__":
    unittest.main()
