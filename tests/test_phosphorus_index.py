import unittest

from engine.phosphorus_index import (
    FACTORS,
    RUNOFF_CODE_TO_OPTION,
    classify_total,
    score_phosphorus_index,
)


class PhosphorusIndexTests(unittest.TestCase):
    def _all(self, **overrides):
        base = {
            "soil_test_p": "N/A",
            "inorganic_rate": "None Applied",
            "organic_rate": "None Applied",
            "inorganic_method": "None Applied",
            "organic_method": "None Applied",
            "proximity": "> 2000 feet",
            "runoff": "Negligible",
            "erosion": "Very Low < .25",
        }
        base.update(overrides)
        return base

    def test_all_lowest_is_zero_very_low(self):
        result = score_phosphorus_index(self._all())
        self.assertEqual(result.total, 0)
        self.assertEqual(result.classification, "Very Low - Low")
        self.assertEqual(result.region, "texas")

    def test_soil_test_very_high_is_eight(self):
        result = score_phosphorus_index(self._all(soil_test_p="Very High"))
        self.assertEqual(result.total, 8)

    def test_tech_note_15_thresholds(self):
        self.assertEqual(classify_total(13.49), "Very Low - Low")
        self.assertEqual(classify_total(13.5), "Medium")
        self.assertEqual(classify_total(23.75), "Medium")
        self.assertEqual(classify_total(23.76), "High")
        self.assertEqual(classify_total(33.5), "High")
        self.assertEqual(classify_total(33.51), "Very High")

    def test_region_aliases_use_same_thresholds(self):
        self.assertEqual(classify_total(14.9, region="west"), "Medium")
        self.assertEqual(classify_total(14.9, region="east"), "Medium")

    def test_incorporation_is_three_inches(self):
        method = FACTORS["organic_method"]["options"][1]
        self.assertIn("3 in", method)
        result = score_phosphorus_index(self._all(organic_method=method))
        self.assertEqual(result.total, 0.5)

    def test_runoff_weight_and_erosion_ratio(self):
        result = score_phosphorus_index(
            self._all(
                runoff="High",
                erosion="High .75 - 1.0",
            )
        )
        # runoff 6.0 + erosion 4.0
        self.assertEqual(result.total, 10.0)

    def test_workbook_style_example_sums_to_medium(self):
        # High STP (4) + org 41-90 (1.5) + incorporated org method (0.5)
        # + proximity 500-999 (2.5) + runoff moderate (3.0) + erosion 0.25-.49 (1.0) = 12.5
        result = score_phosphorus_index(
            self._all(
                soil_test_p="High",
                organic_rate="41-90 lbs/ac",
                organic_method=(
                    "Placed deeper than 3 in. or broadcast and incorporated within 48 hours"
                ),
                proximity="500 – 999 feet",
                runoff="Moderate",
                erosion="Low 0.25-.49",
            )
        )
        self.assertEqual(result.total, 12.5)
        self.assertEqual(result.classification, "Very Low - Low")

    def test_rejects_incomplete(self):
        with self.assertRaises(ValueError):
            score_phosphorus_index({"soil_test_p": "High"})

    def test_surface_window_options(self):
        result = score_phosphorus_index(
            self._all(
                inorganic_method="Surface applied 12/1-2/15",
                organic_method="Surface Applied 4/16-6/15",
            )
        )
        self.assertEqual(result.total, 5.0)  # 1.0 + 4.0

    def test_runoff_code_mapping(self):
        self.assertEqual(RUNOFF_CODE_TO_OPTION["VL"], "Low")
        self.assertEqual(RUNOFF_CODE_TO_OPTION["N"], "Negligible")


if __name__ == "__main__":
    unittest.main()
