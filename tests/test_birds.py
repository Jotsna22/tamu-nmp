import unittest

from engine.birds import CHICK_WEIGHT_LBS, calculate_birds
from engine.models import PlanState


class BirdsCalcTests(unittest.TestCase):
    def test_blank_fields_default_to_zero(self):
        calc = calculate_birds(PlanState())
        self.assertEqual(calc.farm_name, "0")
        self.assertAlmostEqual(calc.market_bird_weight, 0.0)
        self.assertAlmostEqual(calc.avg_liveweight, CHICK_WEIGHT_LBS / 2)
        self.assertAlmostEqual(calc.weeks_per_batch, 0.0)
        self.assertAlmostEqual(calc.batches_per_year, 0.0)
        self.assertAlmostEqual(calc.winter_birds, 0.0)
        self.assertAlmostEqual(calc.summer_birds, 0.0)
        self.assertAlmostEqual(calc.avg_birds_per_house, 0.0)
        self.assertAlmostEqual(calc.birds_per_batch, 0.0)
        self.assertAlmostEqual(calc.dead_birds, 0.0)
        self.assertAlmostEqual(calc.market_birds, 0.0)
        self.assertAlmostEqual(calc.avg_total_birds, 0.0)
        self.assertAlmostEqual(calc.max_placed_birds, 0.0)

    def test_full_broiler_example(self):
        plan = PlanState(
            farm_name="Demo Farm",
            market_bird_weight="5",
            weeks_per_batch="7",
            batches_per_year="6",
            mortality_pct="4",
            house_count="4",
            winter_batches="3",
            summer_batches="3",
            birds_winter="20000",
            birds_summer="22000",
        )
        calc = calculate_birds(plan)
        self.assertEqual(calc.farm_name, "Demo Farm")
        self.assertAlmostEqual(calc.avg_liveweight, (CHICK_WEIGHT_LBS + 5) / 2)
        self.assertAlmostEqual(calc.winter_birds, 60000)
        self.assertAlmostEqual(calc.summer_birds, 66000)
        self.assertAlmostEqual(calc.avg_birds_per_house, 21000)
        self.assertAlmostEqual(calc.birds_per_batch, 84000)
        self.assertAlmostEqual(calc.dead_birds, 3360)
        self.assertAlmostEqual(calc.market_birds, 80640)
        self.assertAlmostEqual(calc.avg_total_birds, (84000 + 80640) / 2)
        self.assertAlmostEqual(calc.max_placed_birds, 88000)


if __name__ == "__main__":
    unittest.main()
