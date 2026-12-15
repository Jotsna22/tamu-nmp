"""Cover sheet — printed signature cover for the NMP.

Formulas from formulas_Cover.json / labels_Cover.json. Almost every cell is
pulled from General (plus Welcome for the workbook title).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from engine.models import PlanState

PLAN_BASED_ON = "590 Organic Nutrient Management Plan V 5.0"


def _text(value: str | None, blank: str = "") -> str:
    text = (value or "").strip()
    return text if text else blank


def _zero(value: str | None) -> str:
    """Direct General refs show 0 in Excel when the cell is empty."""
    text = (value or "").strip()
    return text if text else "0"


def _stamp(now: datetime) -> str:
    """Match Excel NOW() style like 11/9/26 3:19 PM."""
    hour = now.strftime("%I").lstrip("0") or "0"
    return f"{now.month}/{now.day}/{now.strftime('%y')} {hour}:{now.strftime('%M %p')}"


@dataclass(frozen=True)
class CoverPage:
    farm_name: str
    farm_address: str
    farm_city_state: str
    farm_phone: str
    show_permit: bool
    permit_number: str
    owner: str
    owner_address: str
    owner_address2: str
    owner_phone: str
    show_operator: bool
    operator: str
    operator_address: str
    operator_address2: str
    operator_phone: str
    waste_type: str
    county_line: str
    planner_name: str
    planner_position: str
    certificate_line: str
    expiration_date: str
    employer: str
    planner_mailing: str
    planner_city: str
    planner_phone: str
    plan_based_on: str
    printed_at: str


def build_cover(plan: PlanState, now: datetime | None = None) -> CoverPage:
    stamp = now or datetime.now()
    county = _text(plan.county)
    permit = _text(plan.permit_number)
    operator = _text(plan.operator)

    return CoverPage(
        farm_name=_text(plan.farm_name, "Name"),
        farm_address=_text(plan.farm_address),
        farm_city_state=_text(plan.farm_city_state),
        farm_phone=_text(plan.farm_phone),
        show_permit=bool(permit),
        permit_number=permit,
        owner=_text(plan.owner),
        owner_address=_text(plan.owner_address),
        owner_address2=_text(plan.owner_address2),
        owner_phone=_text(plan.owner_phone),
        show_operator=bool(operator),
        operator=operator,
        operator_address=_text(plan.operator_address),
        operator_address2=_text(plan.operator_address2),
        operator_phone=_text(plan.operator_phone),
        waste_type=_text(plan.waste_type),
        county_line=f"located in {county} County" if county else "",
        planner_name=_zero(plan.planner_name),
        planner_position=_zero(plan.planner_position),
        certificate_line=f"Certificate Number = {_text(plan.certificate_number)}",
        expiration_date=_zero(plan.expiration_date),
        employer=_zero(plan.employer),
        planner_mailing=_zero(plan.planner_mailing),
        planner_city=_zero(plan.planner_city),
        planner_phone=_zero(plan.planner_phone),
        plan_based_on=PLAN_BASED_ON,
        printed_at=_stamp(stamp),
    )
