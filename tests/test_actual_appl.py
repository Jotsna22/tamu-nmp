import unittest

from engine.actual_appl import build_view, seed_rows
from engine.models import PlanState


class ActualApplTests(unittest.TestCase):
    def test_seeds_from_buffers(self):
        plan = PlanState(
            waste_type="Dry Poultry",
            crop_name="Bermuda",
            litter_n="3",
            litter_p="2",
            litter_k="2",
            litter_dry_matter="75",
            solids_tons_per_acre="3",
            buffer_rows=[
                {"field_no": "1", "total_acres": "40", "fs": "0", "fb": "0", "rfb": "0", "olea": "0"},
                {"field_no": "2", "total_acres": "20", "fs": "2", "fb": "0", "rfb": "0", "olea": "0"},
            ],
        )
        rows = seed_rows(plan)
        self.assertEqual(rows[0]["field_no"], "1")
        self.assertEqual(rows[0]["acres"], "40")
        self.assertEqual(rows[0]["crop"], "Bermuda")
        self.assertIn("Litter", rows[0]["material"])
        self.assertEqual(rows[1]["acres"], "18")

    def test_calculates_p2o5_and_under_max(self):
        plan = PlanState(
            waste_type="Dry Poultry",
            farm_name="Demo",
            litter_n="4",
            litter_p="2",
            litter_k="2",
            litter_dry_matter="75",
            actual_appl_rows=[
                {
                    "field_no": "1",
                    "acres": "10",
                    "crop": "Hay",
                    "material": "Litter / cake (tons)",
                    "max_rate": "2",
                    "actual_amount": "15",
                    "actual_yield": "4",
                    "yield_unit": "tons/ac",
                    "notes": "",
                }
            ],
        )
        view = build_view(plan)
        filled = [row for row in view.rows if row is not None]
        self.assertEqual(len(filled), 1)
        row = filled[0]
        self.assertAlmostEqual(row.max_field, 20.0)
        self.assertTrue(row.under_max)
        self.assertIsNotNone(row.p2o5_lb_ac)
        self.assertGreater(row.p2o5_lb_ac, 0)


if __name__ == "__main__":
    unittest.main()
