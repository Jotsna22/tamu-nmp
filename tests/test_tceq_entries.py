"""Print All Entries for TCEQ — Entries sheet packet."""

from __future__ import annotations

import unittest

from engine.models import PlanState
from engine.tceq_entries import PLAN_VERSION, entries_profile, entries_sheet_rows, tceq_packet_context


class TceqEntriesTests(unittest.TestCase):
    def test_profile_by_waste_type(self):
        self.assertEqual(entries_profile(PlanState(waste_type="Dry Poultry")), "dry_poultry")
        self.assertEqual(entries_profile(PlanState(waste_type="Biosolids")), "biosolids")
        self.assertEqual(
            entries_profile(PlanState(waste_type="Other AFO-CAFO Waste Plan")), "other"
        )

    def test_other_block_matches_excel_labels(self):
        rows = entries_sheet_rows(PlanState())
        labels = [r["label"] for r in rows if r["kind"] == "field"]
        self.assertIn("Farmer Name :", labels)
        self.assertIn("ACRE FEET of effluent to be irrigated* :", labels)
        self.assertIn("What will be Applied to Fields on this Farm?", labels)
        gallons = next(
            r
            for r in rows
            if r["label"].startswith("Estimated annual gallons")
        )
        self.assertEqual(gallons["value"], "0")
        sections = [r["label"] for r in rows if r["kind"] == "section"]
        self.assertEqual(sections[0], "General Data")
        self.assertIn("Animal Information", sections)
        self.assertIn("Analysis Information", sections)

    def test_dry_poultry_block_has_litter_and_birds(self):
        plan = PlanState(waste_type="Dry Poultry", litter_n="4.5", farm_name="Demo")
        rows = entries_sheet_rows(plan)
        sections = [r["label"] for r in rows if r["kind"] == "section"]
        self.assertIn("Litter Information", sections)
        self.assertIn("Bird Information", sections)
        self.assertNotIn("Animal Information", sections)
        farmer = next(r for r in rows if r["label"] == "Farmer Name :")
        self.assertEqual(farmer["value"], "Demo")

    def test_packet_context_print_meta(self):
        ctx = tceq_packet_context(
            PlanState(
                waste_type="Biosolids",
                buffer_rows=[{"field_no": "1", "total_acres": "10"}],
            )
        )
        self.assertEqual(ctx["plan_version"], PLAN_VERSION)
        self.assertTrue(ctx["printed_on"])
        self.assertTrue(ctx["show_buffers_page"])
        self.assertEqual(ctx["entries_profile"], "biosolids")
        self.assertTrue(any(r["label"] == "Biosolids Information" for r in ctx["entries_rows"]))


if __name__ == "__main__":
    unittest.main()
