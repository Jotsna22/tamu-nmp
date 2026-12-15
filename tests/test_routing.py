import unittest

from engine.models import PlanState
from engine.routing import (
    RoutingError,
    afo_flag,
    application_type_effective,
    next_step,
    pi_region,
    plan_destination,
    AFO_RECEIVING_NO_ANALYSIS,
)


class RoutingTests(unittest.TestCase):
    def test_general_requires_waste_type(self):
        with self.assertRaises(RoutingError):
            next_step(PlanState(), "general")

    def test_general_to_buffers(self):
        plan = PlanState(waste_type="Dry Poultry")
        self.assertEqual(next_step(plan, "general"), "buffers")

    def test_type_waste_branches(self):
        self.assertEqual(next_step(PlanState(waste_type="Dry Poultry"), "buffers"), "litter")
        self.assertEqual(next_step(PlanState(waste_type="Biosolids"), "buffers"), "bio")
        self.assertEqual(
            next_step(PlanState(waste_type="Other AFO-CAFO Waste Plan"), "buffers"), "afo"
        )
        self.assertEqual(next_step(PlanState(waste_type="Egg Operation"), "buffers"), "afo")

    def test_litter_yes_goes_to_birds(self):
        plan = PlanState(poultry_operation="Yes")
        self.assertEqual(next_step(plan, "litter"), "birds")

    def test_litter_no_goes_to_pi_report(self):
        plan = PlanState(poultry_operation="No")
        self.assertEqual(next_step(plan, "litter"), "pi_report")

    def test_birds_go_to_pi_report(self):
        self.assertEqual(next_step(PlanState(), "birds"), "pi_report")

    def test_bio_goes_to_pi_report(self):
        plan = PlanState(biosolid_type="Class B")
        self.assertEqual(next_step(plan, "bio"), "pi_report")

    def test_analysis_goes_to_pi_report(self):
        plan = PlanState(application_type="Effluent Only")
        self.assertEqual(next_step(plan, "analysis"), "pi_report")

    def test_pi_report_routes_east_or_west_by_rainfall(self):
        self.assertEqual(next_step(PlanState(county="Brazos"), "pi_report"), "pi_east")
        self.assertEqual(next_step(PlanState(county="Andrews"), "pi_report"), "pi_west")

    def test_pi_eval_returns_to_pi_report(self):
        self.assertEqual(next_step(PlanState(), "pi_east"), "pi_report")
        self.assertEqual(next_step(PlanState(), "pi_west"), "pi_report")

    def test_afo_requires_analysis_when_receiving(self):
        plan = PlanState(receiving_waste="Yes", first_year_or_analysis="No")
        self.assertEqual(afo_flag(plan), AFO_RECEIVING_NO_ANALYSIS)
        with self.assertRaises(RoutingError):
            next_step(plan, "afo")

    def test_afo_with_analysis_goes_to_analysis(self):
        plan = PlanState(receiving_waste="Yes", first_year_or_analysis="Yes")
        self.assertEqual(next_step(plan, "afo"), "analysis")

    def test_np_suffix(self):
        plan = PlanState(receiving_waste="Yes", application_type="Solids Only")
        self.assertEqual(application_type_effective(plan), "Solids Only NP")

    def test_plan_destination_poultry(self):
        self.assertEqual(
            plan_destination(PlanState(waste_type="Dry Poultry", poultry_operation="Yes")),
            "ChickenPlan",
        )
        self.assertEqual(
            plan_destination(PlanState(waste_type="Dry Poultry", poultry_operation="No")),
            "NP_CkPlan",
        )

    def test_plan_destination_afo(self):
        plan = PlanState(
            waste_type="Other AFO-CAFO Waste Plan",
            application_type="Both Effluent and Solids",
        )
        self.assertEqual(plan_destination(plan), "WetDryPlan")

    def test_brazos_is_east(self):
        self.assertEqual(pi_region(PlanState(county="Brazos")), "east")

    def test_andrews_is_west(self):
        self.assertEqual(pi_region(PlanState(county="Andrews")), "west")


if __name__ == "__main__":
    unittest.main()
