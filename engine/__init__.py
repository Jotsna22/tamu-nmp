"""Texas A&M NRCS 590 Organic Nutrient Management calculation engine.

The Excel workbook's VBA is almost entirely navigation, sheet protection, and
print layout. Nutrient math lives in worksheet formulas. This package is the
Python home for that logic, kept independent of the web UI.
"""

from engine.models import PlanState
from engine.routing import next_step, plan_destination
from engine.phosphorus_index import score_phosphorus_index
from engine.manure import effluent_nutrients, solids_nutrients

__all__ = [
    "PlanState",
    "next_step",
    "plan_destination",
    "score_phosphorus_index",
    "effluent_nutrients",
    "solids_nutrients",
]
