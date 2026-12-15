"""Tables print view builder."""

from __future__ import annotations

import unittest

from engine.models import PlanState
from engine.tables_report import build_tables_view


class TablesReportTests(unittest.TestCase):
    def test_empty_plan_still_has_blank_rows(self):
        doc = build_tables_view(PlanState())
        self.assertGreaterEqual(len(doc.fields), 12)
        self.assertTrue(doc.plan_version.startswith("590"))
        self.assertTrue(doc.printed_on)

    def test_seeds_fields_and_solids(self):
        plan = PlanState(
            waste_type="Other AFO-CAFO Waste Plan",
            animal_count="120",
            dry_tons_solids="40",
            solids_n="2",
            solids_p="1",
            solids_k="1.5",
            solids_moisture="25",
            solids_tons_per_acre="3",
            crop_name="Bermuda",
            buffer_rows=[
                {"field_no": "1", "total_acres": "20", "fs": "1"},
            ],
        )
        doc = build_tables_view(plan)
        self.assertEqual(doc.animal_count, "120")
        self.assertEqual(doc.solids_tons, "40")
        self.assertEqual(doc.fields[0].field_no, "1")
        self.assertEqual(doc.fields[0].acres, "19")
        self.assertTrue(doc.solids_n_ton)
        self.assertTrue(doc.solids_n_yr)


if __name__ == "__main__":
    unittest.main()
