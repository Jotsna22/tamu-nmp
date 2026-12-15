"""Birds sheet — Average Number of Birds Calculation Sheet for Broilers.

Excel Birds pulls every input from BirdInfo / General; there are no yellow
entry cells on Birds itself. Formulas transcribed from formulas_Birds.json:

    D8  = BirdInfo!B5                         market bird weight
    J10 = (0.13 + D8) / 2                     average liveweight
    C12 = BirdInfo!B6                         weeks per batch
    C14 = BirdInfo!B7                         batches / year
    C16 = BirdInfo!B11                        mortality %
    C18 = BirdInfo!B12                        houses
    I20 = BirdInfo!B8 * BirdInfo!B14          winter birds
    I22 = BirdInfo!B9 * BirdInfo!B15          summer birds
    C27 = (I20 + I22) / C14                   aver. birds / house / batch
    I27 = C27 * C18                           birds / batch (no mortality)
    I30 = I27 * C16 / 100                     dead birds
    I33 = I27 - I30                           market birds / batch
    H37 = (I27 + I33) / 2                     average total birds / batch
    H42 = MAX(BirdInfo!B14, BirdInfo!B15) * C18
                                              max placed birds (CAFO)

Blank BirdInfo cells are treated as 0 (Excel shows 0.00 for empty linked cells).
Division by zero (e.g. batches/yr = 0) also resolves to 0 instead of #DIV/0!.
"""

from __future__ import annotations

from dataclasses import dataclass

from engine.models import PlanState

CHICK_WEIGHT_LBS = 0.13  # Birds!D10


def _num(value) -> float:
    """Blank or invalid → 0, matching Excel's empty numeric display."""
    if value in ("", None):
        return 0.0
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


@dataclass(frozen=True)
class BirdsCalc:
    farm_name: str
    market_bird_weight: float
    avg_liveweight: float
    weeks_per_batch: float
    batches_per_year: float
    mortality_pct: float
    house_count: float
    winter_batches: float
    birds_winter: float
    winter_birds: float
    summer_batches: float
    birds_summer: float
    summer_birds: float
    avg_birds_per_house: float
    birds_per_batch: float
    dead_birds: float
    market_birds: float
    avg_total_birds: float
    max_birds_per_house: float
    max_placed_birds: float


def calculate_birds(plan: PlanState) -> BirdsCalc:
    market = _num(plan.market_bird_weight)
    weeks = _num(plan.weeks_per_batch)
    batches = _num(plan.batches_per_year)
    mortality = _num(plan.mortality_pct)
    houses = _num(plan.house_count)
    winter_batches = _num(plan.winter_batches)
    summer_batches = _num(plan.summer_batches)
    birds_winter = _num(plan.birds_winter)
    birds_summer = _num(plan.birds_summer)

    avg_liveweight = (CHICK_WEIGHT_LBS + market) / 2
    winter_birds = winter_batches * birds_winter
    summer_birds = summer_batches * birds_summer

    if batches == 0:
        avg_birds_per_house = 0.0
    else:
        avg_birds_per_house = (winter_birds + summer_birds) / batches

    birds_per_batch = avg_birds_per_house * houses
    dead_birds = birds_per_batch * mortality / 100
    market_birds = birds_per_batch - dead_birds
    avg_total = (birds_per_batch + market_birds) / 2
    max_per_house = max(birds_winter, birds_summer)
    max_placed = max_per_house * houses

    return BirdsCalc(
        farm_name=plan.farm_name.strip() if plan.farm_name else "0",
        market_bird_weight=market,
        avg_liveweight=avg_liveweight,
        weeks_per_batch=weeks,
        batches_per_year=batches,
        mortality_pct=mortality,
        house_count=houses,
        winter_batches=winter_batches,
        birds_winter=birds_winter,
        winter_birds=winter_birds,
        summer_batches=summer_batches,
        birds_summer=birds_summer,
        summer_birds=summer_birds,
        avg_birds_per_house=avg_birds_per_house,
        birds_per_batch=birds_per_batch,
        dead_birds=dead_birds,
        market_birds=market_birds,
        avg_total_birds=avg_total,
        max_birds_per_house=max_per_house,
        max_placed_birds=max_placed,
    )
