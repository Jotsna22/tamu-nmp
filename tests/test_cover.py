import unittest
from datetime import datetime

from engine.cover import PLAN_BASED_ON, build_cover
from engine.models import PlanState


class CoverPageTests(unittest.TestCase):
    def test_empty_plan_uses_excel_placeholders(self):
        cover = build_cover(PlanState(), now=datetime(2026, 11, 9, 15, 19))
        self.assertEqual(cover.farm_name, "Name")
        self.assertEqual(cover.farm_address, "")
        self.assertFalse(cover.show_permit)
        self.assertFalse(cover.show_operator)
        self.assertEqual(cover.waste_type, "")
        self.assertEqual(cover.county_line, "")
        self.assertEqual(cover.planner_name, "0")
        self.assertEqual(cover.planner_position, "0")
        self.assertEqual(cover.certificate_line, "Certificate Number = ")
        self.assertEqual(cover.expiration_date, "0")
        self.assertEqual(cover.employer, "0")
        self.assertEqual(cover.plan_based_on, PLAN_BASED_ON)
        self.assertEqual(cover.printed_at, "11/9/26 3:19 PM")

    def test_filled_general_maps_to_cover(self):
        plan = PlanState(
            farm_name="Demo Farm",
            farm_address="100 Ranch Rd",
            farm_city_state="Bryan, TX 77801",
            farm_phone="979-555-0100",
            owner="Pat Owner",
            owner_address="100 Ranch Rd",
            owner_phone="979-555-0101",
            operator="Sam Operator",
            operator_phone="979-555-0102",
            planner_name="Jamie Planner",
            planner_position="TSSWCB Specialist",
            certificate_number="12345",
            expiration_date="12/31/2027",
            employer="AgriLife Extension",
            planner_mailing="PO Box 1",
            planner_city="College Station, TX 77840",
            planner_phone="979-555-0199",
            county="Brazos",
            waste_type="Dry Poultry",
            permit_number="WQ0001234",
        )
        cover = build_cover(plan, now=datetime(2026, 11, 9, 15, 19))
        self.assertEqual(cover.farm_name, "Demo Farm")
        self.assertTrue(cover.show_permit)
        self.assertEqual(cover.permit_number, "WQ0001234")
        self.assertTrue(cover.show_operator)
        self.assertEqual(cover.operator, "Sam Operator")
        self.assertEqual(cover.waste_type, "Dry Poultry")
        self.assertEqual(cover.county_line, "located in Brazos County")
        self.assertEqual(cover.planner_name, "Jamie Planner")
        self.assertEqual(cover.certificate_line, "Certificate Number = 12345")
        self.assertEqual(cover.expiration_date, "12/31/2027")


if __name__ == "__main__":
    unittest.main()
