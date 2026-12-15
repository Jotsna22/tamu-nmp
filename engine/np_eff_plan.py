"""NP_EffPlan printed NMP document helpers (Non-Producer Effluent Plan).

Layout follows the Excel NP_EffPlan printout
(legacy/extracted/NP_EffPlan_print.pdf). For landowners receiving effluent from
another producer; solids, if any, are transported off-site. Numeric table engines
that still live in CIS / AdjEff / Tables show 0 until those sheets are fully
ported.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from engine.buffers import BufferError, build_fields, totals
from engine.cover import PLAN_BASED_ON
from engine.manure import effluent_nutrients
from engine.models import PlanState


def _z(value) -> str:
    text = str(value or "").strip()
    return text if text else "0"


def _num(value) -> float:
    try:
        if value in ("", None):
            return 0.0
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _stamp(now: datetime) -> str:
    hour = now.strftime("%I").lstrip("0") or "0"
    return f"{now.month}/{now.day}/{now.strftime('%y')} {hour}:{now.strftime('%M %p')}"


@dataclass(frozen=True)
class NPEffFieldRow:
    field_no: str
    acres: float
    crop: str
    soil_test_p: str
    pi_class: str
    annual_biennial: str
    max_effluent_rate: float
    planned_effluent_rate: float
    pct_of_max: float
    awc: str
    soil_texture: str


@dataclass(frozen=True)
class NP_EffPlanDoc:
    county: str
    farm_name: str
    permit_number: str
    planner_name: str
    plan_year: str
    animal_count: str
    animal_weight: str
    days_confined: str
    hours_confined: str
    effluent_source: str
    effluent_n: str
    effluent_p: str
    effluent_k: str
    nutrient_n: float
    nutrient_p2o5: float
    nutrient_k2o: float
    effluent_acre_feet: str
    effluent_units: str
    fields: list[NPEffFieldRow]
    total_app_acres: float
    plan_based_on: str
    printed_at: str
    tmdl: str
    dead_bird_disposal: str


def build_np_eff_plan(plan: PlanState, now: datetime | None = None) -> NP_EffPlanDoc:
    stamp = now or datetime.now()

    n_lb = p_lb = k_lb = 0.0
    try:
        load = effluent_nutrients(
            plan.effluent_n or "0",
            plan.effluent_p or "0",
            plan.effluent_k or "0",
        )
        n_lb, p_lb, k_lb = load.n, load.p2o5, load.k2o
    except (TypeError, ValueError):
        pass

    try:
        areas = build_fields(plan.buffer_rows)
        area_tot = totals(areas)
    except BufferError:
        areas = []
        area_tot = totals([])

    pi_by_lmu = {str(r.get("lmu") or "").strip(): r for r in (plan.pi_fields or [])}
    max_eff = _num(plan.effluent_rate or plan.effluent_planned_amount)
    planned_eff = max_eff

    field_rows: list[NPEffFieldRow] = []
    for area in areas:
        pi = pi_by_lmu.get(area.field_no, {})
        acres = area.application_acres
        pct = (planned_eff / max_eff * 100.0) if max_eff else 0.0
        field_rows.append(
            NPEffFieldRow(
                field_no=area.field_no or "—",
                acres=acres,
                crop=(plan.crop_name or plan.pi_crop or pi.get("crop") or "—"),
                soil_test_p=_z(plan.soil_p or plan.pi_soil_test_p),
                pi_class=str(pi.get("classification") or "—"),
                annual_biennial="A",
                max_effluent_rate=max_eff,
                planned_effluent_rate=planned_eff,
                pct_of_max=pct,
                awc=_z(plan.available_water_capacity or plan.water_holding_capacity),
                soil_texture=_z(plan.soil_texture),
            )
        )

    if not field_rows and (plan.lmu_field or plan.pi_lmu or plan.appl_area_acres):
        acres = _num(plan.appl_area_acres)
        pct = (planned_eff / max_eff * 100.0) if max_eff else 0.0
        field_rows.append(
            NPEffFieldRow(
                field_no=_z(plan.lmu_field or plan.pi_lmu),
                acres=acres,
                crop=_z(plan.crop_name or plan.pi_crop),
                soil_test_p=_z(plan.soil_p or plan.pi_soil_test_p),
                pi_class="—",
                annual_biennial="A",
                max_effluent_rate=max_eff,
                planned_effluent_rate=planned_eff,
                pct_of_max=pct,
                awc=_z(plan.available_water_capacity or plan.water_holding_capacity),
                soil_texture=_z(plan.soil_texture),
            )
        )

    return NP_EffPlanDoc(
        county=_z(plan.county),
        farm_name=_z(plan.farm_name),
        permit_number=_z(plan.permit_number),
        planner_name=_z(plan.planner_name),
        plan_year=_z(plan.plan_year),
        animal_count=_z(plan.animal_count),
        animal_weight=_z(plan.animal_weight),
        days_confined=_z(plan.days_confined),
        hours_confined=_z(plan.hours_confined),
        effluent_source=_z(plan.effluent_source),
        effluent_n=_z(plan.effluent_n),
        effluent_p=_z(plan.effluent_p),
        effluent_k=_z(plan.effluent_k),
        nutrient_n=n_lb,
        nutrient_p2o5=p_lb,
        nutrient_k2o=k_lb,
        effluent_acre_feet=_z(plan.effluent_acre_feet),
        effluent_units=_z(plan.effluent_units or plan.effluent_application_unit),
        fields=field_rows,
        total_app_acres=area_tot.application_acres if areas else sum(f.acres for f in field_rows),
        plan_based_on=PLAN_BASED_ON,
        printed_at=_stamp(stamp),
        tmdl=_z(plan.tmdl),
        dead_bird_disposal=_z(plan.dead_bird_disposal),
    )
